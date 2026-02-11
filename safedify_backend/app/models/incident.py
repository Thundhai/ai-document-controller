"""Incident Management ORM model."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text

from app.database import Base


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    incident_type = Column(String(100), nullable=True)  # injury, near_miss, property_damage, environmental
    severity = Column(String(50), default="low")  # low | medium | high | critical
    location = Column(String(255), nullable=True)
    date_occurred = Column(DateTime, nullable=True)
    status = Column(String(50), default="reported")  # reported | investigating | resolved | closed
    root_cause = Column(Text, nullable=True)
    corrective_action = Column(Text, nullable=True)
    reported_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
