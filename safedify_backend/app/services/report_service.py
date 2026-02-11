"""Reporting Engine – aggregation queries for dashboards."""

from __future__ import annotations

from typing import Any, Dict

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.environmental import EnvironmentalReading
from app.models.incident import Incident
from app.models.inspection import Inspection
from app.models.risk import RiskAssessment
from app.models.training import TrainingRecord


def get_dashboard_summary(db: Session) -> Dict[str, Any]:
    """Return high-level counts for the main dashboard."""
    return {
        "total_risks": db.query(func.count(RiskAssessment.id)).scalar() or 0,
        "open_risks": (
            db.query(func.count(RiskAssessment.id))
            .filter(RiskAssessment.status == "open")
            .scalar()
            or 0
        ),
        "total_incidents": db.query(func.count(Incident.id)).scalar() or 0,
        "open_incidents": (
            db.query(func.count(Incident.id))
            .filter(Incident.status.in_(["reported", "investigating"]))
            .scalar()
            or 0
        ),
        "total_inspections": db.query(func.count(Inspection.id)).scalar() or 0,
        "overdue_inspections": (
            db.query(func.count(Inspection.id))
            .filter(Inspection.status == "overdue")
            .scalar()
            or 0
        ),
        "total_trainings": db.query(func.count(TrainingRecord.id)).scalar() or 0,
        "total_env_readings": db.query(func.count(EnvironmentalReading.id)).scalar() or 0,
        "non_compliant_readings": (
            db.query(func.count(EnvironmentalReading.id))
            .filter(EnvironmentalReading.is_compliant == False)  # noqa: E712
            .scalar()
            or 0
        ),
    }


def get_risk_severity_breakdown(db: Session) -> Dict[str, Any]:
    """Group risk assessments by status and average risk score."""
    rows = (
        db.query(
            RiskAssessment.status,
            func.count(RiskAssessment.id).label("count"),
            func.avg(RiskAssessment.risk_score).label("avg_score"),
        )
        .group_by(RiskAssessment.status)
        .all()
    )
    return {
        "breakdown": [
            {"status": r.status, "count": r.count, "avg_score": round(float(r.avg_score or 0), 2)}
            for r in rows
        ]
    }


def get_incident_severity_breakdown(db: Session) -> Dict[str, Any]:
    """Group incidents by severity."""
    rows = (
        db.query(
            Incident.severity,
            func.count(Incident.id).label("count"),
        )
        .group_by(Incident.severity)
        .all()
    )
    return {
        "breakdown": [{"severity": r.severity, "count": r.count} for r in rows]
    }
