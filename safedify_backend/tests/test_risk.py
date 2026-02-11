"""Tests for Risk Assessment CRUD endpoints."""

from __future__ import annotations

from fastapi.testclient import TestClient


def test_create_risk(client: TestClient, auth_headers: dict):
    resp = client.post(
        "/api/risks/",
        json={
            "title": "Chemical spill risk",
            "description": "Potential chemical spill in warehouse B",
            "location": "Warehouse B",
            "category": "chemical",
            "likelihood": 3,
            "severity": 4,
        },
        headers=auth_headers,
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "Chemical spill risk"
    assert data["risk_score"] == 12.0


def test_list_risks(client: TestClient, auth_headers: dict):
    resp = client.get("/api/risks/", headers=auth_headers)
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)


def test_get_risk(client: TestClient, auth_headers: dict):
    # Create first
    create_resp = client.post(
        "/api/risks/",
        json={"title": "Noise risk", "likelihood": 2, "severity": 3},
        headers=auth_headers,
    )
    risk_id = create_resp.json()["id"]
    resp = client.get(f"/api/risks/{risk_id}", headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["id"] == risk_id


def test_update_risk(client: TestClient, auth_headers: dict):
    create_resp = client.post(
        "/api/risks/",
        json={"title": "Update me", "likelihood": 1, "severity": 1},
        headers=auth_headers,
    )
    risk_id = create_resp.json()["id"]
    resp = client.put(
        f"/api/risks/{risk_id}",
        json={"status": "mitigated", "likelihood": 2, "severity": 2},
        headers=auth_headers,
    )
    assert resp.status_code == 200
    assert resp.json()["status"] == "mitigated"
    assert resp.json()["risk_score"] == 4.0


def test_delete_risk(client: TestClient, auth_headers: dict):
    create_resp = client.post(
        "/api/risks/",
        json={"title": "Delete me", "likelihood": 1, "severity": 1},
        headers=auth_headers,
    )
    risk_id = create_resp.json()["id"]
    resp = client.delete(f"/api/risks/{risk_id}", headers=auth_headers)
    assert resp.status_code == 204


def test_get_risk_not_found(client: TestClient, auth_headers: dict):
    resp = client.get("/api/risks/99999", headers=auth_headers)
    assert resp.status_code == 404


def test_create_risk_no_auth(client: TestClient):
    resp = client.post(
        "/api/risks/",
        json={"title": "No auth", "likelihood": 1, "severity": 1},
    )
    assert resp.status_code == 401
