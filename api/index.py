"""IUB Academic Portal — Unified Vercel Serverless API Gateway.

Dispatches all /api/v1/{service}/... endpoints to microservice routers
and connects directly to Neon PostgreSQL via DATABASE_URL or POSTGRES_URL.
"""

from __future__ import annotations

import base64
import importlib
import json as _json
import logging
import os
import secrets
import sys
import tempfile
from contextlib import asynccontextmanager, contextmanager
from dataclasses import dataclass
from functools import lru_cache
from importlib.machinery import PathFinder
from importlib.util import module_from_spec
from pathlib import Path
from typing import Any

from fastapi import APIRouter, FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import ValidationError
from sqlalchemy import CheckConstraint, MetaData, inspect, text
from sqlalchemy.engine import Connection, Engine, make_url
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from sqlalchemy.schema import AddConstraint, CreateColumn

logger = logging.getLogger("smartedu.vercel_gateway")
logging.basicConfig(level=logging.INFO)

# ==============================================================================
# 1. Environment & Path Resolution
# ==============================================================================
ROOT = Path(__file__).resolve().parent.parent
DEPLOYED = (
    os.environ.get("VERCEL_ENV") in {"preview", "production"}
    or os.environ.get("ENVIRONMENT") in {"staging", "production"}
)

# Add local libs/python packages to sys.path
libs_dir = ROOT / "libs" / "python"
if libs_dir.exists():
    for lib in sorted(libs_dir.iterdir()):
        if lib.is_dir() and str(lib) not in sys.path:
            sys.path.insert(0, str(lib))

# ==============================================================================
# 2. Database Connection Normalization (Neon PostgreSQL Support)
# ==============================================================================
def resolve_database_url() -> str:
    """Normalize the configured database URL or use SQLite for local development."""
    raw_url = (
        os.environ.get("DATABASE_URL")
        or os.environ.get("POSTGRES_URL")
        or os.environ.get("POSTGRES_PRISMA_URL")
        or os.environ.get("POSTGRES_URL_NON_POOLING")
        or ""
    ).strip()

    if raw_url:
        if raw_url.startswith("sqlite"):
            if DEPLOYED:
                raise RuntimeError("The deployed gateway requires PostgreSQL.")
            url = make_url(raw_url)
            if url.database in {None, "", ":memory:"}:
                url = url.set(database=f"file:smartedu-{secrets.token_hex(8)}")
                url = url.update_query_dict({"mode": "memory"})
            if url.query.get("mode") == "memory":
                url = url.update_query_dict({"cache": "shared", "uri": "true", "check_same_thread": "false"})
            return url.render_as_string(hide_password=False)

        # Normalize postgres:// to postgresql+psycopg:// for SQLAlchemy + psycopg 3
        if raw_url.startswith("postgres://"):
            raw_url = "postgresql+psycopg://" + raw_url[len("postgres://"):]
        elif raw_url.startswith("postgresql://") and "+psycopg" not in raw_url:
            raw_url = "postgresql+psycopg://" + raw_url[len("postgresql://"):]
        return raw_url

    if DEPLOYED:
        raise RuntimeError("Configure DATABASE_URL for the deployed gateway.")
    tmp_db = (Path(tempfile.gettempdir()) / "iub_portal.db").as_posix()
    return f"sqlite+pysqlite:///{tmp_db}"


def _default_allowed_origins() -> list[str]:
    candidates = [] if DEPLOYED else [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
    ]
    for env_key in ("VERCEL_URL", "VERCEL_BRANCH_URL", "VERCEL_PROJECT_PRODUCTION_URL"):
        val = (os.environ.get(env_key) or "").strip()
        if val:
            origin = val if val.startswith(("http://", "https://")) else f"https://{val}"
            candidates.append(origin)
    for raw in (os.environ.get("TRUSTED_FRONTEND_ORIGINS") or "").split(","):
        item = raw.strip().rstrip("/")
        if item and item != "*" and item.startswith(("http://", "https://")):
            candidates.append(item)
    return list(dict.fromkeys(o.rstrip("/") for o in candidates))


ALLOWED_ORIGINS = _default_allowed_origins()

DB_URL = resolve_database_url()
LOCAL_SQLITE = not DEPLOYED and DB_URL.startswith("sqlite")
os.environ["DATABASE_URL"] = DB_URL
os.environ.setdefault("ENVIRONMENT", "production" if DEPLOYED else "development")
os.environ["JWT_ISSUER"] = os.environ.get("JWT_ISSUER", "http://localhost:8001")
os.environ["JWT_KEY_ID"] = os.environ.get("JWT_KEY_ID", "identity-dev-1")
os.environ["TRUSTED_FRONTEND_ORIGINS"] = ",".join(ALLOWED_ORIGINS)
os.environ["CORS_ORIGINS"] = _json.dumps(ALLOWED_ORIGINS)
if DEPLOYED:
    os.environ.setdefault("REFRESH_COOKIE_SECURE", "true")
    if os.environ["REFRESH_COOKIE_SECURE"].lower() not in {"true", "1", "yes", "on"}:
        raise RuntimeError("Hosted environments require REFRESH_COOKIE_SECURE=true.")
