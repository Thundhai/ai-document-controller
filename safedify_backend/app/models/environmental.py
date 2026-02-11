"""Environmental Monitoring ORM model."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, String, Text

from app.database import Base


class EnvironmentalReading(Base):
    __tablename__ = "environmental_readings"

    id = Column(Integer, primary_key=True, index=True)
    parameter = Column(String(100), nullable=False)  # air_quality, noise, temperature, humidity, chemical
    value = Column(Float, nullable=False)
    unit = Column(String(50), nullable=False)  # ppm, dB, °C, %, mg/m³
    location = Column(String(255), nullable=True)
    threshold_min = Column(Float, nullable=True)
    threshold_max = Column(Float, nullable=True)
    is_compliant = Column(Boolean, default=True)
    notes = Column(Text, nullable=True)
    recorded_by = Column(Integer, ForeignKey("users.id"), nullable=False)
    recorded_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
