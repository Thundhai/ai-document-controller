"""Tests for authentication endpoints."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_register(client: TestClient):
    resp = client.post(
        "/api/auth/register",
        json={
            "email": "newuser@safedify.com",
            "full_name": "New User",
            "password": "Secret123!",
            "role": "viewer",
        },
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["email"] == "newuser@safedify.com"
    assert "id" in data


def test_register_duplicate(client: TestClient):
    payload = {
        "email": "dup@safedify.com",
        "full_name": "Dup User",
        "password": "Secret123!",
    }
    client.post("/api/auth/register", json=payload)
    resp = client.post("/api/auth/register", json=payload)
    assert resp.status_code == 400


def test_login_success(client: TestClient):
    client.post(
        "/api/auth/register",
        json={
            "email": "login@safedify.com",
            "full_name": "Login User",
            "password": "Secret123!",
        },
    )
    resp = client.post(
        "/api/auth/login",
        json={"email": "login@safedify.com", "password": "Secret123!"},
    )
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_login_wrong_password(client: TestClient):
    resp = client.post(
        "/api/auth/login",
        json={"email": "login@safedify.com", "password": "wrong"},
    )
    assert resp.status_code == 401


def test_me(client: TestClient, auth_headers: dict):
    resp = client.get("/api/auth/me", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["email"] == "test@safedify.com"


def test_me_no_token(client: TestClient):
    resp = client.get("/api/auth/me")
    assert resp.status_code == 401
