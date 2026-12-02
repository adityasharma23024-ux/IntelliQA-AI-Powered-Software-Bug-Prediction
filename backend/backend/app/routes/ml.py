"""Machine Learning routes - Modules 3 & 4"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.prediction import ClassifyRequest, SeverityRequest
from app.services import ml_service

router = APIRouter()


# MODULE 3: Bug Classification Routes
@router.post("/classify")
def classify_bug(request: ClassifyRequest, db: Session = Depends(get_db)):
    """
    Classify bug description into category
    Categories: Functional, UI/UX, Performance, Security
    """
    try:
        result = ml_service.classify_bug_description(request.description)
        return {
            "description": request.description[:100] + "..." if len(request.description) > 100 else request.description,
            "predicted_category": result["category"],
            "confidence": round(result["confidence"], 4),
            "probabilities": {k: round(v, 4) for k, v in result["probabilities"].items()}
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Classification failed: {str(e)}")


@router.get("/classification-stats")
def get_classification_stats(db: Session = Depends(get_db)):
    """Get classification statistics"""
    try:
        stats = ml_service.get_classification_stats(db)
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# MODULE 4: Bug Severity Prediction Routes
@router.post("/predict-severity")
def predict_severity(request: SeverityRequest, db: Session = Depends(get_db)):
    """
    Predict bug severity
    Severities: Critical, High, Medium, Low
    """
    try:
        result = ml_service.predict_bug_severity(request.description)
        return {
            "description": request.description[:100] + "..." if len(request.description) > 100 else request.description,
            "predicted_severity": result["severity"],
            "confidence": round(result["confidence"], 4),
            "probabilities": {k: round(v, 4) for k, v in result["probabilities"].items()}
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Severity prediction failed: {str(e)}")


@router.get("/severity-stats")
def get_severity_stats(db: Session = Depends(get_db)):
    """Get severity prediction statistics"""
    try:
        stats = ml_service.get_severity_stats(db)
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/predict-for-bug/{bug_id}")
def predict_for_bug(bug_id: int, db: Session = Depends(get_db)):
    """Create predictions for an existing bug"""
    from app.models.bug import BugReport
    from app.models.prediction import Prediction
    
    # Get the bug
    bug = db.query(BugReport).filter(BugReport.id == bug_id).first()
    if not bug:
        raise HTTPException(status_code=404, detail="Bug not found")
    
    # Get classification
    classification = ml_service.classify_bug_description(bug.description)
    
    # Get severity
    severity = ml_service.predict_bug_severity(bug.description)
    
    # Check if prediction already exists
    existing = db.query(Prediction).filter(Prediction.bug_id == bug_id).first()
    if existing:
        # Update existing
        existing.category = classification["category"]
        existing.severity = severity["severity"]
        existing.category_confidence = classification["confidence"]
        existing.severity_confidence = severity["confidence"]
    else:
        # Create new
        prediction = Prediction(
            bug_id=bug_id,
            category=classification["category"],
            severity=severity["severity"],
            category_confidence=classification["confidence"],
            severity_confidence=severity["confidence"]
        )
        db.add(prediction)
    
    db.commit()
    
    return {
        "bug_id": bug_id,
        "category": classification["category"],
        "severity": severity["severity"],
        "category_confidence": classification["confidence"],
        "severity_confidence": severity["confidence"]
    }
