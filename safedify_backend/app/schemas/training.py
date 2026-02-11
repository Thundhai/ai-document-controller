"""Pydantic schemas for Training & Compliance endpoints."""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class TrainingRecordBase(BaseModel):
    title: str
    description: Optional[str] = None
    training_type: Optional[str] = None
    provider: Optional[str] = None
    scheduled_date: Optional[datetime] = None
    completed_date: Optional[datetime] = None
    status: str = "scheduled"
    is_mandatory: bool = False
    validity_months: Optional[int] = None
    user_id: int


class TrainingRecordCreate(TrainingRecordBase):
    pass


class TrainingRecordUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    training_type: Optional[str] = None
    provider: Optional[str] = None
    scheduled_date: Optional[datetime] = None
    completed_date: Optional[datetime] = None
    status: Optional[str] = None
    is_mandatory: Optional[bool] = None
    validity_months: Optional[int] = None
    user_id: Optional[int] = None


class TrainingRecordOut(TrainingRecordBase):
    id: int
    created_by: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
