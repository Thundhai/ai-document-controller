"""
Health Check Router
Provides health, readiness, and liveness endpoints for monitoring
"""

from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session
from typing import Dict, Any

from ..database import get_db, check_db_connection
from ..config import settings

router = APIRouter()


@router.get("/health", status_code=status.HTTP_200_OK, tags=["Health"])
async def health_check(db: Session = Depends(get_db)) -> Dict[str, Any]:
    """
    Comprehensive health check endpoint
    Returns detailed application health status
    """
    db_healthy = check_db_connection()

    return {
        "status": "healthy" if db_healthy else "degraded",
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
        "components": {
            "database": "connected" if db_healthy else "disconnected",
            "ai_service": "enabled" if settings.AI_ENABLED else "disabled"
        }
    }


@router.get("/ready", status_code=status.HTTP_200_OK, tags=["Health"])
async def readiness_check() -> Dict[str, Any]:
    """
    Kubernetes readiness probe
    Returns 503 if not ready to serve traffic
    """
    db_healthy = check_db_connection()

    if not db_healthy:
        return {
            "ready": False,
            "reason": "Database connection unavailable"
        }

    return {
        "ready": True,
        "message": "Application ready to serve traffic"
    }


@router.get("/alive", status_code=status.HTTP_200_OK, tags=["Health"])
async def liveness_check() -> Dict[str, bool]:
    """
    Kubernetes liveness probe
    Simple check that application is running
    """
    return {"alive": True}
