"""
Safedify - Configuration Management
Centralized configuration for the HSE & Safety Management Platform
"""

from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings and configuration"""

    # Application
    APP_NAME: str = "Safedify - HSE & Safety Management Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: str = "development"

    # API
    API_V1_PREFIX: str = "/api/v1"

    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://safedify_user:safedify_pass@localhost:5432/safedify_db"
    )
    DATABASE_ECHO: bool = False

    # CORS
    CORS_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
    ]

    # AI/ML Configuration
    AI_MODEL_PATH: str = "./models"
    AI_ENABLED: bool = True
    LLM_MODEL_NAME: str = "gpt-4.1-mini"
    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 2000

    # OpenAI/GitHub Models
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    GITHUB_TOKEN: Optional[str] = os.getenv("GITHUB_TOKEN")

    # File Upload
    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: set = {".pdf", ".jpg", ".jpeg", ".png", ".doc", ".docx", ".xls", ".xlsx"}
    UPLOAD_DIR: str = "./uploads"

    # Risk Assessment
    RISK_MATRIX_LEVELS: int = 5
    RISK_THRESHOLD_HIGH: int = 15
    RISK_THRESHOLD_MEDIUM: int = 8

    # Reporting
    REPORT_RETENTION_DAYS: int = 365
    EXPORT_FORMATS: list = ["pdf", "excel", "csv", "json"]

    # Environmental Monitoring
    SENSOR_DATA_INTERVAL_SECONDS: int = 300  # 5 minutes
    ALERT_THRESHOLD_TEMPERATURE: float = 35.0
    ALERT_THRESHOLD_NOISE: float = 85.0

    # Training & Compliance
    TRAINING_EXPIRY_WARNING_DAYS: int = 30
    COMPLIANCE_CHECK_FREQUENCY_DAYS: int = 7

    # Pagination
    DEFAULT_PAGE_SIZE: int = 20
    MAX_PAGE_SIZE: int = 100

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "safedify.log"

    class Config:
        env_file = ".env"
        case_sensitive = True


# Create global settings instance
settings = Settings()


def get_settings() -> Settings:
    """Dependency injection for settings"""
    return settings
