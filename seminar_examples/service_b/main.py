"""
Сервис B — Проверка допуска
POST /eligibility-checks
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid

app = FastAPI(title="Service B — Eligibility Check")

# Учебная таблица допусков
ELIGIBILITY_TABLE = {
    ("CS101", "c1", "h1"): "ALLOWED",
    ("CS103", "c3", "h3"): "ALLOWED",
    ("CS101", "c99", "h99"): "DENIED",
}


class EligibilityRequest(BaseModel):
    learnerId: str
    courseId: str
    cohortId: str


@app.post("/eligibility-checks")
def check_eligibility(req: EligibilityRequest):
    key = (req.courseId, req.courseId, req.cohortId)
    decision = ELIGIBILITY_TABLE.get(key, "DENIED")

    if decision == "ALLOWED":
        return {
            "decision": "ALLOWED",
            "eligibilityId": str(uuid.uuid4()),
        }
    return {"decision": "DENIED"}
