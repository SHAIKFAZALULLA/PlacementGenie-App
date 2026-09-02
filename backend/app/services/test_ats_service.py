from unittest.mock import MagicMock

import pytest

from app.models.job_description import JobDescription
from app.models.job_required_skill import JobRequiredSkill
from app.models.resume import Resume
from app.models.resume_skill import ResumeSkill
from app.models.resume_version import ResumeVersion
from app.models.skill import Skill
from app.services.ats_service import (
    JobDescriptionNotFoundError,
    ResumeNotFoundError,
    analyze_resume_against_job,
)


def test_resume_not_owned_by_user_is_rejected() -> None:
    db = MagicMock()

    db.scalar.return_value = None

    with pytest.raises(
        ResumeNotFoundError,
        match="Resume not found.",
    ):
        analyze_resume_against_job(
            db=db,
            user_id=1,
            resume_id=100,
            job_description_id=200,
        )


def test_missing_job_description_is_rejected() -> None:
    db = MagicMock()

    resume = Resume(
        id=100,
        user_id=1,
        title="My Resume",
        original_filename="resume.pdf",
        file_type="pdf",
        current_version_id=500,
    )

    version = ResumeVersion(
        id=500,
        resume_id=100,
        version_number=1,
        extracted_text="Python developer.",
        extraction_status="completed",
    )

    db.scalar.side_effect = [
        resume,
        version,
        None,
    ]

    with pytest.raises(
        JobDescriptionNotFoundError,
        match="Job description not found.",
    ):
        analyze_resume_against_job(
            db=db,
            user_id=1,
            resume_id=100,
            job_description_id=200,
        )


def test_resume_without_current_version_is_rejected() -> None:
    db = MagicMock()

    resume = Resume(
        id=100,
        user_id=1,
        title="My Resume",
        original_filename="resume.pdf",
        file_type="pdf",
        current_version_id=None,
    )

    db.scalar.return_value = resume

    with pytest.raises(
        ResumeNotFoundError,
        match="Resume has no processed version.",
    ):
        analyze_resume_against_job(
            db=db,
            user_id=1,
            resume_id=100,
            job_description_id=200,
        )