"""Test case prioritization service - Module 5"""
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models.test_case import TestCase
from app.models.bug import BugReport
from app.schemas.test_case import TestCaseCreate, TestCaseUpdate


def calculate_risk_score(severity: Optional[str], related_bug_severity: Optional[str] = None) -> float:
    """
    Calculate risk score based on documented algorithm
    
    Risk Score = (Severity Weight × 40) + (Impact Factor × 30) + (Likelihood × 30)
    
    - Severity Weight: Critical=4, High=3, Medium=2, Low=1
    - Impact Factor: Based on related bug severity (0-4)
    - Likelihood: Based on historical data (default 3 for now)
    
    Final Score: 0-100 (normalized)
    """
    # Severity weights
    severity_weights = {
        "Critical": 4,
        "High": 3,
        "Medium": 2,
        "Low": 1,
        None: 1
    }
    
    # Impact factor based on related bug
    impact_factors = {
        "Critical": 4,
        "High": 3,
        "Medium": 2,
        "Low": 1,
        None: 2
    }
    
    # Get weights
    severity_weight = severity_weights.get(severity, 1)
    impact_factor = impact_factors.get(related_bug_severity, 2)
    likelihood = 3  # Default likelihood (can be enhanced with historical data)
    
    # Calculate risk score
    risk_score = (severity_weight * 40) + (impact_factor * 30) + (likelihood * 30)
    
    # Normalize to 0-100
    max_score = (4 * 40) + (4 * 30) + (4 * 30)  # 400
    normalized_score = (risk_score / max_score) * 100
    
    return round(normalized_score, 2)


def determine_priority(risk_score: float) -> str:
    """
    Determine priority based on risk score
    
    - High: 70-100
    - Medium: 40-69
    - Low: 0-39
    """
    if risk_score >= 70:
        return "High"
    elif risk_score >= 40:
        return "Medium"
    else:
        return "Low"


def create_test_case(db: Session, test_data: TestCaseCreate) -> TestCase:
    """Create a new test case"""
    # Get related bug severity if exists
    related_bug_severity = None
    if test_data.related_bug_id:
        bug = db.query(BugReport).filter(BugReport.id == test_data.related_bug_id).first()
        if bug and bug.predictions:
            related_bug_severity = bug.predictions[0].severity if bug.predictions else None
    
    # Calculate risk score and priority
    risk_score = calculate_risk_score(test_data.severity, related_bug_severity)
    priority = determine_priority(risk_score)
    
    test_case = TestCase(
        test_id=test_data.test_id,
        description=test_data.description,
        related_bug_id=test_data.related_bug_id,
        severity=test_data.severity,
        risk_score=risk_score,
        priority=priority
    )
    
    db.add(test_case)
    db.commit()
    db.refresh(test_case)
    
    return test_case


def get_test_case(db: Session, test_id: int) -> Optional[TestCase]:
    """Get test case by ID"""
    return db.query(TestCase).filter(TestCase.id == test_id).first()


def get_test_cases(db: Session, skip: int = 0, limit: int = 100) -> List[TestCase]:
    """Get all test cases"""
    return db.query(TestCase).offset(skip).limit(limit).all()


def get_prioritized_test_cases(db: Session) -> List[TestCase]:
    """
    Get test cases ordered by priority
    
    Returns test cases sorted by:
    1. Priority (High > Medium > Low)
    2. Risk score (highest first)
    """
    # Order by priority and risk score
    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }
    
    test_cases = db.query(TestCase).all()
    
    # Sort by priority then risk score
    sorted_tests = sorted(
        test_cases,
        key=lambda t: (priority_order.get(t.priority, 999), -t.risk_score)
    )
    
    # Assign execution order
    for idx, test in enumerate(sorted_tests, start=1):
        test.execution_order = idx
    
    db.commit()
    
    return sorted_tests


def update_test_case(db: Session, test_id: int, test_data: TestCaseUpdate) -> Optional[TestCase]:
    """Update test case"""
    test_case = get_test_case(db, test_id)
    if not test_case:
        return None
    
    update_data = test_data.model_dump(exclude_unset=True)
    
    # Update fields
    for key, value in update_data.items():
        setattr(test_case, key, value)
    
    # Recalculate risk score and priority if severity changed
    if 'severity' in update_data or 'related_bug_id' in update_data:
        related_bug_severity = None
        if test_case.related_bug_id:
            bug = db.query(BugReport).filter(BugReport.id == test_case.related_bug_id).first()
            if bug and bug.predictions:
                related_bug_severity = bug.predictions[0].severity if bug.predictions else None
        
        test_case.risk_score = calculate_risk_score(test_case.severity, related_bug_severity)
        test_case.priority = determine_priority(test_case.risk_score)
    
    db.commit()
    db.refresh(test_case)
    
    return test_case


def delete_test_case(db: Session, test_id: int) -> bool:
    """Delete test case"""
    test_case = get_test_case(db, test_id)
    if not test_case:
        return False
    
    db.delete(test_case)
    db.commit()
    return True
