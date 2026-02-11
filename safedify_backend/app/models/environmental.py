"""
Safedify - Environmental Monitoring Models
Models for environmental data collection, monitoring, and alerts
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, Boolean, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from datetime import datetime
import enum

from ..database import Base


class AlertSeverity(str, enum.Enum):
    """Environmental alert severity levels"""
    INFO = "info"
    WARNING = "warning"
    CRITICAL = "critical"
    EMERGENCY = "emergency"


class AlertStatus(str, enum.Enum):
    """Alert status"""
    ACTIVE = "active"
    ACKNOWLEDGED = "acknowledged"
    RESOLVED = "resolved"
    CLOSED = "closed"


class SensorStatus(str, enum.Enum):
    """Sensor operational status"""
    ACTIVE = "active"
    INACTIVE = "inactive"
    MAINTENANCE = "maintenance"
    FAULTY = "faulty"


class Sensor(Base):
    """Environmental sensor/monitoring device"""

    __tablename__ = "sensors"

    id = Column(Integer, primary_key=True, index=True)
    sensor_code = Column(String(50), unique=True, nullable=False, index=True)

    # Sensor details
    sensor_name = Column(String(255), nullable=False)
    sensor_type = Column(String(100), nullable=False)  # Temperature, Noise, Air Quality, Gas, etc.
    measurement_unit = Column(String(50))  # °C, dB, ppm, etc.

    # Location
    location = Column(String(255), nullable=False)
    department = Column(String(100))
    latitude = Column(Float)
    longitude = Column(Float)
    installation_height = Column(Float)  # meters

    # Technical specifications
    manufacturer = Column(String(255))
    model = Column(String(100))
    serial_number = Column(String(100))
    firmware_version = Column(String(50))

    # Operational parameters
    measurement_range_min = Column(Float)
    measurement_range_max = Column(Float)
    accuracy = Column(Float)
    sampling_interval_seconds = Column(Integer, default=300)  # 5 minutes default

    # Alert thresholds
    threshold_warning_min = Column(Float)
    threshold_warning_max = Column(Float)
    threshold_critical_min = Column(Float)
    threshold_critical_max = Column(Float)

    # Status
    status = Column(SQLEnum(SensorStatus), default=SensorStatus.ACTIVE)
    is_calibrated = Column(Boolean, default=True)
    last_calibration_date = Column(DateTime(timezone=True))
    next_calibration_date = Column(DateTime(timezone=True))

    # Maintenance
    last_maintenance_date = Column(DateTime(timezone=True))
    next_maintenance_date = Column(DateTime(timezone=True))
    maintenance_notes = Column(Text)

    # Communication
    connection_type = Column(String(50))  # WiFi, Ethernet, LoRa, etc.
    ip_address = Column(String(50))
    last_communication = Column(DateTime(timezone=True))

    # Timestamps
    installed_date = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    monitoring_data = relationship("EnvironmentalMonitoring", back_populates="sensor")
    alerts = relationship("EnvironmentalAlert", back_populates="sensor")

    def __repr__(self):
        return f"<Sensor(id={self.id}, code='{self.sensor_code}', type='{self.sensor_type}')>"


class EnvironmentalMonitoring(Base):
    """Environmental monitoring data records"""

    __tablename__ = "environmental_monitoring"

    id = Column(Integer, primary_key=True, index=True)
    sensor_id = Column(Integer, ForeignKey('sensors.id', ondelete='CASCADE'), nullable=False)

    # Measurement data
    measured_value = Column(Float, nullable=False)
    measurement_unit = Column(String(50))
    measurement_timestamp = Column(DateTime(timezone=True), nullable=False)

    # Data quality
    data_quality_score = Column(Float)  # 0-100
    is_valid = Column(Boolean, default=True)
    validation_notes = Column(String(500))

    # Contextual data
    ambient_temperature = Column(Float)
    ambient_humidity = Column(Float)
    weather_condition = Column(String(100))

    # Statistical analysis
    moving_average = Column(Float)
    trend = Column(String(50))  # Increasing, Decreasing, Stable
    anomaly_detected = Column(Boolean, default=False)
    anomaly_score = Column(Float)

    # AI Analysis
    ai_analysis = Column(Text)  # AI-generated insights
    ai_prediction = Column(Float)  # Predicted next value
    ai_confidence = Column(Float)  # 0-1

    # Compliance
    exceeds_threshold = Column(Boolean, default=False)
    compliance_status = Column(String(50))  # Compliant, Warning, Non-Compliant

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    processed_at = Column(DateTime(timezone=True))

    # Relationships
    sensor = relationship("Sensor", back_populates="monitoring_data")

    def __repr__(self):
        return f"<EnvironmentalMonitoring(id={self.id}, sensor_id={self.sensor_id}, value={self.measured_value})>"


class EnvironmentalAlert(Base):
    """Environmental monitoring alerts"""

    __tablename__ = "environmental_alerts"

    id = Column(Integer, primary_key=True, index=True)
    alert_code = Column(String(50), unique=True, nullable=False, index=True)
    sensor_id = Column(Integer, ForeignKey('sensors.id'), nullable=False)

    # Alert details
    alert_type = Column(String(100), nullable=False)  # Threshold Exceeded, Sensor Malfunction, etc.
    severity = Column(SQLEnum(AlertSeverity), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text)

    # Trigger information
    triggered_at = Column(DateTime(timezone=True), nullable=False)
    trigger_value = Column(Float)
    threshold_value = Column(Float)
    measurement_unit = Column(String(50))

    # Location
    location = Column(String(255))
    affected_area = Column(String(255))

    # Impact assessment
    potential_impact = Column(Text)
    people_at_risk = Column(Integer)
    environmental_impact = Column(Text)

    # Response
    status = Column(SQLEnum(AlertStatus), default=AlertStatus.ACTIVE)
    acknowledged_by = Column(Integer, ForeignKey('users.id'))
    acknowledged_at = Column(DateTime(timezone=True))
    response_actions = Column(Text)
    responsible_person = Column(String(255))

    # Resolution
    resolved_at = Column(DateTime(timezone=True))
    resolution_notes = Column(Text)
    root_cause = Column(Text)
    preventive_measures = Column(Text)

    # Notifications
    notification_sent = Column(Boolean, default=False)
    notification_recipients = Column(Text)  # JSON array
    escalation_level = Column(Integer, default=0)

    # AI Recommendations
    ai_recommended_actions = Column(Text)
    ai_risk_assessment = Column(Text)

    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    closed_at = Column(DateTime(timezone=True))

    # Relationships
    sensor = relationship("Sensor", back_populates="alerts")

    def __repr__(self):
        return f"<EnvironmentalAlert(id={self.id}, code='{self.alert_code}', severity='{self.severity}')>"
