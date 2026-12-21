from __future__ import annotations

import secrets
from functools import lru_cache

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "Smart Education Finance Service"
    ENVIRONMENT: str = "development"
    API_V1_PREFIX: str = "/api/v1"

    DATABASE_URL: str = "postgresql+psycopg://finance_svc:finance_dev_secret@localhost:15432/finance_db"

    JWT_JWKS_URL: str = "http://localhost:8001/.well-known/jwks.json"
    JWT_ISSUER: str = "http://localhost:8001"
    JWT_AUDIENCE: str = "smart-education-api"
    JWT_ALGORITHMS: list[str] = ["RS256"]
    JWKS_CACHE_SECONDS: int = 300

    INTERNAL_EVENT_TOKEN: str = "change-me"
    ACADEMIC_SERVICE_BASE_URL: str = "http://localhost:8002"
    IDENTITY_SERVICE_BASE_URL: str = "http://localhost:8001"

    DEFAULT_CURRENCY: str = "PKR"
    DEFAULT_TIMEZONE: str = "Asia/Karachi"
    LATE_FEE_AMOUNT: float = 500.00
    LATE_FEE_GRACE_DAYS: int = 10
    PAYMENT_WEBHOOK_SECRET: str = ""

    @model_validator(mode="after")
    def configure_webhook_secret(self) -> Settings:
        if not self.PAYMENT_WEBHOOK_SECRET.strip():
            if self.ENVIRONMENT.lower() not in {"development", "local", "test"}:
                raise ValueError("Configure PAYMENT_WEBHOOK_SECRET for the finance service")
            self.PAYMENT_WEBHOOK_SECRET = secrets.token_urlsafe(32)
        return self

    @property
    def payment_simulation_enabled(self) -> bool:
        return self.ENVIRONMENT.lower() in {"development", "test", "local"}

    DEFAULT_PAGE_SIZE: int = 50
    MAX_PAGE_SIZE: int = 200

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
