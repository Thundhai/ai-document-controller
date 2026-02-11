"""Inspection & Audit ORM model."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text

from app.database import Base


class Inspection(Base):
    __tablename__ = "inspections"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    inspection_type = Column(String(100), nullable=True)  # safety, environmental, equipment, fire
    location = Column(String(255), nullable=True)
    scheduled_date = Column(DateTime, nullable=True)
    completed_date = Column(DateTime, nullable=True)
    status = Column(String(50), default="scheduled")  # scheduled | in_progress | completed | overdue
    findings = Column(Text, nullable=True)
    compliance_score = Column(Float, nullable=True)  # 0-100
    corrective_actions = Column(Text, nullable=True)
    inspector_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
