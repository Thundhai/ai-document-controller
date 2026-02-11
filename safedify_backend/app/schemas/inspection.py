"""
Safedify - Inspection Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from ..models.inspection import InspectionStatus, ComplianceStatus


class InspectionBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    inspection_type: str
    location: str
    department: Optional[str] = None
    scheduled_date: datetime


class InspectionCreate(InspectionBase):
    template_id: Optional[int] = None
    area_scope: Optional[str] = None


class InspectionUpdate(BaseModel):
    status: Optional[InspectionStatus] = None
    overall_compliance: Optional[ComplianceStatus] = None
    corrective_actions_required: bool = False


class InspectionResponse(InspectionBase):
    id: int
    inspection_number: str
    inspector_id: int
    status: InspectionStatus
    total_items: int = 0
    compliant_items: int = 0
    compliance_percentage: Optional[float] = None
    ai_inspection_summary: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class InspectionItemCreate(BaseModel):
    item_description: str
    compliance_status: ComplianceStatus
    finding_description: Optional[str] = None
    corrective_action_description: Optional[str] = None


class InspectionItemResponse(BaseModel):
    id: int
    item_description: str
    compliance_status: ComplianceStatus
    finding_severity: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
