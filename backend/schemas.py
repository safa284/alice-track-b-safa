from typing import Dict
from pydantic import BaseModel


class PredictRequest(BaseModel):
    engine_id: int
    cycle: int
    features: Dict[str, float]


class PredictResponse(BaseModel):
    engine_id: int
    cycle: int
    predicted_rul: float
    risk_level: str
    recommendation: str