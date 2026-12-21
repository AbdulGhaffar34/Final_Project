"""Gateway integration security tests for api/index.py (Vercel unified serverless entrypoint)."""

from __future__ import annotations

import secrets
import uuid

from fastapi.testclient import TestClient


def test_gateway_auth_idor_cors_and_access_status(gateway):
    gw = gateway
    with TestClient(gw.app) as client:
        # 1. AUTH-1: Unauthenticated access-status and protected routes return 401
        assert client.get("/api/v1/auth/access-status").status_code == 401
        assert client.get("/api/v1/identity/auth/access-status").status_code == 401
        assert client.get("/api/v1/identity/users/me").status_code == 401

        # Forged unsigned/wrong-key JWT must be rejected (401), never verify_signature=False
        import jwt as pyjwt
        forged = pyjwt.encode({"sub": str(uuid.uuid4()), "roles": ["admin"]}, secrets.token_urlsafe(32), algorithm="HS256")
        assert (
            client.get("/api/v1/auth/access-status", headers={"Authorization": f"Bearer {forged}"}).status_code
            == 401
        )

        # 2. CORS: Arbitrary origin & attacker *.vercel.app must not get ACAO reflection
        for bad_origin in ("https://attacker.vercel.app", "https://evil.example"):
            pre = client.options(
                "/api/v1/identity/auth/login",
                headers={"Origin": bad_origin, "Access-Control-Request-Method": "POST"},
            )
            assert pre.headers.get("access-control-allow-origin") != bad_origin
            assert pre.headers.get("access-control-allow-origin") != "*"

        # 3. Privately provisioned accounts issue database-verified sessions
        for identifier, pwd, expected_role in [
            (*gateway.test_credentials["admin"], "admin"),
            (*gateway.test_credentials["teacher"], "teacher"),
            (*gateway.test_credentials["student"], "student"),
        ]:
            login = client.post(
                "/api/v1/identity/auth/login",
                headers={"Origin": "http://localhost:5173"},
                json={"identifier": identifier, "password": pwd},
            )
            assert login.status_code == 200, f"Login failed for {identifier}: {login.text}"
            tok = login.json()["access_token"]
            status_res = client.get(
                "/api/v1/auth/access-status",
                headers={"Authorization": f"Bearer {tok}"},
            )
            assert status_res.status_code == 200
            assert expected_role in status_res.json()["roles"]

        # 4. AUTH-4: Logout revokes active access token on gateway /access-status too
        stud_login = client.post(
            "/api/v1/identity/auth/login",
            headers={"Origin": "http://localhost:5173"},
            json=dict(zip(("email", "password"), gw.test_credentials["student"])),
        )
        assert stud_login.status_code == 200
        stud_tok = stud_login.json()["access_token"]
        stud_hdr = {"Authorization": f"Bearer {stud_tok}", "Origin": "http://localhost:5173"}
        assert client.get("/api/v1/auth/access-status", headers=stud_hdr).status_code == 200

        logout_res = client.post("/api/v1/identity/auth/logout", headers=stud_hdr)
        assert logout_res.status_code == 204
        assert client.get("/api/v1/auth/access-status", headers=stud_hdr).status_code == 401

        # 5. AUTH-2: Gateway Academic resolver does NOT blindly return True for unassigned teacher/student
        t_login = client.post(
            "/api/v1/identity/auth/login",
            headers={"Origin": "http://localhost:5173"},
            json=dict(zip(("email", "password"), gw.test_credentials["teacher"])),
        )
        t_tok = t_login.json()["access_token"]
        t_uid = client.get("/api/v1/auth/access-status", headers={"Authorization": f"Bearer {t_tok}"}).json()["user_id"]
        other_uid = str(uuid.uuid4())
        random_sec = str(uuid.uuid4())

        code, _body = gw._resolve_academic_in_process(
            f"http://localhost:8002/api/v1/teachers/{other_uid}/sections/{random_sec}/assignment",
            {"Authorization": f"Bearer {t_tok}"},
        )
        assert code == 403  # IDOR across teacher IDs rejected!

        code2, body2 = gw._resolve_academic_in_process(
            f"http://localhost:8002/api/v1/teachers/{t_uid}/sections/{random_sec}/assignment",
            {"Authorization": f"Bearer {t_tok}"},
        )
        assert code2 == 200
        assert body2["assigned"] is False and body2["valid"] is False


def test_password_reset_request_works_without_redis(gateway):
    with TestClient(gateway.app) as client:
        response = client.post(
            "/api/v1/identity/auth/password/forgot",
            json={"email": "unknown-audit-user@example.edu"},
        )
        assert response.status_code == 202, response.text
        assert "no-store" in response.headers["cache-control"].split(", ")

def test_student_registration_staff_roles_and_logout(gateway):
    from sqlalchemy import text

    auth = "/api/v1/identity/auth"
    admin_api = "/api/v1/identity/users"
    teacher_api = "/api/v1/assessments/teachers/me/assignments"
    campus = "Rahim Yar Khan Sub-Campus"
    password = secrets.token_urlsafe(24) + "Aa!7"
    student = {
        "email": " New-Student@EXAMPLE.EDU ",
        "password": password,
        "full_name": "New Student",
        "campus": campus,
    }

    with TestClient(gateway.app, headers={"Origin": "http://localhost:5173"}) as client:
        for path in (auth + "/me", admin_api, teacher_api):
            assert client.get(path).status_code == 401
        for credentials in ({}, {"email": student["email"], "password": secrets.token_urlsafe(20)}):
            rejected = client.post(auth + "/login", json=credentials)
            assert rejected.status_code == 401
            assert "set-cookie" not in rejected.headers
        for requested_role in ("ADMIN", "TEACHER"):
            assert client.post(auth + "/register", json={**student, "role": requested_role}).status_code == 400
        invalid = client.post(auth + "/register", json={**student, "campus": "Unlisted Campus"})
        assert invalid.status_code == 422
        assert password not in invalid.text
        created = client.post(auth + "/register", json=student)
        assert created.status_code == 201
        profile = created.json()
        assert (profile["role"], profile["roles"], profile["email"], profile["campus"]) == (
            "STUDENT", ["student"], "new-student@example.edu", campus,
        )
        assert "httponly" in created.headers["set-cookie"].lower()
        assert "samesite=lax" in created.headers["set-cookie"].lower()
        assert client.post(auth + "/register", json=student).status_code == 409
        with gateway._gateway_engine().connect() as connection:
            stored_hash, stored_campus = connection.execute(
                text("SELECT password_hash, campus FROM users WHERE email = :email"),
                {"email": profile["email"]},
            ).one()
            assert stored_hash.startswith("$argon2id$")
            assert stored_hash != password
            assert stored_campus == campus

        signin = client.post(auth + "/login", json={"email": profile["email"], "password": password})
        assert signin.status_code == 200
        token = signin.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        current = client.get(auth + "/me", headers=headers)
        assert current.status_code == 200
        assert current.json()["id"] == profile["id"]
        assert "no-store" in current.headers["cache-control"]
        for response in (created, signin, current):
            assert "password_hash" not in response.json()
            assert password not in response.text
        assert client.get(teacher_api, headers=headers).status_code == 403
        assert client.get(admin_api, headers=headers).status_code == 403
        assert client.post(admin_api, json={**student, "role": "admin"}, headers=headers).status_code == 403
        assert client.post(auth + "/logout", headers=headers).status_code == 204
        assert client.get(auth + "/me", headers=headers).status_code == 401
        assert client.get("/api/v1/academic/students/me/sections", headers=headers).status_code == 401
        assert client.post(auth + "/refresh").status_code == 401

        for role, expected in (("teacher", 403), ("admin", 200)):
            email, credential = gateway.test_credentials[role]
            signed_in = client.post(auth + "/login", json={"email": email, "password": credential})
            assert signed_in.status_code == 200
            assert signed_in.json()["role"] == role.upper()
            headers = {"Authorization": "Bearer " + signed_in.json()["access_token"]}
            assert client.get(admin_api, headers=headers).status_code == expected
            if role == "teacher":
                assert client.get(teacher_api, headers=headers).status_code == 200
                assert client.post(admin_api, json={**student, "role": "admin"}, headers=headers).status_code == 403
