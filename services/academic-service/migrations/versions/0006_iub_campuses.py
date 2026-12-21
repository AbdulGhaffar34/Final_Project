"""Install the institutional campus catalog without guessing department assignments."""

from uuid import uuid4

import sqlalchemy as sa
from alembic import op

revision = "0006_iub_campuses"
down_revision = "0005_wave10_catalog_lifecycle"
branch_labels = depends_on = None

IUB_CAMPUSES = {
    "IUB-BJ": "Baghdad-ul-Jadeed Campus",
    "IUB-AB": "Abbasia Campus",
    "IUB-KF": "Khawaja Fareed Campus",
    "IUB-RYK": "Rahim Yar Khan Sub-Campus",
    "IUB-BN": "Bahawalnagar Sub-Campus",
}


def upgrade():
    connection = op.get_bind()
    metadata = sa.MetaData()
    campuses = sa.Table("campuses", metadata, autoload_with=connection)
    departments = sa.Table("departments", metadata, autoload_with=connection)
    rows = connection.execute(campuses.select().order_by(campuses.c.created_at, campuses.c.id))
    keep = {}
    retire = []
    for row in rows:
        code = next((key for key, name in IUB_CAMPUSES.items() if row.name == name), None)
        if code is None:
            retire.append(row.id)
        elif code not in keep:
            keep[code] = row.id
        else:
            connection.execute(
                departments.update()
                .where(departments.c.campus_id == row.id)
                .values(campus_id=keep[code])
            )
            retire.append(row.id)
    if retire:
        connection.execute(
            departments.update().where(departments.c.campus_id.in_(retire)).values(campus_id=None)
        )
        connection.execute(campuses.delete().where(campuses.c.id.in_(retire)))
    for campus_id in keep.values():
        connection.execute(
            campuses.update()
            .where(campuses.c.id == campus_id)
            .values(code="tmp-" + uuid4().hex[:24])
        )
    for code, name in IUB_CAMPUSES.items():
        if code in keep:
            connection.execute(
                campuses.update()
                .where(campuses.c.id == keep[code])
                .values(code=code, name=name, is_active=True)
            )
        else:
            connection.execute(campuses.insert().values(id=uuid4(), code=code, name=name))


def downgrade():
    # Campus classifications removed in upgrade can only be recovered from a database backup.
    pass
