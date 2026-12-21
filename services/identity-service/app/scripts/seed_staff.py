"""Provision staff accounts from private environment settings or a local JSON file."""

import argparse
import json
import os
from collections.abc import Mapping
from pathlib import Path
from typing import Literal

from dotenv import dotenv_values
from pydantic import SecretStr, ValidationError
from smartedu_security import PasswordPolicyError
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError

from app.db.session import SessionLocal
from app.domain.campus import CampusName
from app.domain.entities.user import User
from app.schemas.user import UserRegister
from app.scripts.seed_rbac import ensure_roles
from app.security.password import hash_password
from app.sprint18 import security_settings
from app.sprint18_security.registration import enforce_registration_password


class StaffSeed(UserRegister):
    role: Literal["teacher", "admin"]
    campus: CampusName
    password: SecretStr


def load_staff(env: Mapping[str, str | None], source: Path | None) -> list[StaffSeed]:
    rows = []
    if source is not None:
        parsed = json.loads(source.read_text(encoding="utf-8"))
        if not isinstance(parsed, list):
            raise ValueError("Staff seed file must contain an array of accounts.")
        rows.extend(parsed)
    for role in ("admin", "teacher"):
        prefix = f"SEED_{role.upper()}_"
        fields = {
            field: env.get(prefix + key)
            for field, key in (
                ("email", "EMAIL"),
                ("password", "PASSWORD"),
                ("full_name", "NAME"),
                ("campus", "CAMPUS"),
            )
        }
        if any(fields.values()):
            rows.append({"role": role, **fields})

    accounts = [StaffSeed.model_validate(row) for row in rows]
    emails = [str(account.email) for account in accounts]
    if len(set(emails)) != len(emails):
        raise ValueError("Each email must occur only once in a staff seed batch.")
    return accounts


def seed_staff(db, accounts: list[StaffSeed]) -> list[tuple[str, str, str]]:
    roles = ensure_roles(db)
    results = []
    for account in accounts:
        email = str(account.email)
        password = account.password.get_secret_value()
        enforce_registration_password(
            password=password,
            email=email,
            full_name=account.full_name,
            settings=security_settings(),
        )
        existing = db.scalar(select(User).where(User.email == email))
        if existing is not None:
            if {role.name for role in existing.roles} != {account.role}:
                raise ValueError("An account already exists with a different role.")
            # Preserve existing staff credentials, identity and active state on reruns.
            results.append((email, account.role, "unchanged"))
            continue
        db.add(
            User(
                email=email,
                full_name=account.full_name,
                campus=account.campus,
                password_hash=hash_password(password),
                roles=[roles[account.role]],
                is_active=True,
                is_verified=True,
            )
        )
        results.append((email, account.role, "created"))
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--env-file", type=Path, default=Path(".env.local"))
    parser.add_argument("--file", type=Path, help="Path to a private seed_staff.local.json file.")
    args = parser.parse_args()
    try:
        env = {**dotenv_values(args.env_file), **os.environ}
        accounts = load_staff(env, args.file)
        if not accounts:
            raise ValueError("No staff seed accounts were provided.")
        with SessionLocal.begin() as db:
            results = seed_staff(db, accounts)
    except (ValidationError, PasswordPolicyError):
        raise SystemExit("Invalid staff seed account or password policy violation.") from None
    except (ValueError, OSError) as exc:
        # JSON and file parsing exceptions may include input. Keep command output free of secrets.
        if type(exc) is ValueError:
            raise SystemExit(str(exc)) from None
        raise SystemExit("Unable to read the private staff seed input.") from None
    except SQLAlchemyError:
        raise SystemExit("Staff provisioning failed. Check the database and migrations.") from None
    for email, role, status in results:
        print(f"{email} {role.upper()} {status}")


if __name__ == "__main__":
    main()
