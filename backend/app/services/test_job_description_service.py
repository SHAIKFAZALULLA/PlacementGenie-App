from unittest.mock import MagicMock

import pytest

from app.models.job_description import JobDescription
from app.services.job_description_service import (
    JobDescriptionNotFoundError,
    delete_job_description,
    get_job_description,
)


def test_get_job_description_requires_user_ownership() -> None:
    db = MagicMock()

    db.scalar.return_value = None

    result = get_job_description(
        db=db,
        user_id=1,
        job_description_id=100,
    )

    assert result is None

    db.scalar.assert_called_once()


def test_delete_job_description_rejects_missing_resource() -> None:
    db = MagicMock()

    db.scalar.return_value = None

    with pytest.raises(
        JobDescriptionNotFoundError,
        match="Job description not found.",
    ):
        delete_job_description(
            db=db,
            user_id=1,
            job_description_id=100,
        )


def test_delete_job_description_deletes_owned_resource() -> None:
    db = MagicMock()

    job_description = JobDescription(
        id=100,
        user_id=1,
        title="Backend Developer",
        raw_text="Python FastAPI PostgreSQL",
    )

    db.scalar.return_value = job_description

    delete_job_description(
        db=db,
        user_id=1,
        job_description_id=100,
    )

    db.delete.assert_called_once_with(
        job_description,
    )

    db.commit.assert_called_once()