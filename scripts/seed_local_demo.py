"""Seed labelled demo fixtures through the gateway, never another service's DB.

Only the generated, isolated local environment is supported. Credentials and
fixture IDs are retained under ignored .integration/runtime for repeatable QA.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone

import httpx
from dotenv import dotenv_values
from local_stack import ROOT, RUNTIME

BASE = "http://localhost:18080"


def main():
    secrets = json.loads((RUNTIME / "secrets.json").read_text())
    account_env = {**dotenv_values(ROOT / ".env.local"), **os.environ}
    personnel = {
        role: (
            account_env.get(f"SEED_{role.upper()}_EMAIL"),
            account_env.get(f"SEED_{role.upper()}_PASSWORD"),
        )
        for role in ("admin", "teacher", "checker")
    }
    if not all(email and password for email, password in personnel.values()):
        raise SystemExit("Privately provision the demo administrator, teacher, and finance checker first. See docs/IUB_AUTHENTICATION.md.")
    client = httpx.Client(base_url=BASE, timeout=20, headers={"Origin": "http://localhost:5173"})
    fixture_file = RUNTIME / "demo-fixtures.json"
    fixtures = json.loads(fixture_file.read_text()) if fixture_file.exists() else {}

    def request(method, service, path, payload=None, token=None):
        public_name = {"assessment": "assessments", "notification": "notifications", "facility": "facilities"}.get(service, service)
        response = client.request(method, f"/api/v1/{public_name}/{path}", json=payload,
                                  headers={"Authorization": f"Bearer {token}"} if token else {})
        if response.status_code >= 400:
            # Credentials and response bodies are not written to terminal logs.
            raise RuntimeError(f"Demo operation {method} {service}/{path}: HTTP {response.status_code}; request {response.headers.get('X-Request-ID')}")
        return response.json() if response.status_code != 204 else None

    def login(role):
        email, password = personnel[role]
        return request("POST", "identity", "auth/login", {"email": email, "password": password})

    sessions = {role: login(role) for role in personnel}
    tokens = {role: session["access_token"] for role, session in sessions.items()}

    def create(key, service, path, payload, role="admin"):
        if key not in fixtures:
            fixtures[key] = request("POST", service, path, payload, tokens[role])
            fixture_file.write_text(json.dumps(fixtures, indent=2), encoding="utf-8")
            print(f"Created demo fixture: {key}", flush=True)
        return fixtures[key]

    if "teacher-profile" in fixtures and fixtures.get("teacher", {}).get("id") != sessions["teacher"]["id"]:
        raise SystemExit("Existing demo fixtures use another teacher. Run against a fresh local QA database.")
    fixtures["teacher"] = {"id": sessions["teacher"]["id"]}
    create("student", "identity", "users", {
        "email": "student@demo.example.edu",
        "full_name": "Demo Student",
        "password": secrets["STUDENT_PASSWORD"],
        "role": "student",
        "campus": "Abbasia Campus",
    })
    tokens["student"] = request("POST", "identity", "auth/login", {
        "email": fixtures["student"]["email"], "password": secrets["STUDENT_PASSWORD"],
    })["access_token"]
    department = create("department", "academic", "departments", {"code": "DEMO-CS", "name": "Demo · Computer Science"})
    program = create("program", "academic", "programs", {"department_id": department["id"], "code": "DEMO-BSCS", "name": "Demo · BS Computer Science", "duration_semesters": 8})
    year = create("year", "academic", "academic-years", {"code": "DEMO-2026", "name": "Demo · Academic Year 2026", "starts_on": "2026-01-01", "ends_on": "2026-12-31"})
    semester = create("semester", "academic", "semesters", {"academic_year_id": year["id"], "number": 1, "name": "Demo · Autumn 2026", "starts_on": "2026-08-01", "ends_on": "2026-12-20"})
    course = create("course", "academic", "courses", {"program_id": program["id"], "code": "DEMO-CS101", "title": "Demo · Distributed Systems", "credits": 3, "semester_number": 1})
    section = create("section", "academic", "sections", {"course_id": course["id"], "semester_id": semester["id"], "code": "DEMO-A", "capacity": 40})
    student = create("student-profile", "academic", "student-profiles", {"external_user_id": fixtures["student"]["id"], "student_number": "DEMO-SP26-001", "program_id": program["id"], "admission_year_id": year["id"], "current_semester": 1})
    teacher = create("teacher-profile", "academic", "teacher-profiles", {"external_user_id": fixtures["teacher"]["id"], "employee_number": "DEMO-T001", "department_id": department["id"], "designation": "Demo Lecturer"})
    create("enrollment", "academic", "enrollments", {"student_profile_id": student["id"], "section_id": section["id"]})
    create("teacher-assignment", "academic", "teacher-assignments", {"teacher_profile_id": teacher["id"], "section_id": section["id"]})
    create("schedule", "scheduling", "schedules", {"section_id": section["id"], "teacher_user_id": fixtures["teacher"]["id"], "weekday": 3, "starts_at": "09:00:00", "ends_at": "10:00:00", "effective_from": "2026-08-01", "effective_to": "2026-12-20", "timezone_name": "Asia/Karachi"})
    for index, status in enumerate(("PRESENT", "PRESENT", "ABSENT", "LATE", "PRESENT")):
        date = f"2026-10-{index+1:02}"
        session = create(f"attendance-{date}", "attendance", "sessions", {"section_id": section["id"], "session_date": date, "starts_at": "09:00:00", "ends_at": "10:00:00"}, "teacher")
        current = request("GET", "attendance", f"sessions/{session['id']}", token=tokens["teacher"])
        if current["status"] == "OPEN":
            request("PUT", "attendance", f"sessions/{session['id']}/records", {"records": [{"student_user_id": fixtures["student"]["id"], "status": status}]}, tokens["teacher"])
            request("POST", "attendance", f"sessions/{session['id']}/finalize", {}, tokens["teacher"])
    create("facility", "facility", "facilities", {"code": "DEMO-LAB", "name": "Demo · Innovation Lab", "kind": "LAB", "capacity": 30, "building": "Demo Block", "description": "Explicit demonstration fixture."})
    now = datetime.now(timezone.utc)
    create("booking", "facility", "bookings", {"facility_id": fixtures["facility"]["id"], "purpose": "Demo study group", "attendees": 4, "starts_at": (now+timedelta(days=1)).isoformat(), "ends_at": (now+timedelta(days=1,hours=1)).isoformat()}, "student")
    resource = create("resource", "learning", "resources", {"title": "Demo · Your distributed systems toolkit", "resource_type": "NOTE", "description": "A labelled demo resource for end-to-end verification.", "targets": [{"target_type": "SECTION", "target_id": section["id"]}], "tags": ["demo", "systems"]}, "teacher")
    create("resource-version", "learning", f"resources/{resource['id']}/versions", {"text_content": "Demo lesson: independent services own their data and communicate through contracts and durable events."}, "teacher")
    request("POST", "learning", f"resources/{resource['id']}/publish", {}, tokens["teacher"])
    bank = create("bank", "assessment", "banks", {"name": "Demo · Systems fundamentals", "course_id": course["id"]}, "teacher")
    question = create("question", "assessment", "questions", {"bank_id": bank["id"], "question_type": "MCQ_SINGLE", "prompt": "Which mechanism reliably publishes committed domain events?", "choices": [{"text": "Transactional outbox", "is_correct": True}, {"text": "Browser storage", "is_correct": False}], "points": 5}, "teacher")
    quiz = create("quiz", "assessment", "quizzes", {"title": "Demo · Systems knowledge check", "course_id": course["id"], "duration_minutes": 15}, "teacher")
    create("quiz-question", "assessment", f"quizzes/{quiz['id']}/questions", {"question_id": question["id"], "position": 0}, "teacher")
    request("POST", "assessment", f"quizzes/{quiz['id']}/publish", {}, tokens["teacher"])
    create("assessment-assignment", "assessment", f"quizzes/{quiz['id']}/assignments", {"section_id": section["id"], "opens_at": (now-timedelta(days=1)).isoformat(), "due_at": (now+timedelta(days=30)).isoformat(), "attempt_limit": 5}, "teacher")
    create("announcement", "notification", "teacher/announcements", {"section_id": section["id"], "title": "Demo · Welcome to your workspace", "body": "Your timetable, attendance, resources, and assessments are connected. This is a labelled demonstration announcement."}, "teacher")
    create("support-ticket", "platform", "support/tickets", {"subject": "Demo · Workspace feedback", "description": "This labelled support ticket verifies the service-owned help workflow."}, "student")

    # Wave 17: Finance & Payroll Seed Fixtures
    create("fee-structure", "finance", "fee-structures", {
        "name": "Demo · BSCS Autumn 2026",
        "program_id": program["id"],
        "academic_year_id": year["id"],
        "semester_number": 1,
        "components": [
            {"name": "Tuition Fee", "component_type": "TUITION", "amount": 65000.0, "is_refundable": False, "eligible_for_scholarship": True},
            {"name": "Examination Fee", "component_type": "EXAMINATION", "amount": 5000.0, "is_refundable": False, "eligible_for_scholarship": False},
            {"name": "Laboratory Fee", "component_type": "LABORATORY", "amount": 3000.0, "is_refundable": False, "eligible_for_scholarship": False},
            {"name": "Library Fee", "component_type": "LIBRARY", "amount": 2000.0, "is_refundable": False, "eligible_for_scholarship": False}
        ]
    })

    scholarship = create("scholarship", "finance", "scholarships", {
        "name": "Demo · Academic Merit Scholarship",
        "code": "DEMO-MERIT-25",
        "scholarship_type": "MERIT",
        "percentage": 25.0,
        "applies_to_components": ["TUITION"]
    })

    create("scholarship-award", "finance", "scholarships/awards", {
        "scholarship_id": scholarship["id"],
        "student_user_id": fixtures["student"]["id"],
        "academic_year_id": year["id"],
        "semester_number": 1
    })

    invoice = create("student-invoice", "finance", "invoices", {
        "student_user_id": fixtures["student"]["id"],
        "program_id": program["id"],
        "academic_year_id": year["id"],
        "semester_number": 1,
        "installments_count": 3
    })

    if invoice.get("installments") and len(invoice["installments"]) > 0:
        inst1 = invoice["installments"][0]
        intent_resp = create("fee-payment-intent", "finance", "payments/intent", {
            "invoice_id": invoice["id"],
            "installment_id": inst1["id"],
            "amount": float(inst1["amount"]),
            "provider": "JAZZ_CASH"
        }, role="student")
        intent_id = intent_resp.get("intent", {}).get("id") or intent_resp.get("id")
        create("fee-payment", "finance", "payments/simulate", {
            "payment_intent_id": intent_id,
            "fail": False
        }, role="student")

    teacher_payroll = create("teacher-payroll-profile", "payroll", "profiles", {
        "user_id": fixtures["teacher"]["id"],
        "employee_number": "DEMO-IUB-DEMO-001",
        "full_name": sessions["teacher"]["full_name"],
        "email": sessions["teacher"]["email"],
        "department_id": department["id"],
        "designation": "Assistant Professor",
        "employment_type": "FULL_TIME",
        "bank_name": "Meezan Bank Ltd",
        "bank_account_number": "010101010101",
        "is_active": True
    })

    create("salary-structure", "payroll", "structures", {
        "employee_profile_id": teacher_payroll["id"],
        "effective_from": "2026-01-01",
        "base_salary": 120000.0,
        "components": [
            {"name": "House Rent Allowance", "component_type": "ALLOWANCE", "amount": 15000.0, "is_percentage": False},
            {"name": "Medical Allowance", "component_type": "ALLOWANCE", "amount": 5000.0, "is_percentage": False},
            {"name": "Income Tax Withholding", "component_type": "DEDUCTION", "amount": 8000.0, "is_percentage": False},
            {"name": "Provident Fund", "component_type": "DEDUCTION", "amount": 4000.0, "is_percentage": False}
        ]
    })

    payroll_period = create("payroll-period", "payroll", "periods", {
        "year": 2026,
        "month": 9,
        "start_date": "2026-09-01",
        "end_date": "2026-09-30"
    })

    payroll_run = create("payroll-run", "payroll", "runs", {
        "period_id": payroll_period["id"],
        "notes": "Demo · September 2026 Faculty Payroll"
    }, role="admin")

    create("payroll-run-approval", "payroll", f"runs/{payroll_run['id']}/decision", {
        "approved": True,
        "notes": "Verified by Demo Finance Checker"
    }, role="checker")

    create("payroll-disbursement", "payroll", f"disbursements/runs/{payroll_run['id']}/disburse", {}, role="admin")

    client.close()
    print("Local demo fixtures ready. Credentials remain in .integration/runtime/secrets.json.")


if __name__ == "__main__":
    main()
