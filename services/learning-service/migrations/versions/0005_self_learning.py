"""Persist personal study materials, tests, and submissions."""

import sqlalchemy as sa
from alembic import op

revision = "0005_self_learning"
down_revision = "0004_learning_file_lifecycle"
branch_labels = depends_on = None


def upgrade():
    op.create_table(
        "self_learning_subjects",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("code", sa.String(length=50), nullable=True),
        sa.Column("department", sa.String(length=150), nullable=False),
        sa.Column("description", sa.Text(), nullable=True),
        sa.Column("color_hex", sa.String(length=16), nullable=False),
        sa.Column("icon_name", sa.String(length=50), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("student_id", "name", name="uq_self_learning_student_subject"),
    )
    op.create_index(
        op.f("ix_self_learning_subjects_created_at"),
        "self_learning_subjects",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        "ix_self_learning_subjects_student", "self_learning_subjects", ["student_id"], unique=False
    )
    op.create_index(
        op.f("ix_self_learning_subjects_student_id"),
        "self_learning_subjects",
        ["student_id"],
        unique=False,
    )
    op.create_table(
        "self_learning_materials",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("subject_id", sa.Uuid(), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("file_name", sa.String(length=255), nullable=False),
        sa.Column("file_type", sa.String(length=50), nullable=False),
        sa.Column("mime_type", sa.String(length=255), nullable=False),
        sa.Column("file_size_bytes", sa.BigInteger(), nullable=False),
        sa.Column("file_hash", sa.String(length=64), nullable=False),
        sa.Column("storage_path", sa.String(length=500), nullable=True),
        sa.Column("extracted_topics", sa.JSON(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["subject_id"], ["self_learning_subjects.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        op.f("ix_self_learning_materials_created_at"),
        "self_learning_materials",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        "ix_self_learning_materials_hash",
        "self_learning_materials",
        ["student_id", "file_hash"],
        unique=False,
    )
    op.create_index(
        "ix_self_learning_materials_student",
        "self_learning_materials",
        ["student_id"],
        unique=False,
    )
    op.create_index(
        "ix_self_learning_materials_subject",
        "self_learning_materials",
        ["subject_id"],
        unique=False,
    )
    op.create_table(
        "self_learning_tests",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("subject_id", sa.Uuid(), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("difficulty", sa.String(length=30), nullable=False),
        sa.Column("target_topics", sa.JSON(), nullable=False),
        sa.Column("total_questions", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=30), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["subject_id"], ["self_learning_subjects.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        op.f("ix_self_learning_tests_created_at"),
        "self_learning_tests",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        "ix_self_learning_tests_student", "self_learning_tests", ["student_id"], unique=False
    )
    op.create_index(
        "ix_self_learning_tests_subject", "self_learning_tests", ["subject_id"], unique=False
    )
    op.create_table(
        "self_learning_chunks",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("material_id", sa.Uuid(), nullable=False),
        sa.Column("subject_id", sa.Uuid(), nullable=False),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("chunk_index", sa.Integer(), nullable=False),
        sa.Column("topic_tag", sa.String(length=255), nullable=True),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("embedding", sa.JSON(), nullable=True),
        sa.Column("metadata_json", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(
            ["material_id"], ["self_learning_materials.id"], ondelete="CASCADE"
        ),
        sa.ForeignKeyConstraint(["subject_id"], ["self_learning_subjects.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_self_learning_chunks_lookup",
        "self_learning_chunks",
        ["student_id", "subject_id"],
        unique=False,
    )
    op.create_index(
        "ix_self_learning_chunks_material", "self_learning_chunks", ["material_id"], unique=False
    )
    op.create_table(
        "self_learning_questions",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("test_id", sa.Uuid(), nullable=False),
        sa.Column("question_number", sa.Integer(), nullable=False),
        sa.Column("question_text", sa.Text(), nullable=False),
        sa.Column("options", sa.JSON(), nullable=False),
        sa.Column("correct_option", sa.String(length=10), nullable=False),
        sa.Column("explanation", sa.Text(), nullable=False),
        sa.Column("bloom_level", sa.String(length=50), nullable=False),
        sa.Column("difficulty", sa.String(length=30), nullable=False),
        sa.Column("is_quantitative", sa.Boolean(), nullable=False),
        sa.Column("formula_latex", sa.Text(), nullable=True),
        sa.Column("step_by_step_solution", sa.JSON(), nullable=False),
        sa.Column("topic_tag", sa.String(length=255), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["test_id"], ["self_learning_tests.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_self_learning_questions_test", "self_learning_questions", ["test_id"], unique=False
    )
    op.create_table(
        "self_learning_test_submissions",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("test_id", sa.Uuid(), nullable=False),
        sa.Column("student_id", sa.Uuid(), nullable=False),
        sa.Column("subject_id", sa.Uuid(), nullable=False),
        sa.Column("score", sa.Integer(), nullable=False),
        sa.Column("total_questions", sa.Integer(), nullable=False),
        sa.Column("percentage", sa.Float(), nullable=False),
        sa.Column("passed", sa.Boolean(), nullable=False),
        sa.Column("answers", sa.JSON(), nullable=False),
        sa.Column("detailed_results", sa.JSON(), nullable=False),
        sa.Column("topic_breakdown", sa.JSON(), nullable=False),
        sa.Column("time_taken_seconds", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["subject_id"], ["self_learning_subjects.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["test_id"], ["self_learning_tests.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_self_learning_submissions_student",
        "self_learning_test_submissions",
        ["student_id"],
        unique=False,
    )
    op.create_index(
        "ix_self_learning_submissions_subject",
        "self_learning_test_submissions",
        ["subject_id"],
        unique=False,
    )
    op.create_index(
        "ix_self_learning_submissions_test",
        "self_learning_test_submissions",
        ["test_id"],
        unique=False,
    )
    op.create_index(
        op.f("ix_self_learning_test_submissions_created_at"),
        "self_learning_test_submissions",
        ["created_at"],
        unique=False,
    )


def downgrade():
    op.drop_table("self_learning_test_submissions")
    op.drop_table("self_learning_questions")
    op.drop_table("self_learning_chunks")
    op.drop_table("self_learning_tests")
    op.drop_table("self_learning_materials")
    op.drop_table("self_learning_subjects")
