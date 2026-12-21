"""Read local verification credentials without displaying them."""

import json
import os
from pathlib import Path

from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parents[1]


def credentials(role: str) -> dict[str, str]:
    env = {**dotenv_values(ROOT / ".env.local"), **os.environ}
    prefix = f"SMARTEDU_E2E_{role.upper()}"
    email, password = env.get(f"{prefix}_EMAIL"), env.get(f"{prefix}_PASSWORD")
    if role == "student" and not (email and password):
        runtime = ROOT / ".integration/runtime"
        fixtures = json.loads((runtime / "demo-fixtures.json").read_text(encoding="utf-8"))
        secrets = json.loads((runtime / "secrets.json").read_text(encoding="utf-8"))
        email, password = fixtures["student"]["email"], secrets["STUDENT_PASSWORD"]
    if role != "student" and not (email and password):
        prefix = f"SEED_{role.upper()}"
        email, password = env.get(f"{prefix}_EMAIL"), env.get(f"{prefix}_PASSWORD")
    if not email or not password:
        raise SystemExit(f"Configure private {role} credentials in .env.local before running verification.")
    return {"email": email, "password": password}
