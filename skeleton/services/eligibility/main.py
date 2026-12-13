"""
Service B — Eligibility Check
Каркас: реализуйте POST /eligibility-checks по карточке команды B.
"""
from fastapi import FastAPI

app = FastAPI(title="Eligibility Service", version="0.1.0")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "eligibility"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/eligibility-checks")
def check_eligibility():
    """
    TODO: реализуйте по карточке команды B.
    B-1. learnerId, courseId, cohortId — строки в теле
    B-2. Подтверждённый допуск → 200, decision=ALLOWED + eligibilityId
    B-3. Отказ → 200, decision=DENIED, без eligibilityId
    B-4. Некорректная структура → 422
    B-5. X-Trace-Id — обязательный заголовок
    """
    pass
