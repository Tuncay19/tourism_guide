"""email tesdiqleme sahələri elave edilir

Revision ID: 0002_email_verification
Revises: 0001_init
Create Date: 2026-09-27

"""
from alembic import op
import sqlalchemy as sa

revision = "0002_email_verification"
down_revision = "0001_init"
branch_labels = None
depends_on = None


def _existing_columns() -> set:
    inspector = sa.inspect(op.get_bind())
    return {col["name"] for col in inspector.get_columns("users")}


def upgrade() -> None:
    # 0001_init cədvəlləri hazırkı models.py-dan yaradır, ona görə təzə bazada
    # bu sütunlar artıq mövcud ola bilər. Yalnız çatışmayanı əlavə edirik.
    existing = _existing_columns()
    if "verification_code" not in existing:
        op.add_column("users", sa.Column("verification_code", sa.String(), nullable=True))
    if "verification_code_expires_at" not in existing:
        op.add_column(
            "users",
            sa.Column("verification_code_expires_at", sa.DateTime(timezone=True), nullable=True),
        )


def downgrade() -> None:
    existing = _existing_columns()
    if "verification_code_expires_at" in existing:
        op.drop_column("users", "verification_code_expires_at")
    if "verification_code" in existing:
        op.drop_column("users", "verification_code")