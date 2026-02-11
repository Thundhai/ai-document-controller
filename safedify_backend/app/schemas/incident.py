"""
Safedify - Incident Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from ..models.incident import IncidentSeverity, IncidentStatus


class IncidentBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: str
    location: str
    department: Optional[str] = None
    incident_date: datetime
    severity: IncidentSeverity
    injury_occurred: bool = False
    property_damage: bool = False
    environmental_impact: bool = False


class IncidentCreate(IncidentBase):
    incident_type_id: Optional[int] = None
    person_affected: Optional[str] = None
    witnesses: Optional[str] = None
    immediate_actions: Optional[str] = None


class IncidentUpdate(BaseModel):
    status: Optional[IncidentStatus] = None
    investigation_assigned_to: Optional[int] = None
    root_cause: Optional[str] = None
    corrective_actions: Optional[str] = None
    preventive_actions: Optional[str] = None


class IncidentResponse(IncidentBase):
    id: int
    incident_number: str
    reported_by: int
    status: IncidentStatus
    reported_date: datetime
    ai_root_cause_analysis: Optional[str] = None
    ai_preventive_recommendations: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class IncidentInvestigationCreate(BaseModel):
    investigation_method: Optional[str] = None
    sequence_of_events: Optional[str] = None
    root_causes: Optional[str] = None
    short_term_actions: Optional[str] = None
    long_term_actions: Optional[str] = None


class IncidentInvestigationResponse(BaseModel):
    id: int
    incident_id: int
    investigation_method: Optional[str] = None
    root_causes: Optional[str] = None
    ai_analysis_summary: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
