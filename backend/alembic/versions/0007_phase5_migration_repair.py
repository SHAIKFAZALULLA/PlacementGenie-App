"""Repair and merge the Phase-5 Alembic branches.

Revision ID: 0007_phase5_migration_repair
Revises: 0006_seed_canonical_skill_catalog, ca1ca76b617d
Create Date: 2026-08-26
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0007_phase5_migration_repair"
down_revision: Union[str, Sequence[str], None] = (
    "0006_seed_canonical_skill_catalog",
    "ca1ca76b617d",
)
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


_CONSTRAINT_NAME = "uq_resume_skills_version_skill"


def upgrade() -> None:
    """Restore the intended uniqueness invariant and merge the branches."""
    op.execute(
        sa.text(
            f"""
            DO $$
            BEGIN
                IF NOT EXISTS (
                    SELECT 1
                    FROM pg_constraint
                    WHERE conrelid = 'resume_skills'::regclass
                      AND conname = '{_CONSTRAINT_NAME}'
                ) THEN
                    ALTER TABLE resume_skills
                    ADD CONSTRAINT {_CONSTRAINT_NAME}
                    UNIQUE (resume_version_id, skill_id);
                END IF;
            END
            $$;
            """
        )
    )


def downgrade() -> None:
    """Leave the Phase-5 uniqueness invariant intact on branch downgrade."""
