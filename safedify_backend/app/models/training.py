"""
Safedify - Training & Compliance Models
Models for training management, tracking, and compliance
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Boolean, Float, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
import enum

from ..database import Base


class TrainingStatus(str, enum.Enum):
    """Training session status"""
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class CompletionStatus(str, enum.Enum):
    """Training completion status for participants"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    EXPIRED = "expired"


class Training(Base):
    """Training course/program model"""

    __tablename__ = "trainings"

    id = Column(Integer, primary_key=True, index=True)
    training_code = Column(String(50), unique=True, nullable=False, index=True)

    # Training details
    title = Column(String(255), nullable=False)
    description = Column(Text)
    training_type = Column(String(100))  # Safety Induction, HAZMAT, Fire Safety, etc.
    category = Column(String(100))  # HSE, Compliance, Technical, etc.

    # Requirements
    is_mandatory = Column(Boolean, default=False)
    regulatory_requirement = Column(String(255))  # e.g., OSHA 1910.120
    target_audience = Column(Text)  # JSON array of roles/departments

    # Duration and validity
    duration_hours = Column(Float, nullable=False)
    validity_period_months = Column(Integer)  # Training validity (e.g., 12 months)
    renewal_required = Column(Boolean, default=False)
    renewal_reminder_days = Column(Integer, default=30)

    # Content
    objectives = Column(Text)
    course_outline = Column(Text)
    prerequisites = Column(Text)

    # Materials
    materials_url = Column(String(500))
    presentation_url = Column(String(500))
    video_url = Column(String(500))
    documents = Column(Text)  # JSON array of document URLs

    # Assessment
    has_assessment = Column(Boolean, default=False)
    passing_score = Column(Float, default=70.0)
    certificate_issued = Column(Boolean, default=True)
    certificate_template_url = Column(String(500))

    # Instructor/Provider
    instructor_name = Column(String(255))
    provider_organization = Column(String(255))

    # Status
    is_active = Column(Boolean, default=True)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    created_by = Column(Integer, ForeignKey('users.id'))

    # Relationships
    sessions = relationship("TrainingSession", back_populates="training")
    records = relationship("TrainingRecord", back_populates="training")

    def __repr__(self):
        return f"<Training(id={self.id}, code='{self.training_code}', title='{self.title}')>"


class TrainingSession(Base):
    """Scheduled training session/class"""

    __tablename__ = "training_sessions"

    id = Column(Integer, primary_key=True, index=True)
    session_code = Column(String(50), unique=True, nullable=False, index=True)
    training_id = Column(Integer, ForeignKey('trainings.id', ondelete='CASCADE'))

    # Session details
    session_date = Column(DateTime(timezone=True), nullable=False)
    start_time = Column(String(20))
    end_time = Column(String(20))
    location = Column(String(255))
    venue_details = Column(Text)

    # Virtual session
    is_virtual = Column(Boolean, default=False)
    virtual_meeting_url = Column(String(500))
    virtual_platform = Column(String(100))  # Zoom, Teams, etc.

    # Capacity
    max_participants = Column(Integer)
    registered_count = Column(Integer, default=0)
    attended_count = Column(Integer, default=0)
    completed_count = Column(Integer, default=0)

    # Instructor
    instructor_id = Column(Integer, ForeignKey('users.id'))
    co_instructors = Column(Text)  # JSON array of user IDs

    # Status
    status = Column(SQLEnum(TrainingStatus), default=TrainingStatus.SCHEDULED)

    # Feedback and evaluation
    average_rating = Column(Float)
    feedback_count = Column(Integer, default=0)
    session_notes = Column(Text)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    completed_at = Column(DateTime(timezone=True))

    # Relationships
    training = relationship("Training", back_populates="sessions")

    def __repr__(self):
        return f"<TrainingSession(id={self.id}, code='{self.session_code}', status='{self.status}')>"


class TrainingRecord(Base):
    """Individual training completion records"""

    __tablename__ = "training_records"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    training_id = Column(Integer, ForeignKey('trainings.id', ondelete='CASCADE'), nullable=False)
    session_id = Column(Integer, ForeignKey('training_sessions.id'))

    # Enrollment
    enrolled_date = Column(DateTime(timezone=True), server_default=func.now())
    enrollment_type = Column(String(50))  # Mandatory, Voluntary, Recommended

    # Attendance
    attendance_status = Column(String(50))  # Present, Absent, Partial
    attendance_percentage = Column(Float)

    # Completion
    completion_status = Column(SQLEnum(CompletionStatus), default=CompletionStatus.NOT_STARTED)
    start_date = Column(DateTime(timezone=True))
    completion_date = Column(DateTime(timezone=True))

    # Assessment
    assessment_score = Column(Float)
    assessment_passed = Column(Boolean)
    assessment_attempts = Column(Integer, default=0)

    # Certificate
    certificate_issued = Column(Boolean, default=False)
    certificate_number = Column(String(100), unique=True)
    certificate_url = Column(String(500))
    certificate_issue_date = Column(DateTime(timezone=True))

    # Validity
    expiry_date = Column(DateTime(timezone=True))
    is_valid = Column(Boolean, default=True)
    renewal_due_date = Column(DateTime(timezone=True))
    renewal_reminder_sent = Column(Boolean, default=False)

    # Feedback
    participant_rating = Column(Float)  # 1-5 stars
    participant_feedback = Column(Text)
    instructor_notes = Column(Text)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="training_records")
    training = relationship("Training", back_populates="records")

    def __repr__(self):
        return f"<TrainingRecord(id={self.id}, user_id={self.user_id}, status='{self.completion_status}')>"
