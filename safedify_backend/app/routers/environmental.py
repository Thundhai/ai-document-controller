"""Environmental Monitoring CRUD endpoints."""

from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.models.user import User
from app.schemas.environmental import (
    EnvironmentalReadingCreate,
    EnvironmentalReadingOut,
    EnvironmentalReadingUpdate,
)
from app.services import environmental_service

router = APIRouter()


@router.post("/", response_model=EnvironmentalReadingOut, status_code=status.HTTP_201_CREATED)
def create(
    payload: EnvironmentalReadingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return environmental_service.create_reading(db, payload, current_user.id)


@router.get("/", response_model=List[EnvironmentalReadingOut])
def list_readings(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return environmental_service.get_readings(db, skip, limit)


@router.get("/{reading_id}", response_model=EnvironmentalReadingOut)
def get_reading(
    reading_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    reading = environmental_service.get_reading(db, reading_id)
    if reading is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reading not found")
    return reading


@router.put("/{reading_id}", response_model=EnvironmentalReadingOut)
def update(
    reading_id: int,
    payload: EnvironmentalReadingUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    reading = environmental_service.update_reading(db, reading_id, payload)
    if reading is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reading not found")
    return reading


@router.delete("/{reading_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
    reading_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not environmental_service.delete_reading(db, reading_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Reading not found")
