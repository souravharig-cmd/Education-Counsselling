from pydantic import BaseModel
from typing import List


class PredictRequest(BaseModel):
    exam: str
    rank: int
    category: str = "General"


class CollegePrediction(BaseModel):
    college: str
    branch: str
    closing_rank: int
    probability: float


class PredictResponse(BaseModel):
    results: List[CollegePrediction]
