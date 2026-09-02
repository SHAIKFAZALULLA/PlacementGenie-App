"""Add PlacementGenie core data models.

Revision ID: 0003_add_placement_core_models
Revises: 0002_add_user_updated_at
Create Date: 2026-08-24
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0003_add_placement_core_models"

down_revision: Union[
    str,
    Sequence[str],
    None,
] = "0002_add_user_updated_at"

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
    # ---------------------------------------------------------
    # 1. Profiles
    # ---------------------------------------------------------
    op.create_table(
        "profiles",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "headline",
            sa.String(length=200),
            nullable=True,
        ),
        sa.Column(
            "phone",
            sa.String(length=30),
            nullable=True,
        ),
        sa.Column(
            "location",
            sa.String(length=150),
            nullable=True,
        ),
        sa.Column(
            "college",
            sa.String(length=200),
            nullable=True,
        ),
        sa.Column(
            "degree",
            sa.String(length=150),
            nullable=True,
        ),
        sa.Column(
            "specialization",
            sa.String(length=150),
            nullable=True,
        ),
        sa.Column(
            "graduation_year",
            sa.Integer(),
            nullable=True,
        ),
        sa.Column(
            "bio",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "github_url",
            sa.String(length=500),
            nullable=True,
        ),
        sa.Column(
            "linkedin_url",
            sa.String(length=500),
            nullable=True,
        ),
        sa.Column(
            "portfolio_url",
            sa.String(length=500),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("user_id"),
    )

    op.create_index(
        "ix_profiles_user_id",
        "profiles",
        ["user_id"],
        unique=True,
    )

    # ---------------------------------------------------------
    # 2. Skills
    # ---------------------------------------------------------
    op.create_table(
        "skills",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "name",
            sa.String(length=100),
            nullable=False,
        ),
        sa.Column(
            "normalized_name",
            sa.String(length=100),
            nullable=False,
        ),
        sa.Column(
            "category",
            sa.String(length=50),
            nullable=False,
            server_default="technical",
        ),
        sa.Column(
            "is_active",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true(),
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("name"),
        sa.UniqueConstraint("normalized_name"),
    )

    op.create_index(
        "ix_skills_name",
        "skills",
        ["name"],
        unique=True,
    )

    op.create_index(
        "ix_skills_normalized_name",
        "skills",
        ["normalized_name"],
        unique=True,
    )

    # ---------------------------------------------------------
    # 3. Resumes
    #
    # IMPORTANT:
    # current_version_id is intentionally NOT created yet.
    # resume_versions does not exist yet.
    # ---------------------------------------------------------
    op.create_table(
        "resumes",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "title",
            sa.String(length=200),
            nullable=False,
        ),
        sa.Column(
            "original_filename",
            sa.String(length=255),
            nullable=False,
        ),
        sa.Column(
            "file_type",
            sa.String(length=20),
            nullable=False,
        ),
        sa.Column(
            "storage_path",
            sa.String(length=1000),
            nullable=True,
        ),
        sa.Column(
            "current_version_id",
            sa.Integer(),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_resumes_user_id",
        "resumes",
        ["user_id"],
        unique=False,
    )

    # ---------------------------------------------------------
    # 4. Resume versions
    # ---------------------------------------------------------
    op.create_table(
        "resume_versions",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "resume_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "version_number",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "extracted_text",
            sa.Text(),
            nullable=False,
        ),
        sa.Column(
            "extraction_status",
            sa.String(length=30),
            nullable=False,
            server_default="pending",
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["resume_id"],
            ["resumes.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_resume_versions_resume_id",
        "resume_versions",
        ["resume_id"],
        unique=False,
    )

    # ---------------------------------------------------------
    # 5. Now that resume_versions exists,
    #    add the current_version relationship.
    # ---------------------------------------------------------
    op.create_foreign_key(
        "fk_resumes_current_version_id",
        "resumes",
        "resume_versions",
        ["current_version_id"],
        ["id"],
        ondelete="SET NULL",
    )

    # ---------------------------------------------------------
    # 6. Resume skills
    # ---------------------------------------------------------
    op.create_table(
        "resume_skills",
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
            "skill_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "evidence_text",
            sa.String(length=500),
            nullable=True,
        ),
        sa.Column(
            "evidence_source",
            sa.String(length=50),
            nullable=False,
            server_default="resume",
        ),
        sa.Column(
            "confidence",
            sa.Integer(),
            nullable=False,
            server_default="100",
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["resume_version_id"],
            ["resume_versions.id"],
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["skill_id"],
            ["skills.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_resume_skills_resume_version_id",
        "resume_skills",
        ["resume_version_id"],
        unique=False,
    )

    op.create_index(
        "ix_resume_skills_skill_id",
        "resume_skills",
        ["skill_id"],
        unique=False,
    )

    # ---------------------------------------------------------
    # 7. Job descriptions
    # ---------------------------------------------------------
    op.create_table(
        "job_descriptions",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "title",
            sa.String(length=200),
            nullable=False,
        ),
        sa.Column(
            "company_name",
            sa.String(length=200),
            nullable=True,
        ),
        sa.Column(
            "source_url",
            sa.String(length=1000),
            nullable=True,
        ),
        sa.Column(
            "raw_text",
            sa.Text(),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_job_descriptions_user_id",
        "job_descriptions",
        ["user_id"],
        unique=False,
    )

    # ---------------------------------------------------------
    # 8. Job required skills
    # ---------------------------------------------------------
    op.create_table(
        "job_required_skills",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "job_description_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "skill_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "is_required",
            sa.Boolean(),
            nullable=False,
            server_default=sa.true(),
        ),
        sa.Column(
            "importance_weight",
            sa.Integer(),
            nullable=False,
            server_default="1",
        ),
        sa.Column(
            "evidence_text",
            sa.String(length=500),
            nullable=True,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["job_description_id"],
            ["job_descriptions.id"],
            ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["skill_id"],
            ["skills.id"],
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        "ix_job_required_skills_job_description_id",
        "job_required_skills",
        ["job_description_id"],
        unique=False,
    )

    op.create_index(
        "ix_job_required_skills_skill_id",
        "job_required_skills",
        ["skill_id"],
        unique=False,
    )


def downgrade() -> None:
    # Remove dependent tables first.
    op.drop_index(
        "ix_job_required_skills_skill_id",
        table_name="job_required_skills",
    )

    op.drop_index(
        "ix_job_required_skills_job_description_id",
        table_name="job_required_skills",
    )

    op.drop_table("job_required_skills")

    op.drop_index(
        "ix_job_descriptions_user_id",
        table_name="job_descriptions",
    )

    op.drop_table("job_descriptions")

    op.drop_index(
        "ix_resume_skills_skill_id",
        table_name="resume_skills",
    )

    op.drop_index(
        "ix_resume_skills_resume_version_id",
        table_name="resume_skills",
    )

    op.drop_table("resume_skills")

    op.drop_constraint(
        "fk_resumes_current_version_id",
        "resumes",
        type_="foreignkey",
    )

    op.drop_index(
        "ix_resume_versions_resume_id",
        table_name="resume_versions",
    )

    op.drop_table("resume_versions")

    op.drop_index(
        "ix_resumes_user_id",
        table_name="resumes",
    )

    op.drop_table("resumes")

    op.drop_index(
        "ix_skills_normalized_name",
        table_name="skills",
    )

    op.drop_index(
        "ix_skills_name",
        table_name="skills",
    )

    op.drop_table("skills")

    op.drop_index(
        "ix_profiles_user_id",
        table_name="profiles",
    )

    op.drop_table("profiles")