from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.job_description import JobDescription
from app.models.job_required_skill import JobRequiredSkill
from app.models.resume import Resume
from app.models.resume_skill import ResumeSkill
from app.models.resume_version import ResumeVersion
from app.schemas.skill_gap import SkillGapAnalysis
from app.services.learning_roadmap import build_learning_roadmap
from app.services.skill_gap_analyzer import analyze_skill_gaps


def analyze_resume_against_job(
    db: Session,
    *,
    user_id: int,
    resume_id: int,
    job_description_id: int,
) -> SkillGapAnalysis:
    """
    Analyze one user's resume against one of their job descriptions.

    Both resources must belong to the authenticated user.

    Database access is handled here; the actual skill-gap calculation
    remains in the pure `analyze_skill_gaps()` function.
    """

    resume = db.scalar(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == user_id,
        )
    )

    if resume is None:
        raise ValueError("Resume not found.")

    job_description = db.scalar(
        select(JobDescription)
        .where(
            JobDescription.id == job_description_id,
            JobDescription.user_id == user_id,
        )
        .options(
            selectinload(
                JobDescription.required_skills,
            ).selectinload(
                JobRequiredSkill.skill,
            )
        )
    )

    if job_description is None:
        raise ValueError("Job description not found.")

    if resume.current_version_id is None:
        raise ValueError(
            "Resume does not have a current version."
        )

    resume_version = db.scalar(
        select(ResumeVersion).where(
            ResumeVersion.id == resume.current_version_id,
            ResumeVersion.resume_id == resume.id,
        )
    )

    if resume_version is None:
        raise ValueError(
            "Resume current version was not found."
        )

    resume_skills = db.scalars(
        select(ResumeSkill).where(
            ResumeSkill.resume_version_id == resume_version.id,
        )
    ).all()

    analysis = analyze_skill_gaps(
        job_requirements=list(job_description.required_skills),
        resume_skills=list(resume_skills),
    )

    analysis.learning_roadmap = build_learning_roadmap(analysis)
    return analysis