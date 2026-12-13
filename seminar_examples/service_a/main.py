"""
Сервис A — Каталог и открытый набор
GET /courses/{courseCode}/intake
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Service A — Catalog")

# Фикстура каталога
COURSES = {
    "CS101": {"courseId": "c1", "cohortId": "h1", "has_open_intake": True},
    "CS102": {"courseId": "c2", "cohortId": "h2", "has_open_intake": False},
    "CS103": {"courseId": "c3", "cohortId": "h3", "has_open_intake": True},
}


@app.get("/courses/{course_code}/intake")
def get_intake(course_code: str):
    course = COURSES.get(course_code)
    if course is None:
        raise HTTPException(status_code=404, detail={"code": "COURSE_NOT_FOUND"})
    if not course["has_open_intake"]:
        raise HTTPException(status_code=409, detail={"code": "INTAKE_CLOSED"})
    return {"courseId": course["courseId"], "cohortId": course["cohortId"]}
