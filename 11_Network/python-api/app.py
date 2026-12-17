import os

import psycopg2
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Python Docker API")


class Student(BaseModel):
    name: str
    email: str


def get_connection():
    return psycopg2.connect(
        os.environ["DATABASE_URL"],
        connect_timeout=5
    )


@app.get("/")
def home():
    return {"message": "Python FastAPI running inside Docker"}


@app.get("/health")
def health():
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT 1")

        return {"status": "healthy", "database": "connected"}

    except psycopg2.Error:
        raise HTTPException(
            status_code=503,
            detail="Database connection unavailable"
        )


@app.post("/students")
def create_student(student: Student):
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO students (name, email)
                    VALUES (%s, %s)
                    RETURNING id
                    """,
                    (student.name, student.email)
                )
                student_id = cursor.fetchone()[0]

        return {
            "id": student_id,
            "name": student.name,
            "email": student.email
        }

    except psycopg2.Error:
        raise HTTPException(
            status_code=500,
            detail="Unable to create student"
        )


@app.get("/students")
def get_students():
    try:
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    "SELECT id, name, email FROM students ORDER BY id"
                )
                rows = cursor.fetchall()

        return [
            {"id": row[0], "name": row[1], "email": row[2]}
            for row in rows
        ]

    except psycopg2.Error:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve students"
        )