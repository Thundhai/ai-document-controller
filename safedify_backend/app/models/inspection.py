"""
Safedify - Inspection & Audit Models
Models for safety inspections, audits, and compliance checks
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, Float, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
import enum

from ..database import Base


class InspectionStatus(str, enum.Enum):
    """Inspection status"""
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    REVIEWED = "reviewed"
    CLOSED = "closed"


class ComplianceStatus(str, enum.Enum):
    """Compliance check status"""
    COMPLIANT = "compliant"
    NON_COMPLIANT = "non_compliant"
    PARTIAL_COMPLIANT = "partial_compliant"
    NOT_APPLICABLE = "not_applicable"


class Inspection(Base):
    """Safety inspection/audit model"""

    __tablename__ = "inspections"

    id = Column(Integer, primary_key=True, index=True)
    inspection_number = Column(String(50), unique=True, nullable=False, index=True)

    # Inspection details
    title = Column(String(255), nullable=False)
    description = Column(Text)
    inspection_type = Column(String(100))  # Safety, Environmental, Fire, Electrical, etc.
    template_id = Column(Integer, ForeignKey('inspection_templates.id'))

    # Location and scope
    location = Column(String(255), nullable=False)
    department = Column(String(100))
    area_scope = Column(String(255))

    # Scheduling
    scheduled_date = Column(DateTime(timezone=True), nullable=False)
    scheduled_time = Column(String(20))
    actual_start_time = Column(DateTime(timezone=True))
    actual_end_time = Column(DateTime(timezone=True))
    duration_minutes = Column(Integer)

    # Inspector
    inspector_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    inspection_team = Column(Text)  # JSON array of user IDs

    # Status
    status = Column(SQLEnum(InspectionStatus), default=InspectionStatus.SCHEDULED)
    overall_compliance = Column(SQLEnum(ComplianceStatus))

    # Scoring
    total_items = Column(Integer, default=0)
    compliant_items = Column(Integer, default=0)
    non_compliant_items = Column(Integer, default=0)
    compliance_percentage = Column(Float)

    # Findings
    critical_findings = Column(Integer, default=0)
    major_findings = Column(Integer, default=0)
    minor_findings = Column(Integer, default=0)
    observations = Column(Integer, default=0)

    # AI Analysis
    ai_inspection_summary = Column(Text)
    ai_risk_highlights = Column(Text)
    ai_recommendations = Column(Text)

    # Follow-up
    corrective_actions_required = Column(Boolean, default=False)
    follow_up_date = Column(DateTime(timezone=True))
    follow_up_completed = Column(Boolean, default=False)

    # Media
    photos_urls = Column(Text)  # JSON array of photo URLs
    report_url = Column(String(500))

    # Review and approval
    reviewed_by = Column(Integer, ForeignKey('users.id'))
    reviewed_at = Column(DateTime(timezone=True))

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    completed_at = Column(DateTime(timezone=True))

    # Relationships
    inspector_user = relationship("User", foreign_keys=[inspector_id], back_populates="inspections")
    template = relationship("InspectionTemplate", back_populates="inspections")
    items = relationship("InspectionItem", back_populates="inspection")

    def __repr__(self):
        return f"<Inspection(id={self.id}, number='{self.inspection_number}', status='{self.status}')>"


class InspectionTemplate(Base):
    """Reusable inspection templates/checklists"""

    __tablename__ = "inspection_templates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), unique=True, nullable=False)
    description = Column(Text)
    category = Column(String(100))  # Safety, Environmental, Quality, etc.

    # Template structure (JSON)
    checklist_items = Column(Text, nullable=False)  # JSON array of checklist items
    scoring_criteria = Column(Text)  # JSON scoring rules

    # Usage tracking
    version = Column(String(20), default="1.0")
    is_active = Column(Boolean, default=True)
    usage_count = Column(Integer, default=0)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    created_by = Column(Integer, ForeignKey('users.id'))

    # Relationships
    inspections = relationship("Inspection", back_populates="template")

    def __repr__(self):
        return f"<InspectionTemplate(id={self.id}, name='{self.name}')>"


class InspectionItem(Base):
    """Individual inspection checklist items and findings"""

    __tablename__ = "inspection_items"

    id = Column(Integer, primary_key=True, index=True)
    inspection_id = Column(Integer, ForeignKey('inspections.id', ondelete='CASCADE'))

    # Item details
    item_number = Column(String(20))
    category = Column(String(100))
    item_description = Column(Text, nullable=False)
    requirement_reference = Column(String(255))  # e.g., OSHA 1910.147

    # Assessment
    compliance_status = Column(SQLEnum(ComplianceStatus), nullable=False)
    finding_severity = Column(String(50))  # Critical, Major, Minor, Observation
    finding_description = Column(Text)
    evidence_description = Column(Text)

    # Corrective action
    corrective_action_required = Column(Boolean, default=False)
    corrective_action_description = Column(Text)
    responsible_person = Column(String(255))
    target_completion_date = Column(DateTime(timezone=True))
    actual_completion_date = Column(DateTime(timezone=True))
    corrective_action_status = Column(String(50))  # Open, In Progress, Completed

    # Verification
    verification_method = Column(String(255))
    verified_by = Column(Integer, ForeignKey('users.id'))
    verified_at = Column(DateTime(timezone=True))

    # Media
    photo_url = Column(String(500))
    additional_documents = Column(Text)  # JSON array

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    inspection = relationship("Inspection", back_populates="items")

    def __repr__(self):
        return f"<InspectionItem(id={self.id}, status='{self.compliance_status}')>"
