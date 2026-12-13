"""
Service D — Confirmation
Каркас: реализуйте POST /confirmations по карточке команды D.
"""
from fastapi import FastAPI

app = FastAPI(title="Confirmation Service", version="0.1.0")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "confirmation"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/confirmations")
def create_confirmation():
    """
    TODO: реализуйте по карточке команды D.
    D-1. applicationId, applicationStatus — строки
    D-2. REGISTERED → 201, confirmationId + applicationId (из запроса) + status=CONFIRMED
    D-3. Не REGISTERED → 422
    D-4. Пустой applicationId или некорректная структура → 422
    D-5. X-Trace-Id — обязательный заголовок
    """
    pass
