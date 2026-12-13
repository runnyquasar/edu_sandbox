"""
Service B — Eligibility Check (полная реализация)
"""
import json
import os
import time
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Eligibility Service", version="1.0.0")

# Учебные данные: допуски
ELIGIBILITY = [
    {"learnerId": "learner-001", "courseId": "course-sys-api", "cohortId": "cohort-2025-q1", "decision": "ALLOWED", "eligibilityId": "elig-001"},
    {"learnerId": "learner-002", "courseId": "course-sys-api", "cohortId": "cohort-2025-q1", "decision": "DENIED"},
    {"learnerId": "learner-003", "courseId": "course-sys-api", "cohortId": "cohort-2025-q1", "decision": "ALLOWED", "eligibilityId": "elig-003"},
]


class EligibilityRequest(BaseModel):
    learnerId: str
    courseId: str
    cohortId: str


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "eligibility"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/eligibility-checks")
def check_eligibility(req: EligibilityRequest, x_trace_id: str = Header(...)):
    start = time.time()

    for entry in ELIGIBILITY:
        if entry["learnerId"] == req.learnerId and entry["courseId"] == req.courseId and entry["cohortId"] == req.cohortId:
            if entry["decision"] == "ALLOWED":
                result = {"decision": "ALLOWED", "eligibilityId": entry["eligibilityId"]}
            else:
                result = {"decision": "DENIED"}
            duration_ms = round((time.time() - start) * 1000, 2)
            _log(x_trace_id, "POST", "/eligibility-checks", 200, duration_ms)
            return result

    # Не найдено — DENIED
    result = {"decision": "DENIED"}
    duration_ms = round((time.time() - start) * 1000, 2)
    _log(x_trace_id, "POST", "/eligibility-checks", 200, duration_ms)
    return result


def _log(trace_id, method, path, status, duration_ms):
    print(f"[{trace_id}] {method} {path} -> {status} ({duration_ms}ms)")
