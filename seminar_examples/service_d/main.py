"""
Сервис D — Подтверждение приёма
POST /confirmations
"""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import uuid

app = FastAPI(title="Service D — Confirmation")


class ConfirmationRequest(BaseModel):
    applicationId: str
    applicationStatus: str


@app.post("/confirmations", status_code=status.HTTP_201_CREATED)
def create_confirmation(req: ConfirmationRequest):
    if not req.applicationId or req.applicationStatus != "REGISTERED":
        raise HTTPException(status_code=422, detail="Invalid application data")

    return {
        "confirmationId": str(uuid.uuid4()),
        "applicationId": req.applicationId,
        "status": "CONFIRMED",
    }
