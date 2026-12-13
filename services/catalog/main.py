"""
Service A — Catalog
Каркас: метод не реализован, студенты дописывают по карточке.
"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Catalog Service", version="0.1.0-stub")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "catalog"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.get("/courses/{course_code}/intake")
def get_intake(course_code: str):
    """
    STUB: метод не реализован.
    Команда A должна реализовать по карточке.
    """
    return JSONResponse(
        status_code=501,
        content={"code": "NOT_IMPLEMENTED", "message": "Method not yet implemented by team A"},
    )
