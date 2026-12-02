"""Test Case model"""
from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class TestCase(Base):
    """Test Case model for test prioritization"""
    __tablename__ = "test_cases"

    id = Column(Integer, primary_key=True, index=True)
    test_id = Column(String(50), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=False)
    related_bug_id = Column(Integer, ForeignKey("bug_reports.id"), nullable=True)
    severity = Column(String(20))  # Critical, High, Medium, Low
    risk_score = Column(Float, default=0.0)  # 0-100
    priority = Column(String(20))  # High, Medium, Low
    execution_order = Column(Integer)
    status = Column(String(20), default="Pending")  # Pending, Passed, Failed
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    related_bug = relationship("BugReport", back_populates="test_cases")
