"""Environmental Monitoring business logic."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.environmental import EnvironmentalReading
from app.schemas.environmental import EnvironmentalReadingCreate, EnvironmentalReadingUpdate
from app.utils.helpers import apply_update


def create_reading(db: Session, payload: EnvironmentalReadingCreate, user_id: int) -> EnvironmentalReading:
    # Auto-determine compliance based on thresholds
    is_compliant = True
    if payload.threshold_min is not None and payload.value < payload.threshold_min:
        is_compliant = False
    if payload.threshold_max is not None and payload.value > payload.threshold_max:
        is_compliant = False

    reading = EnvironmentalReading(
        **payload.model_dump(),
        is_compliant=is_compliant,
        recorded_by=user_id,
    )
    db.add(reading)
    db.commit()
    db.refresh(reading)
    return reading


def get_readings(db: Session, skip: int = 0, limit: int = 100) -> List[EnvironmentalReading]:
    return db.query(EnvironmentalReading).offset(skip).limit(limit).all()


def get_reading(db: Session, reading_id: int) -> Optional[EnvironmentalReading]:
    return db.query(EnvironmentalReading).filter(EnvironmentalReading.id == reading_id).first()


def update_reading(db: Session, reading_id: int, payload: EnvironmentalReadingUpdate) -> Optional[EnvironmentalReading]:
    reading = get_reading(db, reading_id)
    if reading is None:
        return None
    apply_update(reading, payload.model_dump(exclude_unset=True))
    db.commit()
    db.refresh(reading)
    return reading


def delete_reading(db: Session, reading_id: int) -> bool:
    reading = get_reading(db, reading_id)
    if reading is None:
        return False
    db.delete(reading)
    db.commit()
    return True
