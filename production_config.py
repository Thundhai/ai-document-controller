#!/usr/bin/env python3
"""
Production Configuration Module for AI Document Controller

Provides centralized, environment-aware configuration with validation
to ensure the application is safe to run in production.

Usage:
    from production_config import get_config, validate_production_readiness

    config = get_config()
    issues = validate_production_readiness(config)
    if issues:
        for issue in issues:
            print(f"  ✗ {issue}")
        sys.exit(1)
"""

from __future__ import annotations

import logging
import os
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional

from dotenv import load_dotenv

# Load .env from project root
load_dotenv(dotenv_path=Path(__file__).resolve().parent / ".env")


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

ENVIRONMENTS = ("development", "staging", "production")
LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
_PLACEHOLDER_TOKENS = {"your_github_token_here", "", "changeme", "change-me"}


# ---------------------------------------------------------------------------
# Configuration dataclass
# ---------------------------------------------------------------------------

@dataclass
class ProductionConfig:
    """Centralised configuration loaded from environment variables."""

    # ── General ──────────────────────────────────────────────────────────
    environment: str = "development"
    log_level: str = "INFO"
    debug: bool = False

    # ── AI / GitHub Models ───────────────────────────────────────────────
    github_token: Optional[str] = None
    model_id: str = "openai/gpt-4.1-mini"
    force_offline: bool = False

    # ── Automation schedule ──────────────────────────────────────────────
    daily_automation: bool = True
    weekly_automation: bool = True
    monthly_automation: bool = True

    # ── Automation behaviour ─────────────────────────────────────────────
    auto_delete_duplicates: bool = False
    auto_organize_files: bool = True
    auto_archive_old_files: bool = False

    # ── Thresholds ───────────────────────────────────────────────────────
    old_file_threshold_days: int = 365
    duplicate_size_threshold_mb: int = 1
    max_files_per_run: int = 10000

    # ── Directories ──────────────────────────────────────────────────────
    monitor_directories: List[str] = field(default_factory=list)

    # ── Schedule times ───────────────────────────────────────────────────
    daily_time: str = "02:00"
    weekly_time: str = "03:00"
    monthly_day: int = 1

    # ── Safety ───────────────────────────────────────────────────────────
    dry_run_mode: bool = False
    backup_before_delete: bool = True

    # ── Notifications ────────────────────────────────────────────────────
    send_reports: bool = True
    report_email: Optional[str] = None

    # ── Safedify backend (convenience pass-through) ──────────────────────
    safedify_database_url: str = "sqlite:///./safedify.db"
    safedify_secret_key: str = "change-me-in-production"
    safedify_allowed_origins: str = "*"

    # ── Derived ──────────────────────────────────────────────────────────
    @property
    def is_production(self) -> bool:
        return self.environment == "production"

    @property
    def is_development(self) -> bool:
        return self.environment == "development"


# ---------------------------------------------------------------------------
# Loader
# ---------------------------------------------------------------------------

def _bool_env(key: str, default: bool = False) -> bool:
    return os.getenv(key, str(default)).lower() in ("true", "1", "yes")


def _int_env(key: str, default: int) -> int:
    try:
        return int(os.getenv(key, str(default)))
    except (ValueError, TypeError):
        return default


def get_config() -> ProductionConfig:
    """Build a ``ProductionConfig`` from the current environment."""

    environment = os.getenv("ENVIRONMENT", "development").lower()
    if environment not in ENVIRONMENTS:
        environment = "development"

    log_level = os.getenv("LOG_LEVEL", "INFO").upper()
    if log_level not in LOG_LEVELS:
        log_level = "INFO"

    github_token = os.getenv("GITHUB_TOKEN") or None
    if github_token and github_token.lower() in _PLACEHOLDER_TOKENS:
        github_token = None

    monitor_dirs_raw = os.getenv("MONITOR_DIRECTORIES", "")
    if monitor_dirs_raw.strip():
        monitor_directories = [d.strip() for d in monitor_dirs_raw.split(",") if d.strip()]
    else:
        home = Path.home()
        monitor_directories = [
            str(home / "Downloads"),
            str(home / "Documents"),
            str(home / "Desktop"),
        ]

    return ProductionConfig(
        environment=environment,
        log_level=log_level,
        debug=_bool_env("DEBUG", environment == "development"),
        github_token=github_token,
        model_id=os.getenv("MODEL_ID", "openai/gpt-4.1-mini"),
        force_offline=_bool_env("FORCE_OFFLINE"),
        daily_automation=_bool_env("DAILY_AUTOMATION", True),
        weekly_automation=_bool_env("WEEKLY_AUTOMATION", True),
        monthly_automation=_bool_env("MONTHLY_AUTOMATION", True),
        auto_delete_duplicates=_bool_env("AUTO_DELETE_DUPLICATES"),
        auto_organize_files=_bool_env("AUTO_ORGANIZE_FILES", True),
        auto_archive_old_files=_bool_env("AUTO_ARCHIVE_OLD_FILES"),
        old_file_threshold_days=_int_env("OLD_FILE_THRESHOLD_DAYS", 365),
        duplicate_size_threshold_mb=_int_env("DUPLICATE_SIZE_THRESHOLD_MB", 1),
        max_files_per_run=_int_env("MAX_FILES_PER_RUN", 10000),
        monitor_directories=monitor_directories,
        daily_time=os.getenv("DAILY_TIME", "02:00"),
        weekly_time=os.getenv("WEEKLY_TIME", "03:00"),
        monthly_day=_int_env("MONTHLY_DAY", 1),
        dry_run_mode=_bool_env("DRY_RUN_MODE"),
        backup_before_delete=_bool_env("BACKUP_BEFORE_DELETE", True),
        send_reports=_bool_env("SEND_REPORTS", True),
        report_email=os.getenv("REPORT_EMAIL") or None,
        safedify_database_url=os.getenv("DATABASE_URL", "sqlite:///./safedify.db"),
        safedify_secret_key=os.getenv("SECRET_KEY", "change-me-in-production"),
        safedify_allowed_origins=os.getenv("ALLOWED_ORIGINS", "*"),
    )


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

