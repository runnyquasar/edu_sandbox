"""
Service A — Catalog (полная реализация)
"""
import json
import os
import time
from fastapi import FastAPI, Header, HTTPException
from fastapi.responses import JSONResponse

app = FastAPI(title="Catalog Service", version="1.0.0")

# Учебные данные
COURSES = {
    "SYS-API": {"courseId": "course-sys-api", "cohortId": "cohort-2025-q1", "has_open_intake": True},
}


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "catalog"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.get("/courses/{courseCode}/intake")
def get_intake(courseCode: str, x_trace_id: str = Header(...)):
    start = time.time()

    course = COURSES.get(courseCode)
    if course is None:
        duration_ms = round((time.time() - start) * 1000, 2)
        _log(x_trace_id, "GET", f"/courses/{courseCode}/intake", 404, duration_ms)
        raise HTTPException(status_code=404, detail={"code": "COURSE_NOT_FOUND"})

    if not course["has_open_intake"]:
        duration_ms = round((time.time() - start) * 1000, 2)
        _log(x_trace_id, "GET", f"/courses/{courseCode}/intake", 409, duration_ms)
        raise HTTPException(status_code=409, detail={"code": "INTAKE_CLOSED"})

    duration_ms = round((time.time() - start) * 1000, 2)
    _log(x_trace_id, "GET", f"/courses/{courseCode}/intake", 200, duration_ms)
    return {"courseId": course["courseId"], "cohortId": course["cohortId"]}


def _log(trace_id, method, path, status, duration_ms):
    print(f"[{trace_id}] {method} {path} -> {status} ({duration_ms}ms)")
