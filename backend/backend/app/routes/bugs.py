"""Bug management routes - Module 2"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.bug import BugCreate, BugUpdate, BugResponse
from app.services import bug_service

router = APIRouter()


@router.post("/", response_model=BugResponse, status_code=201)
def create_bug(bug: BugCreate, db: Session = Depends(get_db)):
    """Create a new bug report"""
    created_bug = bug_service.create_bug(db, bug)
    
    # Automatically create ML predictions for the bug
    try:
        from app.services import ml_service
        from app.models.prediction import Prediction
        
        # Get classification
        classification = ml_service.classify_bug_description(bug.description)
        
        # Get severity
        severity = ml_service.predict_bug_severity(bug.description)
        
        # Save prediction
        prediction = Prediction(
            bug_id=created_bug.id,
            category=classification["category"],
            severity=severity["severity"],
            category_confidence=classification["confidence"],
            severity_confidence=severity["confidence"]
        )
        db.add(prediction)
        db.commit()
    except Exception as e:
        # Log error but don't fail bug creation
        print(f"Warning: Could not create prediction: {e}")
    
    return created_bug


@router.get("/", response_model=List[BugResponse])
def get_bugs(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Get all bug reports"""
    bugs = bug_service.get_bugs(db, skip, limit)
    return bugs


@router.get("/search", response_model=List[BugResponse])
def search_bugs(query: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    """Search bugs by keyword"""
    bugs = bug_service.search_bugs(db, query)
    return bugs


@router.get("/{bug_id}", response_model=BugResponse)
def get_bug(bug_id: int, db: Session = Depends(get_db)):
    """Get specific bug by ID"""
    bug = bug_service.get_bug(db, bug_id)
    if not bug:
        raise HTTPException(status_code=404, detail="Bug not found")
    return bug


@router.put("/{bug_id}", response_model=BugResponse)
def update_bug(bug_id: int, bug_data: BugUpdate, db: Session = Depends(get_db)):
    """Update bug report"""
    bug = bug_service.update_bug(db, bug_id, bug_data)
    if not bug:
        raise HTTPException(status_code=404, detail="Bug not found")
    return bug


@router.delete("/{bug_id}", status_code=204)
def delete_bug(bug_id: int, db: Session = Depends(get_db)):
    """Delete bug report"""
    success = bug_service.delete_bug(db, bug_id)
    if not success:
        raise HTTPException(status_code=404, detail="Bug not found")
    return None
