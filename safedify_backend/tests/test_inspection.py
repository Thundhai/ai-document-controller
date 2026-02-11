"""Tests for Inspection & Audit CRUD endpoints."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_create_inspection(client: TestClient, auth_headers: dict):
    resp = client.post(
        "/api/inspections/",
        json={
            "title": "Fire safety audit",
            "inspection_type": "fire",
            "location": "Building A",
            "compliance_score": 85.5,
        },
        headers=auth_headers,
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "Fire safety audit"
    assert data["compliance_score"] == 85.5


def test_list_inspections(client: TestClient, auth_headers: dict):
    resp = client.get("/api/inspections/", headers=auth_headers)
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)


def test_update_inspection(client: TestClient, auth_headers: dict):
    create_resp = client.post(
        "/api/inspections/",
        json={"title": "Equipment check", "inspection_type": "equipment"},
        headers=auth_headers,
    )
    insp_id = create_resp.json()["id"]
    resp = client.put(
        f"/api/inspections/{insp_id}",
        json={"status": "completed", "findings": "All equipment in good condition"},
        headers=auth_headers,
    )
    assert resp.status_code == 200
    assert resp.json()["status"] == "completed"


def test_delete_inspection(client: TestClient, auth_headers: dict):
    create_resp = client.post(
        "/api/inspections/",
        json={"title": "Delete me"},
        headers=auth_headers,
    )
    insp_id = create_resp.json()["id"]
    resp = client.delete(f"/api/inspections/{insp_id}", headers=auth_headers)
    assert resp.status_code == 204
