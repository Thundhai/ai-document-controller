"""
Safedify - Pydantic Schemas
Exports all Pydantic schemas for API request/response validation
"""

from .user import (
    UserCreate, UserUpdate, UserResponse, UserLogin,
    RoleCreate, RoleResponse, Token, TokenData
)
from .risk_assessment import (
    RiskAssessmentCreate, RiskAssessmentUpdate, RiskAssessmentResponse,
    RiskControlCreate, RiskControlResponse
)
from .incident import (
    IncidentCreate, IncidentUpdate, IncidentResponse,
    IncidentInvestigationCreate, IncidentInvestigationResponse
)
from .inspection import (
    InspectionCreate, InspectionUpdate, InspectionResponse,
    InspectionItemCreate, InspectionItemResponse
)
from .training import (
    TrainingCreate, TrainingUpdate, TrainingResponse,
    TrainingSessionCreate, TrainingSessionResponse,
    TrainingRecordCreate, TrainingRecordResponse
)
from .environmental import (
    SensorCreate, SensorUpdate, SensorResponse,
    MonitoringDataCreate, MonitoringDataResponse,
    AlertCreate, AlertResponse
)

__all__ = [
    # User schemas
    "UserCreate", "UserUpdate", "UserResponse", "UserLogin",
    "RoleCreate", "RoleResponse", "Token", "TokenData",

    # Risk Assessment schemas
    "RiskAssessmentCreate", "RiskAssessmentUpdate", "RiskAssessmentResponse",
    "RiskControlCreate", "RiskControlResponse",

    # Incident schemas
    "IncidentCreate", "IncidentUpdate", "IncidentResponse",
    "IncidentInvestigationCreate", "IncidentInvestigationResponse",

    # Inspection schemas
    "InspectionCreate", "InspectionUpdate", "InspectionResponse",
    "InspectionItemCreate", "InspectionItemResponse",

    # Training schemas
    "TrainingCreate", "TrainingUpdate", "TrainingResponse",
    "TrainingSessionCreate", "TrainingSessionResponse",
    "TrainingRecordCreate", "TrainingRecordResponse",

    # Environmental schemas
    "SensorCreate", "SensorUpdate", "SensorResponse",
    "MonitoringDataCreate", "MonitoringDataResponse",
    "AlertCreate", "AlertResponse",
]
