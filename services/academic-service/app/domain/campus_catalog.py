"""Institutional campus directory. Codes are internal portal identifiers."""

from uuid import uuid4

from sqlalchemy import Connection

from app.domain.models import Campus

IUB_CAMPUSES = {
    "IUB-BJ": "Baghdad-ul-Jadeed Campus",
    "IUB-AB": "Abbasia Campus",
    "IUB-KF": "Khawaja Fareed Campus",
    "IUB-RYK": "Rahim Yar Khan Sub-Campus",
    "IUB-BN": "Bahawalnagar Sub-Campus",
}


def ensure_iub_campuses(connection: Connection) -> None:
    campuses = Campus.__table__
    existing_codes = set(connection.scalars(campuses.select().with_only_columns(campuses.c.code)))
    for code, name in IUB_CAMPUSES.items():
        if code not in existing_codes:
            connection.execute(campuses.insert().values(id=uuid4(), code=code, name=name))
