"""Test Case schemas"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class TestCaseCreate(BaseModel):
    """Schema for creating a test case"""
    test_id: str
    description: str
    related_bug_id: Optional[int] = None
    severity: Optional[str] = None


class TestCaseUpdate(BaseModel):
    """Schema for updating a test case"""
    description: Optional[str] = None
    related_bug_id: Optional[int] = None
    severity: Optional[str] = None
    status: Optional[str] = None


class TestCaseResponse(BaseModel):
    """Schema for test case response"""
    id: int
    test_id: str
    description: str
    related_bug_id: Optional[int]
    severity: Optional[str]
    risk_score: float
    priority: Optional[str]
    execution_order: Optional[int]
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
