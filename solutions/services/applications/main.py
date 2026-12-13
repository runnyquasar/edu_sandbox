"""
Service C — Application Registration (полная реализация)
"""
import json
import os
import time
import uuid
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Applications Service", version="1.0.0")


class ApplicationRequest(BaseModel):
    learnerId: str
    courseId: str
    cohortId: str
    decision: str
    eligibilityId: str


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "applications"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/applications", status_code=201)
def create_application(req: ApplicationRequest, x_trace_id: str = Header(...)):
    start = time.time()

    if req.decision != "ALLOWED" or not req.eligibilityId:
        duration_ms = round((time.time() - start) * 1000, 2)
        _log(x_trace_id, "POST", "/applications", 422, duration_ms)
        raise HTTPException(status_code=422, detail="Eligibility not confirmed")

    application_id = f"app-{uuid.uuid4().hex[:6]}"
    result = {"applicationId": application_id, "applicationStatus": "REGISTERED"}
    duration_ms = round((time.time() - start) * 1000, 2)
    _log(x_trace_id, "POST", "/applications", 201, duration_ms)
    return result


def _log(trace_id, method, path, status, duration_ms):
    print(f"[{trace_id}] {method} {path} -> {status} ({duration_ms}ms)")