if os.environ.get("VERCEL_ENV") in {"preview", "production"}:
    os.environ.setdefault("DB_POOL_SIZE", "1")
    os.environ.setdefault("DB_MAX_OVERFLOW", "1")
    os.environ.setdefault("MAX_UPLOAD_BYTES", str(4 * 1024 * 1024))
    os.environ.setdefault("S3_USE_SSL", "true")
os.environ["IDENTITY_SERVICE_BASE_URL"] = "http://localhost:8001"
os.environ["JWT_JWKS_URL"] = "http://localhost:8001/.well-known/jwks.json"
for name in ("SECURITY_TOKEN_PEPPER", "SECURITY_NOTIFICATION_ENCRYPTION_KEY"):
    if not os.environ.get(name):
        if DEPLOYED:
            raise RuntimeError(f"Configure {name} for the deployed gateway.")
        os.environ[name] = (
            secrets.token_urlsafe(32) if name == "SECURITY_TOKEN_PEPPER"
            else base64.urlsafe_b64encode(secrets.token_bytes(32)).decode("ascii")
        )

# ==============================================================================
# 3. Signing Keys and In-Memory JWKS
# ==============================================================================
def setup_jwt_keys() -> None:
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import ed25519, rsa

    local_key = ROOT / "services" / "identity-service" / ".secrets" / "identity-private.pem"
    for pem_name, file_name, filename, generate in (
        ("JWT_PRIVATE_KEY_PEM", "JWT_PRIVATE_KEY_FILE", "identity.pem",
         lambda: rsa.generate_private_key(public_exponent=65537, key_size=2048)),
        ("INTERNAL_SERVICE_PRIVATE_KEY_PEM", "INTERNAL_SERVICE_PRIVATE_KEY_FILE", "internal.pem",
         ed25519.Ed25519PrivateKey.generate),
    ):
        pem = (os.environ.get(pem_name) or "").strip()
        configured_file = os.environ.get(file_name)
        if not pem:
            if configured_file:
                continue
            if DEPLOYED:
                raise RuntimeError(f"Configure {pem_name} or {file_name} for the deployed gateway.")
            if pem_name == "JWT_PRIVATE_KEY_PEM" and local_key.is_file():
                os.environ[file_name] = str(local_key)
                continue
            pem = generate().private_bytes(
                serialization.Encoding.PEM,
                serialization.PrivateFormat.PKCS8,
                serialization.NoEncryption(),
            ).decode("ascii")
        key_file = Path(_SIGNING_KEYS_DIR.name) / filename
        key_file.write_text(pem + "\n", encoding="utf-8")
        os.environ[file_name] = str(key_file)
    os.environ.setdefault("INTERNAL_SERVICE_KEY_ID", "internal-service-key-1")


_SIGNING_KEYS_DIR = tempfile.TemporaryDirectory(prefix="smartedu-keys-")
setup_jwt_keys()


def get_in_memory_jwks() -> dict:
    try:
        import jwt as _jwt
        from cryptography.hazmat.primitives import serialization as _ser

        key_path = Path(os.environ["JWT_PRIVATE_KEY_FILE"])
        priv = _ser.load_pem_private_key(key_path.read_bytes(), password=None)
        jwk = _jwt.algorithms.RSAAlgorithm.to_jwk(priv.public_key(), as_dict=True)
        jwk.update(kid=os.environ.get("JWT_KEY_ID", "identity-dev-1"), use="sig", alg="RS256")
        return {"keys": [jwk]}
    except Exception as exc:
        logger.warning("Could not generate in-memory JWKS: %s", exc)
        return {"keys": []}


@lru_cache(maxsize=1)
def _gateway_engine() -> Engine:
    from smartedu_infra import DatabaseSettings, build_engine

    return build_engine(DatabaseSettings(DATABASE_URL=DB_URL, DB_APPLICATION_NAME="smartedu-gateway"))


