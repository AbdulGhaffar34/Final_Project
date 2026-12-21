"""Keep unified gateway imports and their runtime settings local to each test module."""

import importlib
import os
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
            yield module
        finally:
            module._gateway_engine().dispose()
            sys.modules.pop("api.index", None)
            api.__dict__.pop("index", None)
