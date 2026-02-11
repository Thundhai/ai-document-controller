"""Pydantic schemas for Risk Assessment endpoints."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class RiskAssessmentBase(BaseModel):
    title: str
    description: Optional[str] = None
    location: Optional[str] = None
    category: Optional[str] = None
    likelihood: int = Field(..., ge=1, le=5)
    severity: int = Field(..., ge=1, le=5)
    status: str = "open"
    mitigation_plan: Optional[str] = None
    assigned_to: Optional[int] = None


class RiskAssessmentCreate(RiskAssessmentBase):
    pass


class RiskAssessmentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    location: Optional[str] = None
    category: Optional[str] = None
    likelihood: Optional[int] = Field(None, ge=1, le=5)
    severity: Optional[int] = Field(None, ge=1, le=5)
    status: Optional[str] = None
    mitigation_plan: Optional[str] = None
    assigned_to: Optional[int] = None


class RiskAssessmentOut(RiskAssessmentBase):
    id: int
    risk_score: Optional[float] = None
    created_by: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
