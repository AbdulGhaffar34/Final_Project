"""Run real browser tests without exposing generated demo credentials."""
import argparse
import json
import os
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

import httpx
from verify_credentials import credentials

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--review", action="store_true", help="Also run the browser accessibility review.")
args = parser.parse_args()

ROOT = Path(__file__).resolve().parents[1]
env = {**os.environ, "SMARTEDU_FRONTEND_URL": "http://localhost:5173", "SMARTEDU_BROWSER_CHANNEL": os.environ.get("SMARTEDU_BROWSER_CHANNEL", "chrome"), "SMARTEDU_E2E_VIDEO": "false", "SMARTEDU_E2E_LOGIN_PACING_MS": "7000"}
for role in ("student", "teacher", "admin"):
    for field, value in credentials(role).items():
        env[f"SMARTEDU_E2E_{role.upper()}_{field.upper()}"] = value
command = [str(ROOT / "tests/e2e/node_modules/.bin/playwright.cmd"), "test", "--workers=1"] if os.name == "nt" else ["npx", "playwright", "test", "--workers=1"]
fixtures = json.loads((ROOT / ".integration/runtime/demo-fixtures.json").read_text())
with httpx.Client(base_url="http://localhost:18080", timeout=20) as client:
    response = client.post("/api/v1/identity/auth/login", json=credentials("teacher"), headers={"Origin": "http://localhost:5173"})
    if response.status_code != 200:
        raise SystemExit(f"E2E fixture login HTTP {response.status_code}")
    headers = {"Authorization": f"Bearer {response.json()['access_token']}", "Origin": "http://localhost:5173"}

    def create(path, payload):
        result = client.post("/api/v1/assessments/" + path, json=payload, headers=headers)
        if result.status_code not in (200, 201, 202):
            raise SystemExit(f"E2E fixture creation HTTP {result.status_code}")
        return result.json()

    for duration, variable, title in (
        (15, "SMARTEDU_E2E_ASSIGNMENT_ID", "Demo QA · Browser saved progress"),
        (1, "SMARTEDU_E2E_TIMED_ASSIGNMENT_ID", "Demo QA · Browser timed assessment"),
    ):
        quiz = create("quizzes", {"title": title, "course_id": fixtures["course"]["id"], "duration_minutes": duration})
        create(f"quizzes/{quiz['id']}/questions", {"question_id": fixtures["question"]["id"]})
        create(f"quizzes/{quiz['id']}/publish", {})
        current = datetime.now(UTC)
        assignment = create(f"quizzes/{quiz['id']}/assignments", {
            "section_id": fixtures["section"]["id"],
            "opens_at": (current - timedelta(minutes=1)).isoformat(),
            "due_at": (current + timedelta(hours=1)).isoformat(),
        })
        env[variable] = assignment["id"]
result = subprocess.run(command, cwd=ROOT / "tests/e2e", env=env)
if result.returncode == 0 and args.review:
    result = subprocess.run(
        ["node", "apps/frontend/scripts/review-complete.cjs"], cwd=ROOT, env=env
    )
raise SystemExit(result.returncode)
