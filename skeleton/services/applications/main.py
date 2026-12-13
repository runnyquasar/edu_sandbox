"""
Service C — Application Registration
Каркас: реализуйте POST /applications по карточке команды C.
"""
from fastapi import FastAPI

app = FastAPI(title="Applications Service", version="0.1.0")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "applications"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/applications")
def create_application():
    """
    TODO: реализуйте по карточке команды C.
    C-1. learnerId, courseId, cohortId, decision, eligibilityId — строки
    C-2. ALLOWED + eligibilityId → 201, applicationId + applicationStatus=REGISTERED
    C-3. Неподтверждённый допуск → 422
    C-4. Некорректные данные → 422
    C-5. X-Trace-Id — обязательный заголовок
    """
    pass
