from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.schemas.job_description import (
    JobDescriptionCreateRequest,
    JobDescriptionListItem,
    JobDescriptionResponse,
    JobRequiredSkillResponse,
)
from app.schemas.skill_gap import SkillGapAnalysis
from app.services.job_description_service import (
    JobDescriptionNotFoundError,
    create_job_description,
    delete_job_description,
    get_job_description,
    get_job_description_skills,
    list_job_descriptions,
)
from app.services.skill_gap_service import (
    analyze_resume_against_job,
)


router = APIRouter(
    prefix="/job-descriptions",
    tags=["Job Descriptions"],
)


@router.post(
    "",
    response_model=JobDescriptionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_job_description_route(
    payload: JobDescriptionCreateRequest,
    current_user: CurrentUser,
    db: Annotated[
        Session,
        Depends(get_db),
    ],
) -> JobDescriptionResponse:
    try:
        job_description = create_job_description(
            db=db,
            user_id=current_user.id,
            title=payload.title,
            company_name=payload.company_name,
            source_url=payload.source_url,
            raw_text=payload.raw_text,
        )

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    skill_rows = get_job_description_skills(
        db=db,
        user_id=current_user.id,
        job_description_id=job_description.id,
    )

    return JobDescriptionResponse(
        id=job_description.id,
        title=job_description.title,
        company_name=job_description.company_name,
        source_url=job_description.source_url,
        raw_text=job_description.raw_text,
        created_at=job_description.created_at,
        updated_at=job_description.updated_at,
        required_skills=[
            JobRequiredSkillResponse(
                id=requirement.id,
                skill_id=skill.id,
                skill_name=skill.name,
                normalized_name=skill.normalized_name,
                is_required=requirement.is_required,
                importance_weight=requirement.importance_weight,
                evidence_text=requirement.evidence_text,
            )
            for requirement, skill in skill_rows
        ],
    )


@router.get(
    "",
    response_model=list[JobDescriptionListItem],
)
def list_job_descriptions_route(
    current_user: CurrentUser,
    db: Annotated[
        Session,
        Depends(get_db),
    ],
) -> list[JobDescriptionListItem]:
    rows = list_job_descriptions(
        db=db,
        user_id=current_user.id,
    )

    return [
        JobDescriptionListItem(
            id=job_description.id,
            title=job_description.title,
            company_name=job_description.company_name,
            source_url=job_description.source_url,
            created_at=job_description.created_at,
            updated_at=job_description.updated_at,
            required_skill_count=required_skill_count,
        )
        for job_description, required_skill_count in rows
    ]


@router.get(
    "/{job_description_id}/resumes/{resume_id}/skill-gaps",
    response_model=SkillGapAnalysis,
)
def analyze_skill_gaps_route(
    job_description_id: int,
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[
        Session,
        Depends(get_db),
    ],
) -> SkillGapAnalysis:
    try:
        return analyze_resume_against_job(
            db=db,
            user_id=current_user.id,
            resume_id=resume_id,
            job_description_id=job_description_id,
        )

    except ValueError as exc:
        detail = str(exc)

        if detail in {
            "Resume not found.",
            "Job description not found.",
            "Resume current version was not found.",
        }:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=detail,
            ) from exc

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail,
        ) from exc


@router.get(
    "/{job_description_id}",
    response_model=JobDescriptionResponse,
)
def get_job_description_route(
    job_description_id: int,
    current_user: CurrentUser,
    db: Annotated[
        Session,
        Depends(get_db),
    ],
) -> JobDescriptionResponse:
    job_description = get_job_description(
        db=db,
        user_id=current_user.id,
        job_description_id=job_description_id,
    )

    if job_description is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job description not found.",
        )

    skill_rows = get_job_description_skills(
        db=db,
        user_id=current_user.id,
        job_description_id=job_description.id,
    )

    return JobDescriptionResponse(
        id=job_description.id,
        title=job_description.title,
        company_name=job_description.company_name,
        source_url=job_description.source_url,
        raw_text=job_description.raw_text,
        created_at=job_description.created_at,
        updated_at=job_description.updated_at,
        required_skills=[
            JobRequiredSkillResponse(
                id=requirement.id,
                skill_id=skill.id,
                skill_name=skill.name,
                normalized_name=skill.normalized_name,
                is_required=requirement.is_required,
                importance_weight=requirement.importance_weight,
                evidence_text=requirement.evidence_text,
            )
            for requirement, skill in skill_rows
        ],
    )


@router.delete(
    "/{job_description_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_job_description_route(
    job_description_id: int,
    current_user: CurrentUser,
    db: Annotated[
        Session,
        Depends(get_db),
    ],
) -> None:
    try:
        delete_job_description(
            db=db,
            user_id=current_user.id,
            job_description_id=job_description_id,
        )

    except JobDescriptionNotFoundError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc