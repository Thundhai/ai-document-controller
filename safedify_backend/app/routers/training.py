"""Training & Compliance CRUD endpoints."""

from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.models.user import User
from app.schemas.training import TrainingRecordCreate, TrainingRecordOut, TrainingRecordUpdate
from app.services import training_service

router = APIRouter()


@router.post("/", response_model=TrainingRecordOut, status_code=status.HTTP_201_CREATED)
def create(
    payload: TrainingRecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return training_service.create_training(db, payload, current_user.id)


@router.get("/", response_model=List[TrainingRecordOut])
def list_trainings(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return training_service.get_trainings(db, skip, limit)


@router.get("/{training_id}", response_model=TrainingRecordOut)
def get_training(
    training_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    record = training_service.get_training(db, training_id)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Training record not found")
    return record


@router.put("/{training_id}", response_model=TrainingRecordOut)
def update(
    training_id: int,
    payload: TrainingRecordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    record = training_service.update_training(db, training_id, payload)
    if record is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Training record not found")
    return record


@router.delete("/{training_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
    training_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not training_service.delete_training(db, training_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Training record not found")
