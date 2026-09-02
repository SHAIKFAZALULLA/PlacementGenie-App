"""Add updated_at to users.

Revision ID: 0002_add_user_updated_at
Revises: 0001_initial
Create Date: 2026-08-15
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0002_add_user_updated_at"

down_revision: Union[
    str,
    Sequence[str],
    None,
] = "0001_initial"

branch_labels: Union[
    str,
    Sequence[str],
    None,
] = None

depends_on: Union[
    str,
    Sequence[str],
    None,
] = None


def upgrade() -> None:
    op.add_column(
        "users",
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.text("now()"),
        ),
    )


def downgrade() -> None:
    op.drop_column(
        "users",
        "updated_at",
    )