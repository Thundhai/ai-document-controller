"""Safedify – AI-Powered HSE & Safety Management Platform (FastAPI backend)."""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, engine
from app.routers import (
    auth,
    environmental,
    incident,
    inspection,
    reports,
    risk,
    training,
)

# Create all tables on startup (dev convenience; use Alembic in production).
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-Powered HSE & Safety Management Platform",
)

# CORS – allow all origins during development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(risk.router, prefix="/api/risks", tags=["Risk Assessment"])
app.include_router(incident.router, prefix="/api/incidents", tags=["Incident Management"])
app.include_router(inspection.router, prefix="/api/inspections", tags=["Inspection & Audit"])
app.include_router(training.router, prefix="/api/training", tags=["Training & Compliance"])
app.include_router(environmental.router, prefix="/api/environmental", tags=["Environmental Monitoring"])
app.include_router(reports.router, prefix="/api/reports", tags=["Reporting Engine"])


@app.get("/", tags=["Health"])
def root():
    return {
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running",
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}
