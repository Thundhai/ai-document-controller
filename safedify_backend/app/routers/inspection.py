"""Inspection & Audit CRUD endpoints."""

from __future__ import annotations

from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.models.user import User
from app.schemas.inspection import InspectionCreate, InspectionOut, InspectionUpdate
from app.services import inspection_service

router = APIRouter()


@router.post("/", response_model=InspectionOut, status_code=status.HTTP_201_CREATED)
def create(
    payload: InspectionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return inspection_service.create_inspection(db, payload, current_user.id)


@router.get("/", response_model=List[InspectionOut])
def list_inspections(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return inspection_service.get_inspections(db, skip, limit)


@router.get("/{inspection_id}", response_model=InspectionOut)
def get_inspection(
    inspection_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    inspection = inspection_service.get_inspection(db, inspection_id)
    if inspection is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Inspection not found")
    return inspection


@router.put("/{inspection_id}", response_model=InspectionOut)
def update(
    inspection_id: int,
    payload: InspectionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    inspection = inspection_service.update_inspection(db, inspection_id, payload)
    if inspection is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Inspection not found")
    return inspection


@router.delete("/{inspection_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete(
    inspection_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if not inspection_service.delete_inspection(db, inspection_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Inspection not found")
