"""Keep unified gateway imports and their runtime settings local to each test module."""

import importlib
import os
import secrets
import sys
from unittest.mock import patch

import pytest


@pytest.fixture(scope="module")
def gateway(tmp_path_factory):
    import httpx
    from jwt import PyJWKClient

    import api

    with pytest.MonkeyPatch.context() as monkeypatch, patch.dict(os.environ):
        monkeypatch.setattr(sys, "path", sys.path.copy())
        monkeypatch.delitem(sys.modules, "api.index", raising=False)
        monkeypatch.delattr(api, "index", raising=False)
        for owner, attribute in (
            (httpx, "get"),
            (httpx.Client, "get"),
            (httpx.AsyncClient, "get"),
            (PyJWKClient, "fetch_data"),
        ):
            monkeypatch.setattr(owner, attribute, getattr(owner, attribute))
        for name in (
            "VERCEL", "VERCEL_ENV", "REDIS_URL", "REDIS_CACHE_URL", "AUTH_SECURITY_REDIS_URL",
            "JWT_PRIVATE_KEY_PEM", "JWT_PRIVATE_KEY_FILE", "INTERNAL_SERVICE_PRIVATE_KEY_PEM",
            "INTERNAL_SERVICE_PRIVATE_KEY_FILE",
        ):
            monkeypatch.delenv(name, raising=False)
        monkeypatch.setenv("ENVIRONMENT", "test")
        monkeypatch.setenv("JWT_KEY_ID", "identity-dev-1")
        monkeypatch.setenv("STORAGE_BACKEND", "local")
        monkeypatch.setenv("LOCAL_STORAGE_PATH", str(tmp_path_factory.mktemp("learning")))
        monkeypatch.setenv("DATABASE_URL", "sqlite://")
        module = importlib.import_module("api.index")
        try:
            from fastapi.testclient import TestClient
            from sqlalchemy import text
            from sqlalchemy.orm import Session

            personnel = {}
            for role in ("admin", "teacher"):
                personnel[role] = {
                    "email": f"test-{role}@example.edu",
                    "password": secrets.token_urlsafe(24) + "Aa!7",
                    "full_name": f"Test {role.title()}",
                    "campus": "Abbasia Campus",
                }
            student = {
                "email": "test-learner@example.edu",
                "password": secrets.token_urlsafe(24) + "Aa!7",
                "full_name": "Test Learner",
                "campus": "Abbasia Campus",
            }
            with TestClient(module.app) as client:
                with module._gateway_engine().connect() as connection:
                    assert connection.scalar(text("SELECT COUNT(*) FROM users")) == 0
                with module._service_app("identity-service"):
                    from app.scripts.seed_staff import StaffSeed, seed_staff

                    staff = [StaffSeed(role=role, **account) for role, account in personnel.items()]
                    with Session(module._gateway_engine()) as db, db.begin():
                        assert [result[2] for result in seed_staff(db, staff)] == ["created", "created"]
                    with Session(module._gateway_engine()) as db, db.begin():
                        assert [result[2] for result in seed_staff(db, staff)] == ["unchanged", "unchanged"]
                response = client.post("/api/v1/identity/auth/register", json=student)
                assert response.status_code == 201
            module.test_credentials = {
                role: (account["email"], account["password"])
                for role, account in {**personnel, "student": student}.items()
            }
            yield module
        finally:
            module._gateway_engine().dispose()
            sys.modules.pop("api.index", None)
            api.__dict__.pop("index", None)
