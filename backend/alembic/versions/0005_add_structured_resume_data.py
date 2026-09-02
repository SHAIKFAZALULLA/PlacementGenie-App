"""Add structured resume education, experience and projects.

Revision ID: 0005_structured_resume_data
Revises: 0004_unique_resume_skills
Create Date: 2026-08-24
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0005_structured_resume_data"
down_revision: Union[str, Sequence[str], None] = (
    "0004_unique_resume_skills"
)
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "resume_education",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "resume_version_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "institution",
            sa.String(length=255),
            nullable=False,
        ),
        sa.Column(
            "degree",
            sa.String(length=150),
            nullable=True,
        ),
        sa.Column(
            "field_of_study",
            sa.String(length=200),
            nullable=True,
        ),
        sa.Column(
            "start_year",
            sa.Integer(),
            nullable=True,
        ),
        sa.Column(
            "end_year",
            sa.Integer(),
            nullable=True,
        ),
        sa.Column(
            "grade",
            sa.String(length=100),
            nullable=True,
        ),
        sa.Column(
            "description",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "evidence_text",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["resume_version_id"],
            ["resume_versions.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_resume_education_resume_version_id",
        "resume_education",
        ["resume_version_id"],
        unique=False,
    )

    op.create_table(
        "resume_experience",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "resume_version_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "company",
            sa.String(length=255),
            nullable=False,
        ),
        sa.Column(
            "role",
            sa.String(length=200),
            nullable=True,
        ),
        sa.Column(
            "location",
            sa.String(length=200),
            nullable=True,
        ),
        sa.Column(
            "start_date",
            sa.String(length=50),
            nullable=True,
        ),
        sa.Column(
            "end_date",
            sa.String(length=50),
            nullable=True,
        ),
        sa.Column(
            "description",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "evidence_text",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["resume_version_id"],
            ["resume_versions.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_resume_experience_resume_version_id",
        "resume_experience",
        ["resume_version_id"],
        unique=False,
    )

    op.create_table(
        "resume_projects",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "resume_version_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "name",
            sa.String(length=255),
            nullable=False,
        ),
        sa.Column(
            "description",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "technologies",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "project_url",
            sa.String(length=1000),
            nullable=True,
        ),
        sa.Column(
            "start_date",
            sa.String(length=50),
            nullable=True,
        ),
        sa.Column(
            "end_date",
            sa.String(length=50),
            nullable=True,
        ),
        sa.Column(
            "evidence_text",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["resume_version_id"],
            ["resume_versions.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_resume_projects_resume_version_id",
        "resume_projects",
        ["resume_version_id"],
        unique=False,
    )


def downgrade() -> None:
    op.drop_index(
        "ix_resume_projects_resume_version_id",
        table_name="resume_projects",
    )

    op.drop_table("resume_projects")

    op.drop_index(
        "ix_resume_experience_resume_version_id",
        table_name="resume_experience",
    )

    op.drop_table("resume_experience")

    op.drop_index(
        "ix_resume_education_resume_version_id",
        table_name="resume_education",
    )

    op.drop_table("resume_education")