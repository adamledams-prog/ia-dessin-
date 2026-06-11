"""Shared Pydantic schemas used across backend and ML pipeline."""

from pydantic import BaseModel, Field


class PredictionResult(BaseModel):
    label: str
    confidence: float = Field(ge=0.0, le=1.0)
    top_k: list[dict[str, float | str]] = []


class FeedbackSchema(BaseModel):
    drawing_id: int
    corrected_label: str = Field(min_length=1, max_length=100)
    session_id: str


class CategorySchema(BaseModel):
    id: int
    name: str
    sample_count: int = 0


class StatsSchema(BaseModel):
    total_drawings: int = 0
    total_categories: int = 0
    corrected_drawings: int = 0
    learning_progress: float = 0.0


class WSPredictMessage(BaseModel):
    type: str = "stroke"
    image: str


class WSPredictionResponse(BaseModel):
    type: str = "prediction"
    session_id: str
    label: str
    confidence: float
    top_k: list[dict[str, float | str]] = []
    above_threshold: bool = False
