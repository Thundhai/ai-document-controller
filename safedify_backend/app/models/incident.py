"""
Safedify - Incident Management Models
Models for incident reporting, tracking, and investigation
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
import enum

from ..database import Base


class IncidentSeverity(str, enum.Enum):
    """Incident severity levels"""
    MINOR = "minor"
    MODERATE = "moderate"
    SERIOUS = "serious"
    MAJOR = "major"
    CRITICAL = "critical"


class IncidentStatus(str, enum.Enum):
    """Incident investigation status"""
    REPORTED = "reported"
    UNDER_INVESTIGATION = "under_investigation"
    ACTION_REQUIRED = "action_required"
    RESOLVED = "resolved"
    CLOSED = "closed"


class Incident(Base):
    """Incident report model"""

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    incident_number = Column(String(50), unique=True, nullable=False, index=True)

    # Incident details
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    incident_type_id = Column(Integer, ForeignKey('incident_types.id'))

    # Location and time
    location = Column(String(255), nullable=False)
    department = Column(String(100))
    incident_date = Column(DateTime(timezone=True), nullable=False)
    reported_date = Column(DateTime(timezone=True), server_default=func.now())

    # People involved
    reported_by = Column(Integer, ForeignKey('users.id'), nullable=False)
    person_affected = Column(String(255))  # Name of affected person
    witnesses = Column(Text)  # Comma-separated witness names

    # Severity and impact
    severity = Column(SQLEnum(IncidentSeverity), nullable=False)
    injury_occurred = Column(Boolean, default=False)
    property_damage = Column(Boolean, default=False)
    environmental_impact = Column(Boolean, default=False)
    work_days_lost = Column(Integer, default=0)

    # Investigation
    status = Column(SQLEnum(IncidentStatus), default=IncidentStatus.REPORTED)
    investigation_assigned_to = Column(Integer, ForeignKey('users.id'))
    investigation_deadline = Column(DateTime(timezone=True))

    # Immediate actions taken
    immediate_actions = Column(Text)

    # Root cause analysis (AI-assisted)
    root_cause = Column(Text)
    contributing_factors = Column(Text)
    ai_root_cause_analysis = Column(Text)
    ai_preventive_recommendations = Column(Text)

    # Corrective actions
    corrective_actions = Column(Text)
    preventive_actions = Column(Text)
    action_completion_date = Column(DateTime(timezone=True))

    # Media and evidence
    photos_urls = Column(Text)  # JSON array of photo URLs
    documents_urls = Column(Text)  # JSON array of document URLs

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    closed_at = Column(DateTime(timezone=True))

    # Relationships
    reported_by_user = relationship("User", foreign_keys=[reported_by], back_populates="incidents")
    incident_type = relationship("IncidentType", back_populates="incidents")
    investigation = relationship("IncidentInvestigation", back_populates="incident", uselist=False)

    def __repr__(self):
        return f"<Incident(id={self.id}, number='{self.incident_number}', severity='{self.severity}')>"


class IncidentType(Base):
    """Incident types/categories"""

    __tablename__ = "incident_types"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(String(255))
    category = Column(String(50))  # Safety, Environmental, Security, etc.

    # Notification settings
    requires_immediate_notification = Column(Boolean, default=False)
    notification_recipients = Column(Text)  # JSON array of user IDs or emails

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    incidents = relationship("Incident", back_populates="incident_type")

    def __repr__(self):
        return f"<IncidentType(id={self.id}, name='{self.name}')>"


class IncidentInvestigation(Base):
    """Detailed incident investigation"""

    __tablename__ = "incident_investigations"

    id = Column(Integer, primary_key=True, index=True)
    incident_id = Column(Integer, ForeignKey('incidents.id', ondelete='CASCADE'), unique=True)

    # Investigation team
    lead_investigator_id = Column(Integer, ForeignKey('users.id'))
    team_members = Column(Text)  # JSON array of user IDs

    # Investigation process
    investigation_started = Column(DateTime(timezone=True))
    investigation_completed = Column(DateTime(timezone=True))
    investigation_method = Column(String(100))  # 5 Whys, Fishbone, Fault Tree, etc.

    # Findings
    sequence_of_events = Column(Text)
    root_causes = Column(Text)
    contributing_factors_detailed = Column(Text)
    evidence_collected = Column(Text)

    # Analysis
    why_analysis = Column(Text)  # 5 Whys analysis
    fishbone_categories = Column(Text)  # JSON for fishbone diagram
    ai_analysis_summary = Column(Text)

    # Recommendations
    short_term_actions = Column(Text)
    long_term_actions = Column(Text)
    lessons_learned = Column(Text)

    # Review and approval
    reviewed_by = Column(Integer, ForeignKey('users.id'))
    reviewed_at = Column(DateTime(timezone=True))
    approved_by = Column(Integer, ForeignKey('users.id'))
    approved_at = Column(DateTime(timezone=True))

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    incident = relationship("Incident", back_populates="investigation")

    def __repr__(self):
        return f"<IncidentInvestigation(id={self.id}, incident_id={self.incident_id})>"
