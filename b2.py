from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()
students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]

class Student(BaseModel):
    code: str
    name: str
    email: str
    age: int

@app.get("/students")
def get_students(
    keyword: str = None,
    min_age: int = Query(default=18),
    max_age: int = Query(default=22)
):
    result = students

    if keyword:
        result = []
        for student in students:
            if (
                keyword.lower() in student["name"].lower()
                or keyword.lower() in student["code"].lower()
                or keyword.lower() in student["email"].lower()
            ):
                result.append(student)

    if min_age is not None:
        temp = []
        for student in result:
            if student["age"] >= min_age:
                temp.append(student)
        result = temp

    if max_age is not None:
        temp = []
        for student in result:
            if student["age"] <= max_age:
                temp.append(student)
        result = temp

    return result