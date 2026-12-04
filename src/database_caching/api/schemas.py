from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class PredictionRequest(BaseModel):
    features: list[float] = Field(
        ...,
        min_length=30,
        max_length=30,
        description="Exactly 30 numerical input features.",
    )


class PredictionResponse(BaseModel):
    request_id: str
    prediction: str
    probability: float
    cached: bool


class PredictionHistoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    request_id: str
    prediction: str
    probability: float
    created_at: datetime


class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    database_connected: bool
    redis_connected: bool