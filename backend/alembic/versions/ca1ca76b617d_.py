"""Compatibility revision for an accidental Phase-5 branch.

This revision originally dropped the unique resume-skill constraint. That was
an unintended schema change and created a second Alembic head alongside the
canonical skill-catalog migration.

The revision is retained for migration-history compatibility, but is now a
no-op. Revision 0007 repairs/merges the branch and restores the intended
constraint when necessary.
"""

from typing import Sequence, Union

from alembic import op


revision: str = "ca1ca76b617d"
down_revision: Union[str, Sequence[str], None] = "0005_structured_resume_data"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Keep the historical branch side-effect free."""


def downgrade() -> None:
    """No-op for compatibility with the corrected migration history."""
