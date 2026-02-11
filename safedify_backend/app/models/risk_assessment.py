"""
Safedify - Risk Assessment Models
Models for risk identification, assessment, and control
"""

from sqlalchemy import Column, Integer, String, Text, Float, DateTime, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
import enum

from ..database import Base


class RiskLevel(str, enum.Enum):
    """Risk severity levels"""
    VERY_LOW = "very_low"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    VERY_HIGH = "very_high"


class RiskStatus(str, enum.Enum):
    """Risk assessment status"""
    DRAFT = "draft"
    PENDING_REVIEW = "pending_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    ACTIVE = "active"
    ARCHIVED = "archived"


class RiskAssessment(Base):
    """Risk assessment model"""

    __tablename__ = "risk_assessments"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text)

    # Location and context
    location = Column(String(255))
    department = Column(String(100))
    process_activity = Column(String(255))

    # Risk evaluation
    hazard_identified = Column(Text, nullable=False)
    potential_consequences = Column(Text)

    # Risk matrix values (1-5 scale typically)
    likelihood = Column(Integer, nullable=False)  # Probability of occurrence
    severity = Column(Integer, nullable=False)    # Impact severity
    risk_score = Column(Integer)                  # likelihood × severity
    risk_level = Column(SQLEnum(RiskLevel))

    # Controls
    existing_controls = Column(Text)
    recommended_controls = Column(Text)
    residual_risk_score = Column(Integer)
    residual_risk_level = Column(SQLEnum(RiskLevel))

    # AI Analysis
    ai_risk_analysis = Column(Text)  # AI-generated insights
    ai_recommendations = Column(Text)  # AI-generated recommendations
    ai_confidence_score = Column(Float)  # 0.0 - 1.0

    # Status and approval
    status = Column(SQLEnum(RiskStatus), default=RiskStatus.DRAFT)
    approved_by = Column(Integer, ForeignKey('users.id'))
    approved_at = Column(DateTime(timezone=True))

    # Ownership
    created_by = Column(Integer, ForeignKey('users.id'), nullable=False)
    assigned_to = Column(Integer, ForeignKey('users.id'))

    # Timestamps
    assessment_date = Column(DateTime(timezone=True), nullable=False)
    review_due_date = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    created_by_user = relationship("User", foreign_keys=[created_by], back_populates="risk_assessments")
    category_rel = relationship("RiskCategory", back_populates="risk_assessment")
    controls = relationship("RiskControl", back_populates="risk_assessment")

    def __repr__(self):
        return f"<RiskAssessment(id={self.id}, title='{self.title}', risk_level='{self.risk_level}')>"


class RiskCategory(Base):
    """Risk categories for classification"""

    __tablename__ = "risk_categories"

    id = Column(Integer, primary_key=True, index=True)
    risk_assessment_id = Column(Integer, ForeignKey('risk_assessments.id', ondelete='CASCADE'))

    # Category information
    category_name = Column(String(100), nullable=False)  # e.g., "Physical", "Chemical", "Ergonomic"
    subcategory = Column(String(100))
    priority = Column(Integer, default=1)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    risk_assessment = relationship("RiskAssessment", back_populates="category_rel")

    def __repr__(self):
        return f"<RiskCategory(id={self.id}, name='{self.category_name}')>"


class RiskControl(Base):
    """Risk control measures"""

    __tablename__ = "risk_controls"

    id = Column(Integer, primary_key=True, index=True)
    risk_assessment_id = Column(Integer, ForeignKey('risk_assessments.id', ondelete='CASCADE'))

    # Control details
    control_type = Column(String(50))  # Elimination, Substitution, Engineering, Administrative, PPE
    control_description = Column(Text, nullable=False)
    responsibility = Column(String(100))  # Who is responsible

    # Implementation
    implementation_status = Column(String(50), default="planned")  # planned, in_progress, completed
    implementation_date = Column(DateTime(timezone=True))
    target_completion_date = Column(DateTime(timezone=True))

    # Effectiveness
    effectiveness_rating = Column(Integer)  # 1-5 scale
    verification_method = Column(String(255))
    last_verified_date = Column(DateTime(timezone=True))

    # Cost
    estimated_cost = Column(Float)
    actual_cost = Column(Float)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    risk_assessment = relationship("RiskAssessment", back_populates="controls")

    def __repr__(self):
        return f"<RiskControl(id={self.id}, type='{self.control_type}', status='{self.implementation_status}')>"
