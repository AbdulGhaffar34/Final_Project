"""Invalidate every issued token after role/activation changes."""

import sqlalchemy as sa
from alembic import op

revision = "0004_auth_version"
down_revision = "0003_identity_event_runtime"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "users", sa.Column("auth_version", sa.Integer(), nullable=False, server_default="0")
    )


def downgrade():
    op.drop_column("users", "auth_version")
