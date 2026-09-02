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
from app.schemas.career import CareerRecommendationResponse
from app.services.career_recommendation import recommend_careers

router = APIRouter(prefix="/career", tags=["Career Recommendation"])


@router.get("/recommendations", response_model=CareerRecommendationResponse)
def career_recommendations(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> CareerRecommendationResponse:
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
    recommendations = recommend_careers([(name, confidence) for name, confidence in rows])
    return CareerRecommendationResponse(
        resume_id=resume.id,
        resume_version_id=version.id,
        recommendations=recommendations,
    )
