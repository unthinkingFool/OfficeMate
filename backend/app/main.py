from fastapi import FastAPI
from pydantic import BaseModel
from app.config import settings

class HealthResponse(BaseModel):
    status: str
    environment: str
    version: str

app = FastAPI(
    title="OfficeMate API",
    version=settings.version
)

@app.get("/health", response_model=HealthResponse)
def health()-> HealthResponse:
    return HealthResponse(
        status="ok",
        environment=settings.env,
        version=settings.version
    )