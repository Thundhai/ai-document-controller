"""
Safedify - Risk Assessment Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from ..models.risk_assessment import RiskLevel, RiskStatus


class RiskAssessmentBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    location: Optional[str] = None
    department: Optional[str] = None
    process_activity: Optional[str] = None
    hazard_identified: str
    potential_consequences: Optional[str] = None
    likelihood: int = Field(..., ge=1, le=5)
    severity: int = Field(..., ge=1, le=5)
    existing_controls: Optional[str] = None
    recommended_controls: Optional[str] = None


class RiskAssessmentCreate(RiskAssessmentBase):
    assessment_date: datetime
    assigned_to: Optional[int] = None


class RiskAssessmentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[RiskStatus] = None
    recommended_controls: Optional[str] = None
    assigned_to: Optional[int] = None


class RiskAssessmentResponse(RiskAssessmentBase):
    id: int
    risk_score: Optional[int] = None
    risk_level: Optional[RiskLevel] = None
    status: RiskStatus
    created_by: int
    assessment_date: datetime
    created_at: datetime
    ai_risk_analysis: Optional[str] = None
    ai_recommendations: Optional[str] = None

    class Config:
        from_attributes = True


class RiskControlCreate(BaseModel):
    control_type: str
    control_description: str
    responsibility: Optional[str] = None
    target_completion_date: Optional[datetime] = None


class RiskControlResponse(BaseModel):
    id: int
    control_type: str
    control_description: str
    implementation_status: str
    created_at: datetime

    class Config:
        from_attributes = True
