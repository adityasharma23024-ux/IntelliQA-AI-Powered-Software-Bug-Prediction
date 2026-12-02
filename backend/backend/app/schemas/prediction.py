"""Prediction schemas"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class ClassifyRequest(BaseModel):
    """Schema for classification request"""
    description: str


class SeverityRequest(BaseModel):
    """Schema for severity prediction request"""
    description: str


class PredictionCreate(BaseModel):
    """Schema for creating a prediction"""
    bug_id: int
    category: Optional[str] = None
    severity: Optional[str] = None
    category_confidence: Optional[float] = None
    severity_confidence: Optional[float] = None


class PredictionResponse(BaseModel):
    """Schema for prediction response"""
    id: int
    bug_id: int
    category: Optional[str]
    severity: Optional[str]
    category_confidence: Optional[float]
    severity_confidence: Optional[float]
    created_at: datetime

    class Config:
        from_attributes = True
