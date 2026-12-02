"""Bug Report schemas"""
from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class BugCreate(BaseModel):
    """Schema for creating a bug report"""
    title: str
    description: str
    project_name: str
    reporter_name: str


class BugUpdate(BaseModel):
    """Schema for updating a bug report"""
    title: Optional[str] = None
    description: Optional[str] = None
    project_name: Optional[str] = None
    reporter_name: Optional[str] = None
    status: Optional[str] = None


class BugResponse(BaseModel):
    """Schema for bug report response"""
    id: int
    title: str
    description: str
    project_name: str
    reporter_name: str
    status: str
    created_at: datetime
    updated_at: datetime
    user_id: Optional[int]

    class Config:
        from_attributes = True