def _gateway_tables():
    from sqlalchemy import Boolean, Column, Integer, MetaData, String, Table, Uuid

    md = MetaData()
    return {
        "users": Table("users", md, Column("id", Uuid(as_uuid=True), primary_key=True), Column("is_active", Boolean), Column("auth_version", Integer)),
        "roles": Table("roles", md, Column("id", Uuid(as_uuid=True), primary_key=True), Column("name", String)),
        "user_roles": Table("user_roles", md, Column("user_id", Uuid(as_uuid=True)), Column("role_id", Uuid(as_uuid=True))),
        "permissions": Table("permissions", md, Column("id", Uuid(as_uuid=True), primary_key=True), Column("code", String)),
        "role_permissions": Table("role_permissions", md, Column("role_id", Uuid(as_uuid=True)), Column("permission_id", Uuid(as_uuid=True))),
        "sections": Table("sections", md, Column("id", Uuid(as_uuid=True), primary_key=True), Column("course_id", Uuid(as_uuid=True)), Column("semester_id", Uuid(as_uuid=True)), Column("is_active", Boolean)),
        "enrollments": Table("enrollments", md, Column("id", Uuid(as_uuid=True), primary_key=True), Column("student_profile_id", Uuid(as_uuid=True)), Column("section_id", Uuid(as_uuid=True)), Column("status", String)),
        "student_profiles": Table("student_academic_profiles", md, Column("id", Uuid(as_uuid=True), primary_key=True), Column("external_user_id", Uuid(as_uuid=True)), Column("student_number", String), Column("is_active", Boolean)),
        "teacher_profiles": Table("teacher_academic_profiles", md, Column("id", Uuid(as_uuid=True), primary_key=True), Column("external_user_id", Uuid(as_uuid=True)), Column("is_active", Boolean)),
        "teacher_assignments": Table("teacher_assignments", md, Column("id", Uuid(as_uuid=True), primary_key=True), Column("teacher_profile_id", Uuid(as_uuid=True)), Column("section_id", Uuid(as_uuid=True)), Column("is_active", Boolean)),
    }


_GATEWAY_TABLES = None


def _tables():
    global _GATEWAY_TABLES
    if _GATEWAY_TABLES is None:
        _GATEWAY_TABLES = _gateway_tables()
    return _GATEWAY_TABLES


def _verify_access_status_in_process(headers: dict[str, str] | None) -> tuple[int, dict[str, Any]]:
    """Verify bearer JWT signature, active state, auth_version, roles, and permissions via DB without mutating sys.modules."""
    auth_header = ""
    if headers:
        for k, v in headers.items():
            if k.lower() == "authorization":
                auth_header = v
                break
    scheme, _, token = auth_header.partition(" ")
    if scheme.lower() != "bearer" or not token.strip():
        return 401, {"detail": "Missing or invalid access token."}

    token = token.strip()
    try:
        import uuid as _uuid

        import jwt
        from smartedu_security import decode_service_access_jwt
        from sqlalchemy import select

        header = jwt.get_unverified_header(token)
        kid = header.get("kid")
        jwks = get_in_memory_jwks()
        key_data = next(k for k in jwks.get("keys", []) if k.get("kid") == kid)
        public_key = jwt.algorithms.RSAAlgorithm.from_jwk(key_data)
        payload = decode_service_access_jwt(
            token,
            public_key,
            issuer=os.environ.get("JWT_ISSUER", "http://localhost:8001"),
            audience=os.environ.get("JWT_ACCESS_AUDIENCE", "smart-education-api"),
            algorithms=("RS256",),
            leeway=int(os.environ.get("JWT_LEEWAY_SECONDS", "5")),
        )
        user_id = _uuid.UUID(payload["sub"])
        t = _tables()

        with _gateway_engine().connect() as conn:
            row = conn.execute(
                select(t["users"].c.is_active, t["users"].c.auth_version).where(t["users"].c.id == user_id)
            ).first()
            if row is None or not bool(row.is_active):
                return 401, {"detail": "User account is unavailable."}
            if int(payload.get("auth_version", 0)) != int(row.auth_version):
                return 401, {"detail": "Access token has been invalidated."}

            role_rows = conn.execute(
                select(t["roles"].c.name)
                .select_from(t["roles"].join(t["user_roles"], t["user_roles"].c.role_id == t["roles"].c.id))
                .where(t["user_roles"].c.user_id == user_id)
            ).all()
            live_roles = {str(r.name).lower() for r in role_rows}
            perm_rows = conn.execute(
                select(t["permissions"].c.code)
                .select_from(
                    t["permissions"]
                    .join(t["role_permissions"], t["role_permissions"].c.permission_id == t["permissions"].c.id)
                    .join(t["user_roles"], t["user_roles"].c.role_id == t["role_permissions"].c.role_id)
                )
                .where(t["user_roles"].c.user_id == user_id)
            ).all()
            live_perms = {str(p.code) for p in perm_rows}

            token_roles = {str(r).lower() for r in payload.get("roles", [])}
            token_perms = set(payload.get("permissions", []))
            if token_roles != live_roles or token_perms != live_perms:
                return 401, {"detail": "Access token claims are stale."}

            return 200, {
                "active": True,
                "user_id": str(user_id),
                "roles": sorted(live_roles),
            }
    except Exception:
        return 401, {"detail": "Invalid or expired access token."}


