from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import csv

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

# -------------------------
# Existing student API
# -------------------------

students = []

with open("q-fastapi.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        students.append({
            "studentId": int(row["studentId"]),
            "class": row["class"]
        })


@app.get("/")
async def root():
    return {"message": "FastAPI server is running"}


@app.get("/api")
async def get_students(class_: Optional[List[str]] = Query(default=None, alias="class")):
    if class_:
        return {
            "students": [
                student for student in students
                if student["class"] in class_
            ]
        }

    return {"students": students}


# -------------------------
# New sentiment API
# -------------------------

class SentimentRequest(BaseModel):
    sentences: List[str]


def predict_sentiment(sentence: str) -> str:
    text = sentence.lower()

    happy_words = [
        "love", "like", "great", "good", "excellent", "amazing", "awesome",
        "happy", "joy", "joyful", "fantastic", "wonderful", "best", "nice",
        "pleased", "delighted", "excited", "enjoy", "enjoyed", "perfect",
        "brilliant", "positive", "beautiful", "cool", "win", "winning",
        "success", "successful", "satisfied", "thank", "thanks"
    ]

    sad_words = [
        "sad", "bad", "terrible", "awful", "horrible", "hate", "angry",
        "upset", "depressed", "cry", "crying", "worst", "poor", "pain",
        "hurt", "disappointed", "disappointing", "fail", "failed", "failure",
        "negative", "lonely", "miserable", "unhappy", "problem", "broken",
        "annoyed", "frustrated", "sorry", "loss", "lost"
    ]

    happy_score = sum(1 for word in happy_words if word in text)
    sad_score = sum(1 for word in sad_words if word in text)

    if happy_score > sad_score:
        return "happy"
    elif sad_score > happy_score:
        return "sad"
    else:
        return "neutral"


@app.post("/sentiment")
async def sentiment_analysis(request: SentimentRequest):
    return {
        "results": [
            {
                "sentence": sentence,
                "sentiment": predict_sentiment(sentence)
            }
            for sentence in request.sentences
        ]
    }
