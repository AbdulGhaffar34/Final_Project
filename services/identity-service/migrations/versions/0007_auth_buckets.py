"""Persist rate limit and login lockout buckets."""

import sqlalchemy as sa
from alembic import op

revision = "0007_auth_buckets"
down_revision = "0006_wave14_user_imports"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "auth_rate_limit_buckets",
        sa.Column("bucket_key", sa.String(length=128), nullable=False),
        sa.Column("count", sa.Integer(), nullable=False),
        sa.Column("window_expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("bucket_key"),
    )
    op.create_table(
        "login_lockout_buckets",
        sa.Column("subject_key", sa.String(length=128), nullable=False),
        sa.Column("failure_count", sa.Integer(), nullable=False),
        sa.Column("window_expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("locked_until", sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint("subject_key"),
    )


def downgrade():
    op.drop_table("login_lockout_buckets")
    op.drop_table("auth_rate_limit_buckets")