def _resolve_academic_in_process(url: str, headers: dict[str, str] | None, params: dict[str, Any] | None = None) -> tuple[int, Any]:
    """Resolve internal Academic checks directly against PostgreSQL/SQLite without mutating sys.modules."""
    import re as _re
    import uuid as _uuid
    from urllib.parse import parse_qs, urlparse

    from sqlalchemy import func, select

    status_code, actor_info = _verify_access_status_in_process(headers)
    is_internal = "/internal/" in url
    if not is_internal and status_code != 200:
        return 401, {"detail": "Authentication required."}

    parsed = urlparse(url)
    query = parse_qs(parsed.query)
    if params:
        for k, v in params.items():
            query[str(k)] = [str(v)]
    path = parsed.path
    t = _tables()
    sec, enr, sp, tp, ta = t["sections"], t["enrollments"], t["student_profiles"], t["teacher_profiles"], t["teacher_assignments"]

    with _gateway_engine().connect() as conn:
        def _teacher_has_section(uid: _uuid.UUID, sec_id: _uuid.UUID) -> bool:
            row = conn.execute(
                select(ta.c.id)
                .select_from(ta.join(tp, tp.c.id == ta.c.teacher_profile_id))
                .where(
                    tp.c.external_user_id == uid,
                    tp.c.is_active.is_(True),
                    ta.c.section_id == sec_id,
                    ta.c.is_active.is_(True),
                )
                .limit(1)
            ).first()
            return row is not None

        def _student_sections(uid: _uuid.UUID) -> list[Any]:
            return conn.execute(
                select(sec.c.id, sec.c.course_id, sec.c.semester_id, sec.c.is_active)
                .distinct()
                .select_from(
                    sec.join(enr, enr.c.section_id == sec.c.id).join(sp, sp.c.id == enr.c.student_profile_id)
                )
                .where(
                    sp.c.external_user_id == uid,
                    sp.c.is_active.is_(True),
                    func.upper(enr.c.status) == "ENROLLED",
                    sec.c.is_active.is_(True),
                )
                .order_by(sec.c.id)
            ).all()

        def _teacher_sections(uid: _uuid.UUID) -> list[Any]:
            return conn.execute(
                select(sec.c.id, sec.c.course_id, sec.c.semester_id, sec.c.is_active)
                .distinct()
                .select_from(
                    sec.join(ta, ta.c.section_id == sec.c.id).join(tp, tp.c.id == ta.c.teacher_profile_id)
                )
                .where(
                    tp.c.external_user_id == uid,
                    tp.c.is_active.is_(True),
                    ta.c.is_active.is_(True),
                    sec.c.is_active.is_(True),
                )
                .order_by(sec.c.id)
            ).all()

        actor_roles = set(actor_info.get("roles", [])) if status_code == 200 else set()
        actor_uid = _uuid.UUID(actor_info["user_id"]) if status_code == 200 else None
        is_priv = "admin" in actor_roles

        m = _re.search(r"/teachers/([0-9a-fA-F-]+)/sections/([0-9a-fA-F-]+)/assignment", path)
        if m:
            uid, sec_id = _uuid.UUID(m.group(1)), _uuid.UUID(m.group(2))
            if not is_priv and actor_uid != uid:
                return 403, {"detail": "Forbidden"}
            assigned = _teacher_has_section(uid, sec_id)
            return 200, {"assigned": assigned, "valid": assigned}

        if "teacher-assignments/validate" in path:
            uid = _uuid.UUID(query["teacher_user_id"][0])
            sec_id = _uuid.UUID(query["section_id"][0])
            if not is_priv and actor_uid != uid:
                return 403, {"detail": "Forbidden"}
            assigned = _teacher_has_section(uid, sec_id)
            return 200, {"assigned": assigned, "valid": assigned}

        m = _re.search(r"/students/([0-9a-fA-F-]+)/sections/([0-9a-fA-F-]+)/enrollment", path)
        if m:
            uid, sec_id = _uuid.UUID(m.group(1)), _uuid.UUID(m.group(2))
            if not is_priv and actor_uid != uid:
                return 403, {"detail": "Forbidden"}
            enrolled = any(s.id == sec_id for s in _student_sections(uid))
            return 200, {"enrolled": enrolled, "valid": enrolled}

        if "enrollments/validate" in path:
            uid = _uuid.UUID(query["student_user_id"][0])
            sec_id = _uuid.UUID(query["section_id"][0])
            if not is_priv and actor_uid != uid:
                return 403, {"detail": "Forbidden"}
            enrolled = any(s.id == sec_id for s in _student_sections(uid))
            return 200, {"enrolled": enrolled, "valid": enrolled}

        m = _re.search(r"/internal/access/students/([0-9a-fA-F-]+)/targets", path)
        if m:
            uid = _uuid.UUID(m.group(1))
            sections = _student_sections(uid)
            return 200, {
                "section_ids": [str(s.id) for s in sections],
                "course_ids": sorted({str(s.course_id) for s in sections}),
            }

        m = _re.search(r"/students/([0-9a-fA-F-]+)/sections/?$", path)
        if m:
            uid = _uuid.UUID(m.group(1))
            if not is_priv and actor_uid != uid:
                return 403, {"detail": "Forbidden"}
            sections = _student_sections(uid)
            return 200, {"section_ids": [str(s.id) for s in sections]}

        m = _re.search(r"/internal/access/(teachers|students)/([0-9a-fA-F-]+)/(courses|sections)/([0-9a-fA-F-]+)", path)
        if m:
            kind, uid, target_kind, target_id = m.group(1), _uuid.UUID(m.group(2)), m.group(3), _uuid.UUID(m.group(4))
            rows = _teacher_sections(uid) if kind == "teachers" else _student_sections(uid)
            allowed = any((s.course_id if target_kind == "courses" else s.id) == target_id for s in rows)
            return 200, {"allowed": allowed}

        m = _re.search(r"/sections/([0-9a-fA-F-]+)/roster", path)
        if m:
            sec_id = _uuid.UUID(m.group(1))
            if not is_internal and not is_priv and (actor_uid is None or not _teacher_has_section(actor_uid, sec_id)):
                return 403, {"detail": "Forbidden"}
            rows = conn.execute(
                select(enr.c.id.label("enrollment_id"), sp.c.id.label("sp_id"), sp.c.external_user_id, sp.c.student_number)
                .select_from(enr.join(sp, sp.c.id == enr.c.student_profile_id))
                .where(enr.c.section_id == sec_id, func.upper(enr.c.status) == "ENROLLED")
            ).all()
            return 200, {
                "section_id": str(sec_id),
                "total": len(rows),
                "limit": 1000,
                "offset": 0,
                "students": [
                    {
                        "enrollment_id": str(r.enrollment_id),
                        "student_profile_id": str(r.sp_id),
                        "external_user_id": str(r.external_user_id),
                        "student_number": r.student_number,
                    }
                    for r in rows
                ],
            }

        m = _re.search(r"/sections/([0-9a-fA-F-]+)$", path)
        if m:
            sec_id = _uuid.UUID(m.group(1))
            sec_row = conn.execute(
                select(sec.c.id, sec.c.course_id, sec.c.semester_id, sec.c.is_active).where(sec.c.id == sec_id)
            ).first()
            if sec_row is None:
                return 404, {"detail": "Section not found."}
            if not is_priv:
                if "teacher" in actor_roles and actor_uid and _teacher_has_section(actor_uid, sec_id):
                    pass
                elif "student" in actor_roles and actor_uid and any(s.id == sec_id for s in _student_sections(actor_uid)):
                    pass
                else:
                    return 403, {"detail": "Forbidden"}
            return 200, {
                "id": str(sec_row.id),
                "course_id": str(sec_row.course_id),
                "semester_id": str(sec_row.semester_id),
                "is_active": bool(sec_row.is_active),
            }
        return 404, {"detail": "Unknown internal academic route."}


