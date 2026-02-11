"""Inspection & Audit business logic."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.inspection import Inspection
from app.schemas.inspection import InspectionCreate, InspectionUpdate
from app.utils.helpers import apply_update


def create_inspection(db: Session, payload: InspectionCreate, inspector_id: int) -> Inspection:
    inspection = Inspection(**payload.model_dump(), inspector_id=inspector_id)
    db.add(inspection)
    db.commit()
    db.refresh(inspection)
    return inspection


def get_inspections(db: Session, skip: int = 0, limit: int = 100) -> List[Inspection]:
    return db.query(Inspection).offset(skip).limit(limit).all()


def get_inspection(db: Session, inspection_id: int) -> Optional[Inspection]:
    return db.query(Inspection).filter(Inspection.id == inspection_id).first()


def update_inspection(db: Session, inspection_id: int, payload: InspectionUpdate) -> Optional[Inspection]:
    inspection = get_inspection(db, inspection_id)
    if inspection is None:
        return None
    apply_update(inspection, payload.model_dump(exclude_unset=True))
    db.commit()
    db.refresh(inspection)
    return inspection


def delete_inspection(db: Session, inspection_id: int) -> bool:
    inspection = get_inspection(db, inspection_id)
    if inspection is None:
        return False
    db.delete(inspection)
    db.commit()
    return True
