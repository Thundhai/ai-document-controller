"""Incident Management business logic."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.incident import Incident
from app.schemas.incident import IncidentCreate, IncidentUpdate
from app.utils.helpers import apply_update


def create_incident(db: Session, payload: IncidentCreate, user_id: int) -> Incident:
    incident = Incident(**payload.model_dump(), reported_by=user_id)
    db.add(incident)
    db.commit()
    db.refresh(incident)
    return incident


def get_incidents(db: Session, skip: int = 0, limit: int = 100) -> List[Incident]:
    return db.query(Incident).offset(skip).limit(limit).all()


def get_incident(db: Session, incident_id: int) -> Optional[Incident]:
    return db.query(Incident).filter(Incident.id == incident_id).first()


def update_incident(db: Session, incident_id: int, payload: IncidentUpdate) -> Optional[Incident]:
    incident = get_incident(db, incident_id)
    if incident is None:
        return None
    apply_update(incident, payload.model_dump(exclude_unset=True))
    db.commit()
    db.refresh(incident)
    return incident


def delete_incident(db: Session, incident_id: int) -> bool:
    incident = get_incident(db, incident_id)
    if incident is None:
        return False
    db.delete(incident)
    db.commit()
    return True