# In-process JWKS, access-status, and academic relationship resolver for serverless calls
try:
    import httpx
    from jwt import PyJWKClient

    _orig_httpx_get = httpx.get
    _orig_client_get = httpx.Client.get
    _orig_async_get = httpx.AsyncClient.get

    def _in_process_response(url, kwargs):
        u = str(url)
        req = httpx.Request("GET", u)
        if "jwks.json" in u:
            return httpx.Response(200, json=get_in_memory_jwks(), request=req)
        if "access-status" in u:
            code, body = _verify_access_status_in_process(kwargs.get("headers"))
            return httpx.Response(code, json=body, request=req)
        if any(seg in u for seg in (":8002/", "academic-service", "/teacher-assignments/", "/enrollments/validate", "/internal/access/", "/students/", "/sections/")):
            if u.startswith(("http://localhost:8002", "http://127.0.0.1:8002", "http://academic")):
                code, body = _resolve_academic_in_process(u, kwargs.get("headers"), kwargs.get("params"))
                return httpx.Response(code, json=body, request=req)
        return None

    def patched_httpx_get(url, *args, **kwargs):
        resolved = _in_process_response(url, kwargs)
        if resolved is not None:
            return resolved
        return _orig_httpx_get(url, *args, **kwargs)

    def patched_client_get(self, url, *args, **kwargs):
        resolved = _in_process_response(url, kwargs)
        if resolved is not None:
            return resolved
        return _orig_client_get(self, url, *args, **kwargs)

    async def patched_async_get(self, url, *args, **kwargs):
        resolved = _in_process_response(url, kwargs)
        if resolved is not None:
            return resolved
        return await _orig_async_get(self, url, *args, **kwargs)

    httpx.get = patched_httpx_get
    httpx.Client.get = patched_client_get
    httpx.AsyncClient.get = patched_async_get
    PyJWKClient.fetch_data = lambda self: get_in_memory_jwks()
    logger.info("Installed strict in-process JWKS and relationship resolvers for serverless microservices.")
