from __future__ import annotations

from sqlalchemy import delete, func, select
from sqlalchemy.orm import Session

from app.models.job_description import JobDescription
from app.models.job_required_skill import JobRequiredSkill
from app.models.skill import Skill
from app.services.job_description_parser import (
    parse_job_description,
)


class JobDescriptionNotFoundError(Exception):
    """Raised when a job description cannot be found."""


def create_job_description(
    db: Session,
    *,
    user_id: int,
    title: str,
    company_name: str | None,
    source_url: str | None,
    raw_text: str,
) -> JobDescription:
    """
    Create a job description and extract its canonical skill
    requirements from the active skill catalog.
    """

    cleaned_title = title.strip()
    cleaned_text = raw_text.strip()

    if not cleaned_title:
        raise ValueError(
            "Job description title cannot be empty.",
        )

    if not cleaned_text:
        raise ValueError(
            "Job description text cannot be empty.",
        )

    job_description = JobDescription(
        user_id=user_id,
        title=cleaned_title,
        company_name=(
            company_name.strip()
            if company_name
            else None
        ),
        source_url=(
            source_url.strip()
            if source_url
            else None
        ),
        raw_text=cleaned_text,
    )

    db.add(job_description)
    db.flush()

    parsed_requirements = parse_job_description(
        db=db,
        raw_text=cleaned_text,
    )

    for requirement in parsed_requirements:
        db.add(
            JobRequiredSkill(
                job_description_id=job_description.id,
                skill_id=requirement.skill.id,
                is_required=requirement.is_required,
                importance_weight=(
                    requirement.importance_weight
                ),
                evidence_text=requirement.evidence_text,
            )
        )

    db.commit()
    db.refresh(job_description)

    return job_description


def get_job_description(
    db: Session,
    *,
    user_id: int,
    job_description_id: int,
) -> JobDescription | None:
    """
    Return a job description only if it belongs to user_id.
    """

    return db.scalar(
        select(JobDescription).where(
            JobDescription.id == job_description_id,
            JobDescription.user_id == user_id,
        )
    )


def list_job_descriptions(
    db: Session,
    *,
    user_id: int,
) -> list[tuple[JobDescription, int]]:
    """
    Return the authenticated user's job descriptions and
    their extracted skill counts.
    """

    statement = (
        select(
            JobDescription,
            func.count(
                JobRequiredSkill.id
            ).label("required_skill_count"),
        )
        .outerjoin(
            JobRequiredSkill,
            JobRequiredSkill.job_description_id
            == JobDescription.id,
        )
        .where(
            JobDescription.user_id == user_id,
        )
        .group_by(
            JobDescription.id,
        )
        .order_by(
            JobDescription.created_at.desc(),
        )
    )

    rows = db.execute(statement).all()

    return [
        (
            job_description,
            int(required_skill_count),
        )
        for job_description, required_skill_count in rows
    ]


def get_job_description_skills(
    db: Session,
    *,
    user_id: int,
    job_description_id: int,
) -> list[
    tuple[
        JobRequiredSkill,
        Skill,
    ]
]:
    """
    Return the extracted canonical skills for a JD owned by
    the authenticated user.
    """

    job_description = get_job_description(
        db=db,
        user_id=user_id,
        job_description_id=job_description_id,
    )

    if job_description is None:
        raise JobDescriptionNotFoundError(
            "Job description not found.",
        )

    statement = (
        select(
            JobRequiredSkill,
            Skill,
        )
        .join(
            Skill,
            Skill.id == JobRequiredSkill.skill_id,
        )
        .where(
            JobRequiredSkill.job_description_id
            == job_description_id,
        )
        .order_by(
            JobRequiredSkill.is_required.desc(),
            JobRequiredSkill.importance_weight.desc(),
            Skill.normalized_name.asc(),
        )
    )

    return list(
        db.execute(statement).all()
    )


def delete_job_description(
    db: Session,
    *,
    user_id: int,
    job_description_id: int,
) -> None:
    """
    Delete a JD only when it belongs to the authenticated user.
    """

    job_description = get_job_description(
        db=db,
        user_id=user_id,
        job_description_id=job_description_id,
    )

    if job_description is None:
        raise JobDescriptionNotFoundError(
            "Job description not found.",
        )

    db.delete(job_description)
    db.commit()