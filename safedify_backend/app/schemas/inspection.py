"""Pydantic schemas for Inspection & Audit endpoints."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class InspectionBase(BaseModel):
    title: str
    inspection_type: Optional[str] = None
    location: Optional[str] = None
    scheduled_date: Optional[datetime] = None
    completed_date: Optional[datetime] = None
    status: str = "scheduled"
    findings: Optional[str] = None
    compliance_score: Optional[float] = Field(None, ge=0, le=100)
    corrective_actions: Optional[str] = None


class InspectionCreate(InspectionBase):
    pass


class InspectionUpdate(BaseModel):
    title: Optional[str] = None
    inspection_type: Optional[str] = None
    location: Optional[str] = None
    scheduled_date: Optional[datetime] = None
    completed_date: Optional[datetime] = None
    status: Optional[str] = None
    findings: Optional[str] = None
    compliance_score: Optional[float] = Field(None, ge=0, le=100)
    corrective_actions: Optional[str] = None


class InspectionOut(InspectionBase):
    id: int
    inspector_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
