from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.job_description import JobDescription
from app.models.job_required_skill import JobRequiredSkill
from app.models.resume import Resume
from app.models.resume_skill import ResumeSkill
from app.models.resume_version import ResumeVersion
from app.models.skill import Skill
from app.services.ats_matcher import (
    ATSAnalysisResult,
    calculate_ats_score,
)


class ATSServiceError(Exception):
    """Base exception for ATS service errors."""


class ResumeNotFoundError(ATSServiceError):
    """Raised when a resume is unavailable to the current user."""


class JobDescriptionNotFoundError(ATSServiceError):
    """Raised when a JD is unavailable to the current user."""


def analyze_resume_against_job(
    db: Session,
    *,
    user_id: int,
    resume_id: int,
    job_description_id: int,
) -> tuple[
    Resume,
    ResumeVersion,
    JobDescription,
    ATSAnalysisResult,
]:
    """
    Analyze a user's current resume version against one of the
    user's job descriptions.

    Both resources are explicitly scoped to user_id to prevent
    cross-user data access.
    """

    resume = db.scalar(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == user_id,
        )
    )

    if resume is None:
        raise ResumeNotFoundError(
            "Resume not found.",
        )

    if resume.current_version_id is None:
        raise ResumeNotFoundError(
            "Resume has no processed version.",
        )

    version = db.scalar(
        select(ResumeVersion).where(
            ResumeVersion.id == resume.current_version_id,
            ResumeVersion.resume_id == resume.id,
        )
    )

    if version is None:
        raise ResumeNotFoundError(
            "Resume version not found.",
        )

    job_description = db.scalar(
        select(JobDescription).where(
            JobDescription.id == job_description_id,
            JobDescription.user_id == user_id,
        )
    )

    if job_description is None:
        raise JobDescriptionNotFoundError(
            "Job description not found.",
        )

    requirement_statement = (
        select(JobRequiredSkill, Skill)
        .join(
            Skill,
            Skill.id == JobRequiredSkill.skill_id,
        )
        .where(
            JobRequiredSkill.job_description_id
            == job_description.id,
            Skill.is_active.is_(True),
        )
        .order_by(
            JobRequiredSkill.is_required.desc(),
            JobRequiredSkill.importance_weight.desc(),
            Skill.name.asc(),
        )
    )

    requirement_rows = db.execute(
        requirement_statement,
    ).all()

    requirements: list[JobRequiredSkill] = []

    for requirement, skill in requirement_rows:
        requirement.skill = skill
        requirements.append(requirement)

    resume_skill_statement = (
        select(ResumeSkill)
        .join(
            Skill,
            Skill.id == ResumeSkill.skill_id,
        )
        .where(
            ResumeSkill.resume_version_id == version.id,
            Skill.is_active.is_(True),
        )
        .order_by(
            ResumeSkill.confidence.desc(),
            ResumeSkill.id.asc(),
        )
    )

    resume_skills = list(
        db.scalars(
            resume_skill_statement,
        ).all()
    )

    result = calculate_ats_score(
        job_requirements=requirements,
        resume_skills=resume_skills,
    )

    return (
        resume,
        version,
        job_description,
        result,
    )