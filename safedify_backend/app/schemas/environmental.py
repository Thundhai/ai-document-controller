"""
Safedify - Environmental Monitoring Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from ..models.environmental import AlertSeverity, AlertStatus, SensorStatus


class SensorBase(BaseModel):
    sensor_name: str = Field(..., max_length=255)
    sensor_type: str
    location: str
    measurement_unit: Optional[str] = None


class SensorCreate(SensorBase):
    sensor_code: str
    threshold_warning_max: Optional[float] = None
    threshold_critical_max: Optional[float] = None
    sampling_interval_seconds: int = 300


class SensorUpdate(BaseModel):
    sensor_name: Optional[str] = None
    status: Optional[SensorStatus] = None
    threshold_warning_max: Optional[float] = None
    threshold_critical_max: Optional[float] = None


class SensorResponse(SensorBase):
    id: int
    sensor_code: str
    status: SensorStatus
    is_calibrated: bool
    created_at: datetime

    class Config:
        from_attributes = True


class MonitoringDataCreate(BaseModel):
    sensor_id: int
    measured_value: float
    measurement_timestamp: datetime
    measurement_unit: Optional[str] = None


class MonitoringDataResponse(BaseModel):
    id: int
    sensor_id: int
    measured_value: float
    measurement_timestamp: datetime
    exceeds_threshold: bool = False
    ai_analysis: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class AlertCreate(BaseModel):
    sensor_id: int
    alert_type: str
    severity: AlertSeverity
    title: str
    description: Optional[str] = None
    trigger_value: Optional[float] = None


class AlertResponse(BaseModel):
    id: int
    alert_code: str
    sensor_id: int
    severity: AlertSeverity
    title: str
    status: AlertStatus
    triggered_at: datetime
    ai_recommended_actions: Optional[str] = None

    class Config:
        from_attributes = True