except Exception as exc:
    logger.warning("Could not install in-process resolvers: %s", exc)

# ==============================================================================
# 4. Service Loading
# ==============================================================================
@dataclass(frozen=True)
class GatewayService:
    router: APIRouter
    metadata: MetaData


def _app_module_names():
    return [name for name in sys.modules if name == "app" or name.startswith("app.")]


@contextmanager
def _service_app(service_dir: str):
    from smartedu_infra.runtime import shared_gateway_outboxes

    service_root = ROOT / "services" / service_dir
    package_spec = PathFinder.find_spec("app", [str(service_root)])
    if package_spec is None:
        raise ImportError(f"Missing application package for {service_dir}")

    previous_modules = {name: sys.modules.pop(name) for name in _app_module_names()}
    allow_sqlite = "ALLOW_LOCAL_GATEWAY_SQLITE"
    previous_allow_sqlite = os.environ.get(allow_sqlite)
    os.environ[allow_sqlite] = str(LOCAL_SQLITE).lower()
    try:
        with shared_gateway_outboxes():
            package = module_from_spec(package_spec)
            sys.modules["app"] = package
            package_spec.loader.exec_module(package)
            yield
    finally:
        for name in _app_module_names():
            sys.modules.pop(name, None)
        sys.modules.update(previous_modules)
        if previous_allow_sqlite is None:
            os.environ.pop(allow_sqlite, None)
        else:
            os.environ[allow_sqlite] = previous_allow_sqlite


def load_service(service_dir: str) -> GatewayService:
    with _service_app(service_dir):
        routes = importlib.import_module("app.api.v1.router")
        router = getattr(routes, "api_router", getattr(routes, "router", None))
        if not isinstance(router, APIRouter):
            raise ImportError(f"Missing API router for {service_dir}")

        from app.db.base import Base

        return GatewayService(router=router, metadata=Base.metadata)


# ==============================================================================
# 5. Database Bootstrap
# ==============================================================================
def _seed_identity(connection: Connection) -> None:
    with _service_app("identity-service"), Session(bind=connection) as db:
        from app.domain.campus import USER_CAMPUS_CONSTRAINT_NAME
        from app.domain.entities.user import User
        from app.scripts.seed_rbac import ensure_roles

        # Existing unified PostgreSQL databases were bootstrapped without an Alembic version table.
        # The startup transaction already holds the PostgreSQL advisory lock.
        if connection.dialect.name == "postgresql":
            columns = inspect(connection).get_columns(User.__tablename__)
            if not any(column["name"] == "campus" for column in columns):
                table = User.__table__
                ddl = CreateColumn(table.c.campus).compile(dialect=connection.dialect)
                connection.exec_driver_sql(f"ALTER TABLE users ADD COLUMN {ddl}")
                campus_check = next(
                    constraint for constraint in table.constraints
                    if isinstance(constraint, CheckConstraint)
                    and constraint.name == USER_CAMPUS_CONSTRAINT_NAME
                )
                connection.execute(AddConstraint(campus_check, isolate_from_table=False))

        ensure_roles(db)
        db.commit()


