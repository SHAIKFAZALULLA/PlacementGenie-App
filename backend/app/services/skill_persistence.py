from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.resume_skill import ResumeSkill
from app.models.skill import Skill
from app.services.skill_extractor import (
    ExtractedSkill,
)


def get_or_create_skill(
    db: Session,
    extracted_skill: ExtractedSkill,
) -> Skill:
    normalized_name = (
        extracted_skill.canonical_name
        .strip()
        .lower()
    )

    skill = db.scalar(
        select(Skill).where(
            Skill.normalized_name
            == normalized_name
        )
    )

    if skill is not None:
        return skill

    skill = Skill(
        name=extracted_skill.canonical_name,
        normalized_name=normalized_name,
        category=extracted_skill.category,
        is_active=True,
    )

    db.add(skill)
    db.flush()

    return skill


def persist_resume_skills(
    db: Session,
    resume_version_id: int,
    extracted_skills: list[ExtractedSkill],
) -> list[ResumeSkill]:
    persisted: list[ResumeSkill] = []

    for extracted_skill in extracted_skills:
        skill = get_or_create_skill(
            db,
            extracted_skill,
        )

        existing = db.scalar(
            select(ResumeSkill).where(
                ResumeSkill.resume_version_id
                == resume_version_id,
                ResumeSkill.skill_id
                == skill.id,
            )
        )

        if existing is not None:
            existing.evidence_text = (
                extracted_skill.evidence_text
            )

            existing.evidence_source = (
                extracted_skill.evidence_source
            )

            existing.confidence = (
                extracted_skill.confidence
            )

            persisted.append(existing)

            continue

        resume_skill = ResumeSkill(
            resume_version_id=resume_version_id,
            skill_id=skill.id,
            evidence_text=(
                extracted_skill.evidence_text
            ),
            evidence_source=(
                extracted_skill.evidence_source
            ),
            confidence=(
                extracted_skill.confidence
            ),
        )

        db.add(resume_skill)
        persisted.append(resume_skill)

    db.flush()

    return persisted