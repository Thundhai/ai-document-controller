"""Shared pytest fixtures – in-memory SQLite database and test client."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.dependencies import get_db
from app.database import Base
from app.main import app

SQLALCHEMY_TEST_URL = "sqlite:///./test_safedify.db"

engine = create_engine(SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """Create all tables once for the test session."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture()
def client():
    return TestClient(app)


@pytest.fixture()
def auth_headers(client: TestClient) -> dict:
    """Register a test user and return Authorization headers."""
    # Register
    client.post(
        "/api/auth/register",
        json={
            "email": "test@safedify.com",
            "full_name": "Test User",
            "password": "Str0ngP@ss!",
            "role": "admin",
        },
    )
    # Login
    resp = client.post(
        "/api/auth/login",
        json={"email": "test@safedify.com", "password": "Str0ngP@ss!"},
    )
    token = resp.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
