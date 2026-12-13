"""
Service D — Confirmation
Каркас: метод не реализован, студенты дописывают по карточке.
"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Confirmations Service", version="0.1.0-stub")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "confirmations"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/confirmations")
def create_confirmation():
    """
    STUB: метод не реализован.
    Команда D должна реализовать по карточке.
    """
    return JSONResponse(
        status_code=501,
        content={"code": "NOT_IMPLEMENTED", "message": "Method not yet implemented by team D"},
    )
