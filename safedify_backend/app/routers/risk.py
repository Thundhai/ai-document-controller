"""Risk Assessment CRUD endpoints."""

from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.models.user import User
from app.schemas.risk import RiskAssessmentCreate, RiskAssessmentOut, RiskAssessmentUpdate
from app.services import risk_service

router = APIRouter()


@router.post("/", response_model=RiskAssessmentOut, status_code=status.HTTP_201_CREATED)
def create(
    payload: RiskAssessmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return risk_service.create_risk(db, payload, current_user.id)


@router.get("/", response_model=List[RiskAssessmentOut])
def list_risks(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return risk_service.get_risks(db, skip, limit)


@router.get("/{risk_id}", response_model=RiskAssessmentOut)
def get_risk(
    risk_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    risk = risk_service.get_risk(db, risk_id)
    if risk is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Risk assessment not found")
    return risk


@router.put("/{risk_id}", response_model=RiskAssessmentOut)
def update(
    risk_id: int,
    payload: RiskAssessmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    risk = risk_service.update_risk(db, risk_id, payload)
    if risk is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Risk assessment not found")
    return risk


@router.delete("/{risk_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
    risk_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not risk_service.delete_risk(db, risk_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Risk assessment not found")
