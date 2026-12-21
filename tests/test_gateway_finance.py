"""Verify the finance workflow using the unified gateway."""

from decimal import Decimal
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session


def test_bulk_billing_and_student_payment(gateway):
    root = "/api/v1/finance"
    origin = {"Origin": "http://localhost:5173"}

    with TestClient(gateway.app) as client:
        def login(identifier, password):
            response = client.post(
                "/api/v1/identity/auth/login", headers=origin,
                json={"identifier": identifier, "password": password},
            )
            assert response.status_code == 200, response.text
            return {**origin, "Authorization": f"Bearer {response.json()['access_token']}"}

        admin = login(*gateway.test_credentials["admin"])
        student = login(*gateway.test_credentials["student"])
        overview = client.get(f"{root}/portal/my-account", headers=student)
        assert overview.status_code == 200, overview.text
        student_id = overview.json()["account"]["student_user_id"]
        other_id = uuid4()
        with gateway._service_app("finance-service"):
            from app.services.invoice_service import InvoiceService

            with Session(gateway._gateway_engine()) as db:
                InvoiceService(db).get_or_create_account(other_id)
                db.commit()

        labels = {"program_id": str(uuid4()), "academic_year_id": str(uuid4()), "semester_number": 1}
        structure = client.post(
            f"{root}/fee-structures", headers=admin,
            json={**labels, "name": "Tuition test", "components": [{"name": "Tuition", "amount": "600"}]},
        )
        assert structure.status_code == 201, structure.text

        selection = {
            **labels, "fee_structure_id": structure.json()["id"],
            "student_ids": [student_id], "installments_count": 3,
        }
        missing_selection = client.post(f"{root}/invoices/bulk", headers=admin, json=labels)
        assert missing_selection.status_code == 422

        preview = client.post(f"{root}/invoices/bulk", headers=admin, json={**selection, "preview": True})
        assert preview.status_code == 200, preview.text
        assert preview.json()["eligible_students_count"] == 1

        generated = client.post(f"{root}/invoices/bulk", headers=admin, json=selection)
        assert generated.status_code == 200, generated.text
        assert generated.json()["created_count"] == 1
        assert client.get(
            f"{root}/invoices", headers=admin, params={"student_user_id": str(other_id)}
        ).json() == []

        duplicate = client.post(f"{root}/invoices/bulk", headers=admin, json=selection)
        assert duplicate.status_code == 200, duplicate.text
        assert duplicate.json()["created_count"] == 0

        invoice, = client.get(f"{root}/portal/my-account", headers=student).json()["invoices"]
        first, second, third = invoice["installments"]
        intent = client.post(
            f"{root}/payments/intent", headers=student,
            json={
                "invoice_id": invoice["id"], "installment_id": second["id"],
                "amount": second["amount"], "provider": "JAZZ_CASH",
            },
        )
        assert intent.status_code == 200, intent.text
        completed = client.post(
            f"{root}/payments/simulate", headers=student,
            json={"payment_intent_id": intent.json()["intent"]["id"]},
        )
        assert completed.status_code == 200, completed.text
        account = client.get(f"{root}/portal/my-account", headers=student).json()
        updated = {item["id"]: item for item in account["invoices"][0]["installments"]}
        assert updated[second["id"]]["status"] == "PAID"
        assert Decimal(updated[first["id"]]["paid_amount"]) == 0
        assert Decimal(updated[third["id"]]["paid_amount"]) == 0
        assert account["payments"][0]["id"] == completed.json()["id"]