def init_database_tables() -> dict[str, str]:
    errors: dict[str, str] = {}
    try:
        with _gateway_engine().begin() as connection:
            if connection.dialect.name == "sqlite":
                # Serialize gateway startups that share a local database file.
                connection.exec_driver_sql("BEGIN IMMEDIATE")
            elif connection.dialect.name == "postgresql":
                connection.exec_driver_sql("SELECT pg_advisory_xact_lock(hashtext('smartedu-gateway-schema'))")
                try:
                    with connection.begin_nested():
                        connection.exec_driver_sql("CREATE EXTENSION IF NOT EXISTS vector")
                except SQLAlchemyError:
                    logger.info("Gateway could not initialize the optional PostgreSQL vector extension")

                # The Python package alone does not mean this database supports pgvector.
                # Keep existing JSON columns readable when an extension is installed later.
                learning = loaded_services.get("learning-service")
                if learning is not None:
                    chunks = learning.metadata.tables.get("self_learning_chunks")
                    if chunks is not None:
                        try:
                            from pgvector.sqlalchemy import Vector
                        except ImportError:
                            Vector = None
                        if Vector is not None:
                            column_type = connection.scalar(text("""
                                SELECT t.typname FROM pg_attribute a
                                JOIN pg_type t ON t.oid = a.atttypid
                                WHERE a.attrelid = to_regclass('self_learning_chunks')
                                AND a.attname = 'embedding' AND NOT a.attisdropped
                            """))
                            if column_type == "vector" or (
                                column_type is None and connection.scalar(
                                    text("SELECT to_regtype('vector') IS NOT NULL")
                                )
                            ):
                                chunks.c.embedding.type = Vector(768)

            for service_dir, service in loaded_services.items():
                try:
                    with connection.begin_nested():
                        service.metadata.create_all(bind=connection)
                        if service_dir == "identity-service":
                            _seed_identity(connection)
                        if service_dir == "academic-service":
                            with _service_app(service_dir):
                                from app.domain.campus_catalog import ensure_iub_campuses

                                ensure_iub_campuses(connection)
                except Exception:
                    logger.exception("Gateway database initialization failed for %s", service_dir)
                    errors[service_dir] = "schema initialization failed"
    except SQLAlchemyError:
        logger.exception("Gateway could not initialize the database")
        errors["database"] = "database initialization failed"
    return errors


# ==============================================================================
# 6. Lifespan & FastAPI Application Assembly
# ==============================================================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.bootstrap_errors = init_database_tables()
    yield


app = FastAPI(
    title="IUB Academic Portal API Gateway (Serverless)",
    version="1.0.0",
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
    lifespan=lifespan,
    redirect_slashes=False,
)

# Vercel Path Fix Middleware
@app.middleware("http")
async def vercel_path_fix_middleware(request: Request, call_next):
    # Paths that mean "Vercel handed us the serverless entrypoint, not the real
    # request path" — i.e. the /api/(.*) rewrite resolved to the function file.
    _ENTRYPOINT_PATHS = ("/api/index.py", "/api/index", "/api", "/api/")
    curr_path = request.scope.get("path", "")

    if curr_path in _ENTRYPOINT_PATHS:
        # 1. Preferred: the original path is carried explicitly by the rewrite as
        #    ?__vpath=/api/... (deterministic, independent of Vercel header names).
        real_path = (request.query_params.get("__vpath") or "").strip()

        # 2. Fallback: headers Vercel/edge proxies may set with the matched path.
        if not real_path:
            real_path = (
                request.headers.get("x-matched-path")
                or request.headers.get("x-vercel-matched-path")
                or request.headers.get("x-forwarded-uri")
                or request.headers.get("x-now-route-matches")
                or ""
            ).strip()

        if real_path:
            clean_path = real_path.split("?")[0]
            # Only adopt it if it actually points at an API route; never loop back
            # to the entrypoint itself (that is what causes the 405 fallthrough).
            if clean_path.startswith("/api") and clean_path not in _ENTRYPOINT_PATHS:
                request.scope["path"] = clean_path
                request.scope["raw_path"] = clean_path.encode("utf-8")

    # Drop the internal __vpath marker so downstream handlers never see it.
    qs = request.scope.get("query_string", b"")
    if b"__vpath=" in qs:
        from urllib.parse import parse_qsl, urlencode
        filtered = [(k, v) for k, v in parse_qsl(qs.decode("latin-1"), keep_blank_values=True) if k != "__vpath"]
        request.scope["query_string"] = urlencode(filtered).encode("latin-1")

    # Normalize trailing slash to match route handlers without 307/308 redirects
    curr_path = request.scope.get("path", "")
    if len(curr_path) > 1 and curr_path.endswith("/"):
        request.scope["path"] = curr_path.rstrip("/")

    import jwt
    from starlette.concurrency import run_in_threadpool

    authorization = request.headers.get("authorization", "")
    bearer_scheme, _, bearer_token = authorization.partition(" ")
    auth_entrypoints = {
        f"/api/v1/identity/auth/{action}" for action in ("login", "register", "refresh", "logout")
    }
    if (
        request.method != "OPTIONS"
        and request.scope.get("path") not in auth_entrypoints
        and bearer_scheme.lower() == "bearer"
    ):
        try:
            is_user_token = jwt.get_unverified_header(bearer_token).get("typ") == "at+jwt"
        except jwt.PyJWTError:
            is_user_token = False
        if is_user_token:
            code, body = await run_in_threadpool(
                _verify_access_status_in_process, {"authorization": authorization}
            )
            if code != 200:
                return JSONResponse(body, status_code=code, headers={"Cache-Control": "no-store"})

    response = await call_next(request)
    if request.scope.get("path", "").startswith("/api/"):
        response.headers["Cache-Control"] = "no-store, max-age=0"
    return response

