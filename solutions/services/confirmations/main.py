"""
Service D — Confirmation (полная реализация)
"""
import json
import os
import time
import uuid
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Confirmation Service", version="1.0.0")


class ConfirmationRequest(BaseModel):
    applicationId: str
    applicationStatus: str


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "confirmation"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/confirmations", status_code=201)
def create_confirmation(req: ConfirmationRequest, x_trace_id: str = Header(...)):
    start = time.time()

    if not req.applicationId or req.applicationStatus != "REGISTERED":
        duration_ms = round((time.time() - start) * 1000, 2)
        _log(x_trace_id, "POST", "/confirmations", 422, duration_ms)
        raise HTTPException(status_code=422, detail="Invalid application status")

    confirmation_id = f"conf-{uuid.uuid4().hex[:6]}"
    result = {
        "confirmationId": confirmation_id,
        "applicationId": req.applicationId,
        "status": "CONFIRMED",
    }
    duration_ms = round((time.time() - start) * 1000, 2)
    _log(x_trace_id, "POST", "/confirmations", 201, duration_ms)
    return result


def _log(trace_id, method, path, status, duration_ms):
    print(f"[{trace_id}] {method} {path} -> {status} ({duration_ms}ms)")
