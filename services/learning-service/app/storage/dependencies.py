from __future__ import annotations

import os
from functools import lru_cache

from fastapi import HTTPException

from app.core.config import settings
from app.storage.base import StorageBackend, StoredObject
from app.storage.local import LocalStorageBackend
from app.storage.s3 import S3StorageBackend


class UnavailableCloudStorage:
    """Keep metadata endpoints available when durable file storage is unconfigured."""

    @staticmethod
    def _unavailable() -> HTTPException:
        return HTTPException(503, detail="Learning file storage is unavailable.")

    def put_bytes(self, key: str, data: bytes, mime_type: str) -> StoredObject:
        raise self._unavailable()

    def get_bytes(self, key: str) -> bytes:
        raise self._unavailable()

    def delete(self, key: str) -> None:
        raise self._unavailable()


@lru_cache
def get_storage_backend() -> StorageBackend:
    backend = settings.STORAGE_BACKEND.lower()
    hosted_on_vercel = os.environ.get("VERCEL_ENV") in {"preview", "production"}
    if hosted_on_vercel and not (
        backend == "s3" and settings.S3_ACCESS_KEY and settings.S3_SECRET_KEY
    ):
        return UnavailableCloudStorage()
    if backend == "s3":
        return S3StorageBackend()
    if settings.ENVIRONMENT.lower() in {"production", "prod", "staging"}:
        raise RuntimeError("Hosted Learning storage must use a durable S3-compatible backend")
    if backend != "local":
        raise RuntimeError("Unsupported learning storage backend")
    return LocalStorageBackend(settings.LOCAL_STORAGE_PATH)
