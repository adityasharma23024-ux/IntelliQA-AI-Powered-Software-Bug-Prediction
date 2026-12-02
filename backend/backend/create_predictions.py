"""Script to create predictions for existing bugs"""
import sys
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.bug import BugReport
from app.models.prediction import Prediction
from app.services import ml_service


def create_predictions_for_all_bugs():
    """Create predictions for all existing bugs that don't have them"""
    db = SessionLocal()
    try:
        # Get all bugs
        bugs = db.query(BugReport).all()
        print(f"Found {len(bugs)} bugs in database")
        
        for bug in bugs:
            # Check if prediction already exists
            existing = db.query(Prediction).filter(Prediction.bug_id == bug.id).first()
            
            if existing:
                print(f"Bug #{bug.id} already has predictions, skipping...")
                continue
            
            print(f"\nProcessing Bug #{bug.id}: {bug.title}")
            
            # Get classification
            classification = ml_service.classify_bug_description(bug.description)
            print(f"  Category: {classification['category']} ({classification['confidence']:.2%})")
            
            # Get severity
            severity = ml_service.predict_bug_severity(bug.description)
            print(f"  Severity: {severity['severity']} ({severity['confidence']:.2%})")
            
            # Create prediction
            prediction = Prediction(
                bug_id=bug.id,
                category=classification["category"],
                severity=severity["severity"],
                category_confidence=classification["confidence"],
                severity_confidence=severity["confidence"]
            )
            db.add(prediction)
        
        db.commit()
        print(f"\n✓ Successfully created predictions for all bugs")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        db.rollback()
        sys.exit(1)
    finally:
        db.close()


if __name__ == "__main__":
    create_predictions_for_all_bugs()
