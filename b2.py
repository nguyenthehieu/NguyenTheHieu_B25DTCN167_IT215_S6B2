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
    min_age: int = Query(default=None),
    max_age: int = Query(default=None)
):
    result = students
    if keyword:
        temp = []
        for student in result:
            if keyword.lower() in student["name"].lower() or keyword.lower() in student["code"].lower() or keyword.lower() in student["email"].lower():
                temp.append(student)
        result = temp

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

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.post("/students")
def create_student(student: Student):
    if student.name.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Name cannot be empty"
        )

    if student.email.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Email cannot be empty"
        )

    if student.age <= 0:
        raise HTTPException(
            status_code=400,
            detail="Age must be greater than 0"
        )

    for s in students:
        if s["code"] == student.code:
            raise HTTPException(
                status_code=400,
                detail="Code already exists"
            )

    new_student = {
        "id": max([s["id"] for s in students], default=0) + 1,
        "code": student.code,
        "name": student.name,
        "email": student.email,
        "age": student.age
    }

    students.append(new_student)
    return new_student

@app.put("/students/{student_id}")
def update_student(student_id: int, new_student: Student):
    if new_student.name.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Name cannot be empty"
        )

    if new_student.email.strip() == "":
        raise HTTPException(
            status_code=400,
            detail="Email cannot be empty"
        )

    if new_student.age <= 0:
        raise HTTPException(
            status_code=400,
            detail="Age must be greater than 0"
        )

    for s in students:
        if s["code"] == new_student.code and s["id"] != student_id:
            raise HTTPException(
                status_code=400,
                detail="Code already exists"
            )

    for i in range(len(students)):
        if students[i]["id"] == student_id:
            students[i] = {
                "id": student_id,
                "code": new_student.code,
                "name": new_student.name,
                "email": new_student.email,
                "age": new_student.age
            }
            return students[i]

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for i in range(len(students)):
        if students[i]["id"] == student_id:
            return students.pop(i)

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )