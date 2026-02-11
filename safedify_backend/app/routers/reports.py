"""Reporting Engine endpoints – dashboard summaries and breakdowns."""

from __future__ import annotations

from typing import Any, Dict

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user, get_db
from app.models.user import User
from app.services import report_service

router = APIRouter()


@router.get("/dashboard", response_model=Dict[str, Any])
def dashboard_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """High-level counts for the main dashboard."""
    return report_service.get_dashboard_summary(db)


@router.get("/risks/breakdown", response_model=Dict[str, Any])
def risk_breakdown(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Risk assessments grouped by status with average scores."""
    return report_service.get_risk_severity_breakdown(db)


@router.get("/incidents/breakdown", response_model=Dict[str, Any])
def incident_breakdown(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Incidents grouped by severity."""
    return report_service.get_incident_severity_breakdown(db)
