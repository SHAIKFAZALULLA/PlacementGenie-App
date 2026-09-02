from __future__ import annotations

import json

from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.models.resume_education import ResumeEducation
from app.models.resume_experience import ResumeExperience
from app.models.resume_project import ResumeProject
from app.services.structured_resume_extractor import StructuredResume


def persist_structured_resume(
    db: Session,
    resume_version_id: int,
    structured: StructuredResume,
) -> None:
    """Persist structured extraction for one immutable resume version.

    Existing rows for the same version are removed first so the operation
    is safe to retry. The caller controls the surrounding transaction.
    """

    db.execute(
        delete(ResumeEducation).where(
            ResumeEducation.resume_version_id == resume_version_id
        )
    )
    db.execute(
        delete(ResumeExperience).where(
            ResumeExperience.resume_version_id == resume_version_id
        )
    )
    db.execute(
        delete(ResumeProject).where(
            ResumeProject.resume_version_id == resume_version_id
        )
    )

    for item in structured.education:
        db.add(
            ResumeEducation(
                resume_version_id=resume_version_id,
                institution=item.institution,
                degree=item.degree,
                field_of_study=item.field_of_study,
                start_year=item.start_year,
                end_year=item.end_year,
                grade=item.grade,
                description=item.description,
                evidence_text=item.evidence_text,
            )
        )

    for item in structured.experience:
        db.add(
            ResumeExperience(
                resume_version_id=resume_version_id,
                company=item.company,
                role=item.role,
                location=item.location,
                start_date=item.start_date,
                end_date=item.end_date,
                description=item.description,
                evidence_text=item.evidence_text,
            )
        )

    for item in structured.projects:
        db.add(
            ResumeProject(
                resume_version_id=resume_version_id,
                name=item.name,
                description=item.description,
                technologies=json.dumps(item.technologies),
                project_url=item.project_url,
                start_date=item.start_date,
                end_date=item.end_date,
                evidence_text=item.evidence_text,
            )
        )

    db.flush()
