"""
Service A — Catalog
Каркас: реализуйте GET /courses/{courseCode}/intake по карточке команды A.
"""
from fastapi import FastAPI

app = FastAPI(title="Catalog Service", version="0.1.0")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "catalog"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.get("/courses/{courseCode}/intake")
def get_intake(courseCode: str):
    """
    TODO: реализуйте по карточке команды A.
    A-1. courseCode — обязательный string в пути
    A-2. Известный курс с открытым набором → 200, courseId + cohortId
    A-3. Неизвестный courseCode → 404, code = COURSE_NOT_FOUND
    A-4. Курс без набора → 409, code = INTAKE_CLOSED
    A-5. X-Trace-Id — обязательный заголовок
    """
    pass
