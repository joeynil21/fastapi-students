from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import csv

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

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
    return {"message": "FastAPI student server is running"}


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