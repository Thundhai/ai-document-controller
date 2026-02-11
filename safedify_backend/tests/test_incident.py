"""Tests for Incident Management CRUD endpoints."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_create_incident(client: TestClient, auth_headers: dict):
    resp = client.post(
        "/api/incidents/",
        json={
            "title": "Slip and fall",
            "description": "Employee slipped on wet floor",
            "incident_type": "injury",
            "severity": "medium",
            "location": "Cafeteria",
        },
        headers=auth_headers,
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "Slip and fall"
    assert data["severity"] == "medium"


def test_list_incidents(client: TestClient, auth_headers: dict):
    resp = client.get("/api/incidents/", headers=auth_headers)
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)


def test_update_incident(client: TestClient, auth_headers: dict):
    create_resp = client.post(
        "/api/incidents/",
        json={"title": "Near miss", "severity": "low"},
        headers=auth_headers,
    )
    inc_id = create_resp.json()["id"]
    resp = client.put(
        f"/api/incidents/{inc_id}",
        json={"status": "resolved", "root_cause": "Wet floor without signage"},
        headers=auth_headers,
    )
    assert resp.status_code == 200
    assert resp.json()["status"] == "resolved"


def test_delete_incident(client: TestClient, auth_headers: dict):
    create_resp = client.post(
        "/api/incidents/",
        json={"title": "Delete me", "severity": "low"},
        headers=auth_headers,
    )
    inc_id = create_resp.json()["id"]
    resp = client.delete(f"/api/incidents/{inc_id}", headers=auth_headers)
    assert resp.status_code == 204
