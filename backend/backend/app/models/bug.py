"""Bug Report model"""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.database import Base


class BugReport(Base):
    """Bug Report model"""
    __tablename__ = "bug_reports"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=False)
    project_name = Column(String(100), nullable=False)
    reporter_name = Column(String(100), nullable=False)
    status = Column(String(20), default="Open")  # Open, In Progress, Resolved, Closed
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    # Relationships
    user = relationship("User", back_populates="bug_reports")
    predictions = relationship("Prediction", back_populates="bug_report", cascade="all, delete-orphan")
    test_cases = relationship("TestCase", back_populates="related_bug")
