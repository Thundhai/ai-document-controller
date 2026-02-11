"""Application configuration loaded from environment variables."""

from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import List

from pydantic_settings import BaseSettings

logger = logging.getLogger(__name__)

_PLACEHOLDER_SECRETS = {"change-me-in-production", "changeme", ""}


class Settings(BaseSettings):
    """Central configuration for the Safedify backend."""

    # Application
    APP_NAME: str = "Safedify"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False

    # Environment: development | staging | production
    ENVIRONMENT: str = "development"

    # Database – defaults to a local SQLite file for development.
    # For production, set DATABASE_URL to a PostgreSQL connection string.
    DATABASE_URL: str = "sqlite:///./safedify.db"

    # JWT / Auth
    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # AI / LLM (optional – used by the reflective agent)
    OPENAI_API_KEY: str = ""
    LLM_MODEL: str = "gpt-4"

    # CORS – comma-separated origins; "*" only allowed in development.
    ALLOWED_ORIGINS: str = "*"

    # Logging
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = os.path.join(Path(__file__).resolve().parent.parent, ".env")
        env_file_encoding = "utf-8"

    # -- Helpers ---------------------------------------------------------------

    @property
    def is_production(self) -> bool:
        return self.ENVIRONMENT.lower() == "production"

    @property
    def is_development(self) -> bool:
        return self.ENVIRONMENT.lower() == "development"

    @property
    def cors_origins(self) -> List[str]:
        """Return a list of allowed CORS origins."""
        raw = self.ALLOWED_ORIGINS.strip()
        if raw == "*":
            return ["*"]
        return [o.strip() for o in raw.split(",") if o.strip()]

    def validate_for_production(self) -> None:
        """Raise ``RuntimeError`` if critical settings are unsafe for production."""
        issues: list[str] = []

        if self.SECRET_KEY in _PLACEHOLDER_SECRETS:
            issues.append("SECRET_KEY is still set to a placeholder value.")

        if self.DATABASE_URL.startswith("sqlite"):
            issues.append("DATABASE_URL is using SQLite; use PostgreSQL in production.")

        if self.ALLOWED_ORIGINS.strip() == "*":
            issues.append("ALLOWED_ORIGINS is '*'; restrict to specific origins.")

        if issues:
            msg = "Production configuration errors:\n" + "\n".join(f"  • {i}" for i in issues)
            raise RuntimeError(msg)


settings = Settings()

# Warn early if running in production with unsafe defaults.
if settings.is_production:
    try:
        settings.validate_for_production()
    except RuntimeError as exc:
        logger.critical(str(exc))
        raise
