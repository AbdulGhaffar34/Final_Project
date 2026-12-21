"""Add an IUB campus to the identity profile."""

import sqlalchemy as sa
from alembic import op

revision = "0008_user_campus"
down_revision = "0007_auth_buckets"
branch_labels = depends_on = None

CAMPUSES = (
    'Baghdad-ul-Jadeed Campus',
    'Abbasia Campus',
    'Khawaja Fareed Campus',
    'Rahim Yar Khan Sub-Campus',
    'Bahawalnagar Sub-Campus',
)
CAMPUS_CONSTRAINT = "ck_users_valid_campus"


def upgrade():
    with op.batch_alter_table("users") as batch:
        batch.add_column(sa.Column("campus", sa.String(60), nullable=True))
        batch.create_check_constraint(
            op.f(CAMPUS_CONSTRAINT),
            "campus IS NULL OR campus IN (" + ", ".join(repr(name) for name in CAMPUSES) + ")",
        )


def downgrade():
    with op.batch_alter_table("users") as batch:
        batch.drop_constraint(op.f(CAMPUS_CONSTRAINT), type_="check")
        batch.drop_column("campus")
