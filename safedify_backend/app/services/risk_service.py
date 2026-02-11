"""Risk Assessment business logic."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy.orm import Session

from app.models.risk import RiskAssessment
from app.schemas.risk import RiskAssessmentCreate, RiskAssessmentUpdate
from app.utils.helpers import apply_update


def create_risk(db: Session, payload: RiskAssessmentCreate, user_id: int) -> RiskAssessment:
    risk = RiskAssessment(
        **payload.model_dump(),
        risk_score=payload.likelihood * payload.severity,
        created_by=user_id,
    )
    db.add(risk)
    db.commit()
    db.refresh(risk)
    return risk


def get_risks(db: Session, skip: int = 0, limit: int = 100) -> List[RiskAssessment]:
    return db.query(RiskAssessment).offset(skip).limit(limit).all()


def get_risk(db: Session, risk_id: int) -> Optional[RiskAssessment]:
    return db.query(RiskAssessment).filter(RiskAssessment.id == risk_id).first()


def update_risk(db: Session, risk_id: int, payload: RiskAssessmentUpdate) -> Optional[RiskAssessment]:
    risk = get_risk(db, risk_id)
    if risk is None:
        return None
    update_data = payload.model_dump(exclude_unset=True)
    apply_update(risk, update_data)
    # Recalculate risk score if likelihood or severity changed
    if risk.likelihood and risk.severity:
        risk.risk_score = risk.likelihood * risk.severity
    db.commit()
    db.refresh(risk)
    return risk


def delete_risk(db: Session, risk_id: int) -> bool:
    risk = get_risk(db, risk_id)
    if risk is None:
        return False
    db.delete(risk)
    db.commit()
    return True
