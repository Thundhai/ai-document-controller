"""Pydantic schemas for Incident Management endpoints."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class IncidentBase(BaseModel):
    title: str
    description: Optional[str] = None
    incident_type: Optional[str] = None
    severity: str = "low"
    location: Optional[str] = None
    date_occurred: Optional[datetime] = None
    status: str = "reported"
    root_cause: Optional[str] = None
    corrective_action: Optional[str] = None
    assigned_to: Optional[int] = None


class IncidentCreate(IncidentBase):
    pass


class IncidentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    incident_type: Optional[str] = None
    severity: Optional[str] = None
    location: Optional[str] = None
    date_occurred: Optional[datetime] = None
    status: Optional[str] = None
    root_cause: Optional[str] = None
    corrective_action: Optional[str] = None
    assigned_to: Optional[int] = None


class IncidentOut(IncidentBase):
    id: int
    reported_by: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
