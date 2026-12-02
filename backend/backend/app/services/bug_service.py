"""Bug management service"""
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional
from app.models.bug import BugReport
from app.models.prediction import Prediction
from app.schemas.bug import BugCreate, BugUpdate


def create_bug(db: Session, bug_data: BugCreate, user_id: Optional[int] = None) -> BugReport:
    """Create a new bug report"""
    bug = BugReport(
        title=bug_data.title,
        description=bug_data.description,
        project_name=bug_data.project_name,
        reporter_name=bug_data.reporter_name,
        user_id=user_id
    )
    db.add(bug)
    db.commit()
    db.refresh(bug)
    return bug


def get_bug(db: Session, bug_id: int) -> Optional[BugReport]:
    """Get bug by ID"""
    return db.query(BugReport).filter(BugReport.id == bug_id).first()


def get_bugs(db: Session, skip: int = 0, limit: int = 100) -> List[BugReport]:
    """Get all bugs with pagination"""
    return db.query(BugReport).order_by(BugReport.created_at.desc()).offset(skip).limit(limit).all()


def search_bugs(db: Session, query: str) -> List[BugReport]:
    """Search bugs by title or description"""
    search_term = f"%{query}%"
    return db.query(BugReport).filter(
        or_(
            BugReport.title.ilike(search_term),
            BugReport.description.ilike(search_term),
            BugReport.project_name.ilike(search_term)
        )
    ).order_by(BugReport.created_at.desc()).all()


def update_bug(db: Session, bug_id: int, bug_data: BugUpdate) -> Optional[BugReport]:
    """Update bug report"""
    bug = get_bug(db, bug_id)
    if not bug:
        return None
    
    update_data = bug_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(bug, key, value)
    
    db.commit()
    db.refresh(bug)
    return bug


def delete_bug(db: Session, bug_id: int) -> bool:
    """Delete bug report"""
    bug = get_bug(db, bug_id)
    if not bug:
        return False
    
    db.delete(bug)
    db.commit()
    return True


def get_bug_count(db: Session) -> int:
    """Get total bug count"""
    return db.query(BugReport).count()


def get_bugs_by_status(db: Session, status: str) -> List[BugReport]:
    """Get bugs by status"""
    return db.query(BugReport).filter(BugReport.status == status).all()