def validate_production_readiness(config: ProductionConfig) -> List[str]:
    """Return a list of issues that must be resolved before running in production.

    An empty list means the configuration is production-ready.
    """
    issues: List[str] = []

    if not config.is_production:
        return issues  # validation only enforced in production

    # -- Secrets --
    if config.safedify_secret_key in _PLACEHOLDER_TOKENS | {"change-me-in-production"}:
        issues.append("SECRET_KEY is still set to the default placeholder. Set a strong random value.")

    if not config.github_token and not config.force_offline:
        issues.append(
            "GITHUB_TOKEN is not set and FORCE_OFFLINE is false. "
            "Set a valid token or enable FORCE_OFFLINE=true."
        )

    # -- Database --
    if config.safedify_database_url.startswith("sqlite"):
        issues.append(
            "DATABASE_URL is using SQLite which is not recommended for production. "
            "Use PostgreSQL (e.g. postgresql://user:pass@host:5432/safedify)."
        )

    # -- CORS --
    if config.safedify_allowed_origins.strip() == "*":
        issues.append(
            "ALLOWED_ORIGINS is set to '*' (wildcard). "
            "Restrict to specific origins in production."
        )

    # -- Safety --
    if config.auto_delete_duplicates and not config.backup_before_delete:
        issues.append(
            "AUTO_DELETE_DUPLICATES is enabled without BACKUP_BEFORE_DELETE. "
            "Enable backups to prevent data loss."
        )

    # -- Logging --
    if config.log_level == "DEBUG":
        issues.append("LOG_LEVEL is DEBUG which may leak sensitive data in production. Use INFO or higher.")

    return issues


# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------

def configure_logging(config: ProductionConfig) -> None:
    """Configure the root logger based on the current environment."""

    log_format = (
        "%(asctime)s %(levelname)-8s [%(name)s] %(message)s"
        if config.is_production
        else "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    handlers: list[logging.Handler] = [logging.StreamHandler(sys.stdout)]

    if not config.is_production:
        # In development, also write to a local file
        handlers.append(logging.FileHandler("automation_agent.log"))

    logging.basicConfig(
        level=getattr(logging, config.log_level, logging.INFO),
        format=log_format,
        handlers=handlers,
        force=True,
    )

    # Quieten noisy third-party loggers in production
    if config.is_production:
        for noisy in ("urllib3", "httpx", "openai", "httpcore"):
            logging.getLogger(noisy).setLevel(logging.WARNING)


# ---------------------------------------------------------------------------
# CLI helper
# ---------------------------------------------------------------------------

def print_config_summary(config: ProductionConfig) -> None:
    """Print a human-readable summary of the active configuration."""

    mode = "ONLINE (AI)" if config.github_token and not config.force_offline else "OFFLINE (rule-based)"
    print(f"  Environment : {config.environment}")
    print(f"  Mode        : {mode}")
    print(f"  Log level   : {config.log_level}")
    print(f"  Dry-run     : {'yes' if config.dry_run_mode else 'no'}")
    print(f"  Daily auto  : {'on' if config.daily_automation else 'off'}")
    print(f"  Weekly auto : {'on' if config.weekly_automation else 'off'}")
    print(f"  Monthly auto: {'on' if config.monthly_automation else 'off'}")
    print(f"  Directories : {', '.join(config.monitor_directories) or '(defaults)'}")
    if config.is_production:
        db_display = config.safedify_database_url.split("@")[-1] if "@" in config.safedify_database_url else config.safedify_database_url
        print(f"  Database    : {db_display}")
        print(f"  CORS origins: {config.safedify_allowed_origins}")
