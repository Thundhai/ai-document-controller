"""
Safedify - Training Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from ..models.training import TrainingStatus, CompletionStatus


class TrainingBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    training_type: str
    category: Optional[str] = None
    duration_hours: float
    is_mandatory: bool = False


class TrainingCreate(TrainingBase):
    training_code: str
    validity_period_months: Optional[int] = None
    has_assessment: bool = False
    passing_score: float = 70.0


class TrainingUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_active: bool = True


class TrainingResponse(TrainingBase):
    id: int
    training_code: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


class TrainingSessionCreate(BaseModel):
    session_code: str
    session_date: datetime
    location: str
    max_participants: Optional[int] = None
    is_virtual: bool = False


class TrainingSessionResponse(BaseModel):
    id: int
    session_code: str
    training_id: int
    session_date: datetime
    status: TrainingStatus
    registered_count: int = 0
    attended_count: int = 0

    class Config:
        from_attributes = True


class TrainingRecordCreate(BaseModel):
    training_id: int
    session_id: Optional[int] = None
    enrollment_type: Optional[str] = None


class TrainingRecordResponse(BaseModel):
    id: int
    user_id: int
    training_id: int
    completion_status: CompletionStatus
    enrollment_date: datetime
    completion_date: Optional[datetime] = None
    certificate_issued: bool = False
    is_valid: bool = True

    class Config:
        from_attributes = True
