"""Prediction model"""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class Prediction(Base):
    """ML Prediction model for bug classification and severity"""
    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)
    bug_id = Column(Integer, ForeignKey("bug_reports.id", ondelete="CASCADE"), nullable=False)
    category = Column(String(50))  # Functional, UI/UX, Performance, Security
    severity = Column(String(20))  # Critical, High, Medium, Low
    category_confidence = Column(Float)
    severity_confidence = Column(Float)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    bug_report = relationship("BugReport", back_populates="predictions")
