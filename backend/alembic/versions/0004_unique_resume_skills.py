"""Enforce unique resume skills.

Revision ID: 0004_unique_resume_skills
Revises: 0003_add_placement_core_models
"""

from typing import Sequence, Union

from alembic import op


revision: str = "0004_unique_resume_skills"

down_revision: Union[
    str,
    Sequence[str],
    None,
] = "0003_add_placement_core_models"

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
    op.create_unique_constraint(
        "uq_resume_skills_version_skill",
        "resume_skills",
        ["resume_version_id", "skill_id"],
    )


def downgrade() -> None:
    op.drop_constraint(
        "uq_resume_skills_version_skill",
        "resume_skills",
        type_="unique",
    )