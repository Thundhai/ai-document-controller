"""Pydantic schemas for Environmental Monitoring endpoints."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class EnvironmentalReadingBase(BaseModel):
    parameter: str  # air_quality, noise, temperature, humidity, chemical
    value: float
    unit: str
    location: Optional[str] = None
    threshold_min: Optional[float] = None
    threshold_max: Optional[float] = None
    is_compliant: bool = True
    notes: Optional[str] = None


class EnvironmentalReadingCreate(EnvironmentalReadingBase):
    pass


class EnvironmentalReadingUpdate(BaseModel):
    parameter: Optional[str] = None
    value: Optional[float] = None
    unit: Optional[str] = None
    location: Optional[str] = None
    threshold_min: Optional[float] = None
    threshold_max: Optional[float] = None
    is_compliant: Optional[bool] = None
    notes: Optional[str] = None


class EnvironmentalReadingOut(EnvironmentalReadingBase):
    id: int
    recorded_by: int
    recorded_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True
