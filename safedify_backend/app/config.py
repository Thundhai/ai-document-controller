"""Application configuration loaded from environment variables."""

from __future__ import annotations

import os
from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Central configuration for the Safedify backend."""

    # Application
    APP_NAME: str = "Safedify"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = False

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

    class Config:
        env_file = os.path.join(Path(__file__).resolve().parent.parent, ".env")
        env_file_encoding = "utf-8"


settings = Settings()
