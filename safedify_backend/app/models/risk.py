"""Risk Assessment ORM model."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text

from app.database import Base


class RiskAssessment(Base):
    __tablename__ = "risk_assessments"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    location = Column(String(255), nullable=True)
    category = Column(String(100), nullable=True)  # e.g. chemical, mechanical, electrical
    likelihood = Column(Integer, nullable=False)  # 1-5
    severity = Column(Integer, nullable=False)  # 1-5
    risk_score = Column(Float, nullable=True)  # likelihood * severity
    status = Column(String(50), default="open")  # open | mitigated | closed
    mitigation_plan = Column(Text, nullable=True)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
