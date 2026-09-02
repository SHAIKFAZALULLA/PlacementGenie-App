from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.schemas.skill_gap import SkillGapAnalysis
from app.services.skill_gap_service import analyze_resume_against_job

router = APIRouter(prefix="/skill-gaps", tags=["Skill Gap Detection"])


@router.post("/analyze", response_model=SkillGapAnalysis)
def analyze_skill_gap(
    resume_id: int,
    job_description_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> SkillGapAnalysis:
    try:
        return analyze_resume_against_job(
            db=db,
            user_id=current_user.id,
            resume_id=resume_id,
            job_description_id=job_description_id,
        )
    except ValueError as exc:
        message = str(exc)
        code = status.HTTP_404_NOT_FOUND if "not found" in message.lower() else status.HTTP_422_UNPROCESSABLE_ENTITY
        raise HTTPException(status_code=code, detail=message) from exc
