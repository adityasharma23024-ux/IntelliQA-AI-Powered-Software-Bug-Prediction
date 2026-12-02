"""Machine Learning service"""
import sys
from pathlib import Path
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Dict, Tuple

# Add backend directory to path for ML imports
backend_dir = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(backend_dir))

from ml.classification.predict import classify_bug, classify_bug_detailed
from ml.severity.predict import predict_severity, predict_severity_detailed
from app.models.prediction import Prediction
from app.models.bug import BugReport


def classify_bug_description(description: str) -> Dict:
    """
    Classify bug description using ML model
    
    Returns:
        Dictionary with category and confidence
    """
    try:
        result = classify_bug_detailed(description)
        return result
    except Exception as e:
        raise ValueError(f"Classification error: {str(e)}")


def predict_bug_severity(description: str) -> Dict:
    """
    Predict bug severity using ML model
    
    Returns:
        Dictionary with severity and confidence
    """
    try:
        result = predict_severity_detailed(description)
        return result
    except Exception as e:
        raise ValueError(f"Severity prediction error: {str(e)}")


def save_prediction(
    db: Session,
    bug_id: int,
    category: str = None,
    severity: str = None,
    category_confidence: float = None,
    severity_confidence: float = None
) -> Prediction:
    """Save prediction to database"""
    prediction = Prediction(
        bug_id=bug_id,
        category=category,
        severity=severity,
        category_confidence=category_confidence,
        severity_confidence=severity_confidence
    )
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    return prediction


def get_classification_stats(db: Session) -> Dict:
    """Get classification statistics"""
    stats = db.query(
        Prediction.category,
        func.count(Prediction.id).label('count')
    ).filter(Prediction.category.isnot(None)).group_by(Prediction.category).all()
    
    return {
        "categories": [{"category": s[0], "count": s[1]} for s in stats],
        "total": sum(s[1] for s in stats)
    }


def get_severity_stats(db: Session) -> Dict:
    """Get severity prediction statistics"""
    stats = db.query(
        Prediction.severity,
        func.count(Prediction.id).label('count')
    ).filter(Prediction.severity.isnot(None)).group_by(Prediction.severity).all()
    
    return {
        "severities": [{"severity": s[0], "count": s[1]} for s in stats],
        "total": sum(s[1] for s in stats)
    }
