"""
Сервис C — Регистрация заявки
POST /applications
"""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import uuid

app = FastAPI(title="Service C — Application Registration")

# Хранилище заявок в памяти
APPLICATIONS = {}


class ApplicationRequest(BaseModel):
    learnerId: str
    courseId: str
    cohortId: str
    decision: str
    eligibilityId: str | None = None


@app.post("/applications", status_code=status.HTTP_201_CREATED)
def create_application(req: ApplicationRequest):
    if req.decision != "ALLOWED" or not req.eligibilityId:
        raise HTTPException(status_code=422, detail="Invalid eligibility data")

    application_id = str(uuid.uuid4())
    APPLICATIONS[application_id] = {
        "applicationId": application_id,
        "applicationStatus": "REGISTERED",
        "learnerId": req.learnerId,
        "courseId": req.courseId,
        "cohortId": req.cohortId,
    }
    return {"applicationId": application_id, "applicationStatus": "REGISTERED"}
