"""Analytics routes"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.bug import BugReport
from app.models.prediction import Prediction
from app.models.test_case import TestCase

router = APIRouter()


@router.get("/dashboard")
def get_dashboard_stats(db: Session = Depends(get_db)):
    """Get dashboard statistics"""
    
    # Total bugs
    total_bugs = db.query(func.count(BugReport.id)).scalar() or 0
    
    # Bugs by severity (from predictions)
    severity_stats = db.query(
        Prediction.severity,
        func.count(Prediction.id).label('count')
    ).filter(Prediction.severity.isnot(None)).group_by(Prediction.severity).all()
    
    severity_counts = {
        "Critical": 0,
        "High": 0,
        "Medium": 0,
        "Low": 0
    }
    
    for severity, count in severity_stats:
        if severity in severity_counts:
            severity_counts[severity] = count
    
    # Bugs by category
    category_stats = db.query(
        Prediction.category,
        func.count(Prediction.id).label('count')
    ).filter(Prediction.category.isnot(None)).group_by(Prediction.category).all()
    
    category_distribution = [
        {"category": cat, "count": count} for cat, count in category_stats
    ]
    
    # Bugs by status
    status_stats = db.query(
        BugReport.status,
        func.count(BugReport.id).label('count')
    ).group_by(BugReport.status).all()
    
    status_distribution = [
        {"status": status, "count": count} for status, count in status_stats
    ]
    
    # Recent bugs
    recent_bugs = db.query(BugReport).order_by(BugReport.created_at.desc()).limit(5).all()
    
    recent_bugs_list = [
        {
            "id": bug.id,
            "title": bug.title,
            "project_name": bug.project_name,
            "status": bug.status,
            "created_at": bug.created_at.isoformat()
        }
        for bug in recent_bugs
    ]
    
    # Test case stats
    total_tests = db.query(func.count(TestCase.id)).scalar() or 0
    
    priority_stats = db.query(
        TestCase.priority,
        func.count(TestCase.id).label('count')
    ).filter(TestCase.priority.isnot(None)).group_by(TestCase.priority).all()
    
    test_priority_counts = {
        "High": 0,
        "Medium": 0,
        "Low": 0
    }
    
    for priority, count in priority_stats:
        if priority in test_priority_counts:
            test_priority_counts[priority] = count
    
    return {
        "total_bugs": total_bugs,
        "severity": severity_counts,
        "category_distribution": category_distribution,
        "status_distribution": status_distribution,
        "recent_bugs": recent_bugs_list,
        "test_cases": {
            "total": total_tests,
            "by_priority": test_priority_counts
        }
    }


@router.get("/trends")
def get_bug_trends(db: Session = Depends(get_db)):
    """Get bug trends over time"""
    
    # Bugs created per day (last 7 days simulation)
    # In production, this would be actual date-based aggregation
    total_bugs = db.query(func.count(BugReport.id)).scalar() or 0
    
    # Simplified trend data
    trend_data = []
    if total_bugs > 0:
        # Simulate daily trend
        bugs_per_day = total_bugs // 7 if total_bugs >= 7 else 1
        for i in range(7):
            trend_data.append({
                "day": f"Day {i+1}",
                "count": bugs_per_day + (i % 3)  # Simple variation
            })
    
    return {
        "trends": trend_data,
        "total_period": total_bugs
    }