# CORS Middleware (Strict explicit origins with credentials support)
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-Requested-With", "Idempotency-Key"],
)

# Services mapping: {url_slug: directory_name}
SERVICES_MAP = [
    ("identity", "identity-service"),
    ("academic", "academic-service"),
    ("attendance", "attendance-service"),
    ("scheduling", "scheduling-service"),
    ("facility", "facility-service"),
    ("facilities", "facility-service"),
    ("learning", "learning-service"),
    ("assessment", "assessment-service"),
    ("assessments", "assessment-service"),
    ("reporting", "reporting-service"),
    ("platform", "platform-service"),
    ("finance", "finance-service"),
    ("payroll", "payroll-service"),
    ("notification", "notification-service"),
    ("notifications", "notification-service"),
]

mounted_services: list[str] = []
loaded_services: dict[str, GatewayService] = {}
mount_errors: dict[str, str] = {}
for slug, service_dir in SERVICES_MAP:
    if service_dir in mount_errors:
        continue
    if service_dir not in loaded_services:
        try:
            loaded_services[service_dir] = load_service(service_dir)
        except ValidationError as exc:
            logger.error(
                "Gateway configuration rejected for %s: %s",
                service_dir,
                exc.errors(include_input=False, include_context=False, include_url=False),
            )
            mount_errors[service_dir] = "service configuration is invalid"
            continue
        except Exception:
            logger.exception("Gateway could not load %s", service_dir)
            mount_errors[service_dir] = "router or model initialization failed"
            continue
    app.include_router(loaded_services[service_dir].router, prefix=f"/api/v1/{slug}")
    mounted_services.append(slug)

logger.info("Mounted services on Vercel: %s", mounted_services)


# ==============================================================================
# 7. Health & Status Endpoints
# ==============================================================================
@app.get("/api/health")
@app.get("/api/v1/health")
def health_check(request: Request):
    schema_errors = {}
    database_reachable = False
    try:
        with _gateway_engine().connect() as connection:
            connection.execute(text("SELECT 1"))
            database_reachable = True
            tables = {table.name for service in loaded_services.values() for table in service.metadata.tables.values()}
            columns = inspect(connection).get_multi_columns(filter_names=sorted(tables)) if tables else {}
            present = {key: {column["name"] for column in value} for key, value in columns.items()}
            for name, service in loaded_services.items():
                if any(
                    {column.name for column in table.columns} - present.get((table.schema, table.name), set())
                    for table in service.metadata.tables.values()
                ):
                    schema_errors[name] = "required tables or columns are missing"
    except SQLAlchemyError:
        logger.warning("Gateway database readiness check failed")
        if database_reachable:
            schema_errors["database"] = "schema inspection failed"

    bootstrap_errors = getattr(request.app.state, "bootstrap_errors", None)
    if bootstrap_errors is None:
        bootstrap_errors = {"gateway": "database initialization has not run"}
    healthy = database_reachable and not (mount_errors or bootstrap_errors or schema_errors)
    payload = {
        "status": "healthy" if healthy else "unhealthy",
        "platform": "IUB Academic Portal",
        "runtime": "Vercel Serverless Python",
        "database_type": "SQLite Ephemeral" if LOCAL_SQLITE else "Neon PostgreSQL",
        "database_reachable": database_reachable,
        "mounted_services": mounted_services,
    }
    if mount_errors:
        payload["mount_errors"] = mount_errors
    if bootstrap_errors:
        payload["bootstrap_errors"] = bootstrap_errors
    if schema_errors:
        payload["schema_errors"] = schema_errors
    return JSONResponse(payload, status_code=200 if healthy else 503, headers={"Cache-Control": "no-store, max-age=0"})


@app.get("/api")
@app.get("/api/v1")
async def api_root():
    return {
        "message": "IUB API Gateway is active",
        "docs": "/api/docs",
        "version": "1.0.0",
        "mounted_services": mounted_services,
    }


@app.get("/.well-known/jwks.json")
@app.get("/api/v1/identity/.well-known/jwks.json")
async def jwks_endpoint():
    return get_in_memory_jwks()


@app.get("/api/v1/auth/access-status")
@app.get("/api/v1/identity/auth/access-status")
async def access_status_endpoint(request: Request):
    code, body = _verify_access_status_in_process(dict(request.headers))
    return JSONResponse(status_code=code, content=body, headers={"Cache-Control": "no-store"})
