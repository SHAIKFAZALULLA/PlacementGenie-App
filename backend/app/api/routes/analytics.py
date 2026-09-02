from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.models.resume import Resume
from app.models.resume_skill import ResumeSkill
from app.models.resume_version import ResumeVersion
from app.models.skill import Skill
from app.schemas.analytics import DashboardAnalytics, ResumeAnalytics, ResumeProgressResponse
from app.services.analytics import build_resume_analytics

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/resume/{resume_id}", response_model=ResumeAnalytics)
def resume_analytics(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> ResumeAnalytics:
    resume = db.scalar(select(Resume).where(Resume.id == resume_id, Resume.user_id == current_user.id))
    if resume is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    if resume.current_version_id is None:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Resume has no current version.")
    version = db.scalar(select(ResumeVersion).where(ResumeVersion.id == resume.current_version_id, ResumeVersion.resume_id == resume.id))
    if version is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume version not found.")
    rows = db.execute(
        select(Skill.name, ResumeSkill.confidence)
        .join(Skill, Skill.id == ResumeSkill.skill_id)
        .where(ResumeSkill.resume_version_id == version.id, Skill.is_active.is_(True))
    ).all()
    return build_resume_analytics(
        resume_id=resume.id,
        resume_version_id=version.id,
        skills=[(name, confidence) for name, confidence in rows],
    )


@router.get("/resume/{resume_id}/history", response_model=ResumeProgressResponse)
def resume_progress_history(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
):
    resume = db.scalar(select(Resume).where(Resume.id == resume_id, Resume.user_id == current_user.id))
    if resume is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    versions = db.scalars(
        select(ResumeVersion).where(ResumeVersion.resume_id == resume.id).order_by(ResumeVersion.version_number.asc())
    ).all()
    from app.services.analytics import build_progress_point
    points = []
    for version in versions:
        rows = db.execute(
            select(Skill.name, ResumeSkill.confidence)
            .join(Skill, Skill.id == ResumeSkill.skill_id)
            .where(ResumeSkill.resume_version_id == version.id, Skill.is_active.is_(True))
        ).all()
        points.append(build_progress_point(
            resume_version_id=version.id,
            version_number=version.version_number,
            created_at=version.created_at,
            extraction_status=version.extraction_status,
            skills=[(name, confidence) for name, confidence in rows],
        ))
    return ResumeProgressResponse(resume_id=resume.id, points=points)


@router.get("/dashboard/{resume_id}", response_model=DashboardAnalytics)
def dashboard_analytics(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
):
    resume = db.scalar(select(Resume).where(Resume.id == resume_id, Resume.user_id == current_user.id))
    if resume is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume not found.")
    if resume.current_version_id is None:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="Resume has no current version.")
    version = db.scalar(select(ResumeVersion).where(ResumeVersion.id == resume.current_version_id, ResumeVersion.resume_id == resume.id))
    if version is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Resume version not found.")
    rows = db.execute(
        select(Skill.name, ResumeSkill.confidence)
        .join(Skill, Skill.id == ResumeSkill.skill_id)
        .where(ResumeSkill.resume_version_id == version.id, Skill.is_active.is_(True))
    ).all()
    from app.services.analytics import build_dashboard_analytics
    resume_analytics = build_resume_analytics(
        resume_id=resume.id,
        resume_version_id=version.id,
        skills=[(name, confidence) for name, confidence in rows],
    )
    return build_dashboard_analytics(resume=resume_analytics)
