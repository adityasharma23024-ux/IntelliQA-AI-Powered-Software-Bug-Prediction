"""Test case prioritization routes - Module 5"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.test_case import TestCaseCreate, TestCaseUpdate, TestCaseResponse
from app.services import test_service

router = APIRouter()


@router.post("/", response_model=TestCaseResponse, status_code=201)
def create_test_case(test_data: TestCaseCreate, db: Session = Depends(get_db)):
    """Create a new test case with automatic risk scoring and prioritization"""
    try:
        test_case = test_service.create_test_case(db, test_data)
        return test_case
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=List[TestCaseResponse])
def get_test_cases(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Get all test cases"""
    test_cases = test_service.get_test_cases(db, skip, limit)
    return test_cases


@router.get("/prioritized", response_model=List[TestCaseResponse])
def get_prioritized_test_cases(db: Session = Depends(get_db)):
    """
    Get test cases prioritized by risk score
    
    Test cases are ordered by:
    1. Priority (High > Medium > Low)
    2. Risk score (highest first within each priority)
    
    Includes recommended execution_order field.
    """
    test_cases = test_service.get_prioritized_test_cases(db)
    return test_cases


@router.get("/{test_id}", response_model=TestCaseResponse)
def get_test_case(test_id: int, db: Session = Depends(get_db)):
    """Get specific test case by ID"""
    test_case = test_service.get_test_case(db, test_id)
    if not test_case:
        raise HTTPException(status_code=404, detail="Test case not found")
    return test_case


@router.put("/{test_id}", response_model=TestCaseResponse)
def update_test_case(test_id: int, test_data: TestCaseUpdate, db: Session = Depends(get_db)):
    """Update test case (automatically recalculates risk score and priority)"""
    test_case = test_service.update_test_case(db, test_id, test_data)
    if not test_case:
        raise HTTPException(status_code=404, detail="Test case not found")
    return test_case


@router.delete("/{test_id}", status_code=204)
def delete_test_case(test_id: int, db: Session = Depends(get_db)):
    """Delete test case"""
    success = test_service.delete_test_case(db, test_id)
    if not success:
        raise HTTPException(status_code=404, detail="Test case not found")
    return None
