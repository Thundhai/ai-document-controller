"""Training & Compliance business logic."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.training import TrainingRecord
from app.schemas.training import TrainingRecordCreate, TrainingRecordUpdate
from app.utils.helpers import apply_update


def create_training(db: Session, payload: TrainingRecordCreate, created_by: int) -> TrainingRecord:
    record = TrainingRecord(**payload.model_dump(), created_by=created_by)
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def get_trainings(db: Session, skip: int = 0, limit: int = 100) -> List[TrainingRecord]:
    return db.query(TrainingRecord).offset(skip).limit(limit).all()


def get_training(db: Session, training_id: int) -> Optional[TrainingRecord]:
    return db.query(TrainingRecord).filter(TrainingRecord.id == training_id).first()


def update_training(db: Session, training_id: int, payload: TrainingRecordUpdate) -> Optional[TrainingRecord]:
    record = get_training(db, training_id)
    if record is None:
        return None
    apply_update(record, payload.model_dump(exclude_unset=True))
    db.commit()
    db.refresh(record)
    return record


def delete_training(db: Session, training_id: int) -> bool:
    record = get_training(db, training_id)
    if record is None:
        return False
    db.delete(record)
    db.commit()
    return True
