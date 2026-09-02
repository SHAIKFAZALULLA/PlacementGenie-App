from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.schemas.ats import (
    ATSAnalysisRequest,
    ATSAnalysisResponse,
    ATSMatchResponse,
)
from app.services.ats_service import (
    JobDescriptionNotFoundError,
    ResumeNotFoundError,
    analyze_resume_against_job,
)


router = APIRouter(
    prefix="/ats",
    tags=["ATS"],
)


@router.post(
    "/analyze",
    response_model=ATSAnalysisResponse,
)
def analyze_ats(
    payload: ATSAnalysisRequest,
    current_user: CurrentUser,
    db: Annotated[
        Session,
        Depends(get_db),
    ],
) -> ATSAnalysisResponse:
    """
    Analyze the authenticated user's resume against one of
    the authenticated user's job descriptions.

    The score is deterministic and based on actual extracted
    resume skills and actual job requirements.
    """

    try:
        (
            resume,
            version,
            job_description,
            result,
        ) = analyze_resume_against_job(
            db=db,
            user_id=current_user.id,
            resume_id=payload.resume_id,
            job_description_id=payload.job_description_id,
        )

    except ResumeNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc

    except JobDescriptionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc

    return ATSAnalysisResponse(
        resume_id=resume.id,
        resume_version_id=version.id,
        job_description_id=job_description.id,
        score=result.score,
        matched_required_count=(
            result.matched_required_count
        ),
        total_required_count=(
            result.total_required_count
        ),
        matched_preferred_count=(
            result.matched_preferred_count
        ),
        total_preferred_count=(
            result.total_preferred_count
        ),
        matched_count=result.matched_count,
        total_count=result.total_count,
        missing_required_skills=(
            result.missing_required_skills
        ),
        missing_preferred_skills=(
            result.missing_preferred_skills
        ),
        matches=[
            ATSMatchResponse(
                skill_id=match.skill_id,
                skill_name=match.skill_name,
                normalized_name=match.normalized_name,
                is_required=match.is_required,
                importance_weight=(
                    match.importance_weight
                ),
                matched=match.matched,
                confidence=match.confidence,
                evidence_text=match.evidence_text,
                evidence_source=(
                    match.evidence_source
                ),
            )
            for match in result.matches
        ],
    )