"""Readiness and role workflows against the unified gateway's local SQLite database."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import text
from sqlalchemy.exc import OperationalError


def test_ready_gateway_serves_all_three_workspaces(gateway):
    with TestClient(gateway.app) as client:
        for path in ("/api/health", "/api/v1/health"):
            response = client.get(path)
            assert response.status_code == 200, response.json()
            assert "no-store" in response.headers["cache-control"]
            health = response.json()
            assert health["status"] == "healthy"
            assert health["database_reachable"] is True
            assert set(health["mounted_services"]) == {slug for slug, _ in gateway.SERVICES_MAP}

        for identifier, password, paths in (
            (*gateway.test_credentials["student"], ("/api/v1/attendance/students/me/attendance/summary",)),
            (*gateway.test_credentials["teacher"], (
                "/api/v1/academic/sections",
                "/api/v1/assessments/teachers/me/assignments",
                "/api/v1/assessments/teachers/me/questions",
                "/api/v1/assessments/teachers/me/banks",
                "/api/v1/assessments/teachers/me/quizzes",
            )),
            (*gateway.test_credentials["admin"], (
                "/api/v1/finance/reports/summary",
                "/api/v1/finance/fee-structures",
                "/api/v1/finance/scholarships",
                "/api/v1/finance/accounting/trial-balance",
                "/api/v1/finance/reconciliation/batches",
                "/api/v1/finance/refunds",
            )),
        ):
            login = client.post(
                "/api/v1/identity/auth/login",
                headers={"Origin": "http://localhost:5173"},
                json={"identifier": identifier, "password": password},
            )
            assert login.status_code == 200
            headers = {"Authorization": f"Bearer {login.json()['access_token']}"}
            for path in paths:
                assert client.get(path, headers=headers).status_code == 200, path
            response = client.get("/api/v1/notifications/notifications/unread-count", headers=headers)
            assert response.status_code == 200
            assert response.json() == {"unread_count": 0}


def test_health_reports_router_and_database_failures(gateway, monkeypatch):
    with TestClient(gateway.app) as client, monkeypatch.context() as overrides:
        overrides.setitem(gateway.mount_errors, "academic-service", "router or model initialization failed")
        response = client.get("/api/health")
        assert response.status_code == 503
        assert response.json()["mount_errors"] == {"academic-service": "router or model initialization failed"}

        def unavailable():
            raise OperationalError("SELECT 1", {}, ConnectionError("database unavailable"))

        overrides.setattr(gateway, "_gateway_engine", unavailable)
        response = client.get("/api/v1/health")
        assert response.status_code == 503
        assert response.json()["status"] == "unhealthy"
        assert response.json()["database_reachable"] is False


def test_health_checks_schema_and_recreates_missing_tables_on_restart(gateway):
    with TestClient(gateway.app) as client:
        with gateway._gateway_engine().begin() as connection:
            connection.execute(text("DROP TABLE notifications"))
        response = client.get("/api/health")
        assert response.status_code == 503
        assert "notification-service" in response.json()["schema_errors"]

    with TestClient(gateway.app) as client:
        assert client.get("/api/health").status_code == 200
        with gateway._gateway_engine().connect() as connection:
            assert connection.scalar(text("SELECT COUNT(*) FROM users")) == 3


def test_deployed_gateway_rejects_sqlite(gateway, monkeypatch):
    monkeypatch.setattr(gateway, "DEPLOYED", True)
    monkeypatch.setenv("DATABASE_URL", "sqlite://")
    with pytest.raises(RuntimeError, match="requires PostgreSQL"):
        gateway.resolve_database_url()
