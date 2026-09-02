from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.models.profile import Profile
from app.models.resume import Resume
from app.models.resume_version import ResumeVersion
from app.schemas.profile import ProfileResponse, ProfileUpdateRequest
from app.services.profile_persistence import (
    update_profile_from_extraction,
)
from app.services.resume_profile_extractor import (
    extract_resume_profile,
)


router = APIRouter(
    prefix="/profile",
    tags=["Profile"],
)


@router.get(
    "",
    response_model=ProfileResponse,
)
def get_profile(
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> Profile:
    profile = db.scalar(
        select(Profile).where(
            Profile.user_id == current_user.id,
        )
    )

    if profile is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found.",
        )

    return profile




@router.patch(
    "",
    response_model=ProfileResponse,
)
def update_profile(
    payload: ProfileUpdateRequest,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> Profile:
    profile = db.scalar(
        select(Profile).where(Profile.user_id == current_user.id)
    )

    if profile is None:
        profile = Profile(user_id=current_user.id)
        db.add(profile)
        db.flush()

    values = payload.model_dump(exclude_unset=True)

    for field, value in values.items():
        if isinstance(value, str):
            value = value.strip() or None
        setattr(profile, field, value)

    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


@router.post(
    "/from-resume/{resume_id}",
    response_model=ProfileResponse,
)
def update_profile_from_resume(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> Profile:
    """
    Extract structured profile information from the
    current version of a user's resume and update
    the user's profile.

    Existing profile values are preserved when the
    current resume does not contain replacement data.
    """

    resume = db.scalar(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == current_user.id,
        )
    )

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found.",
        )

    if resume.current_version_id is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume has no current version.",
        )

    version = db.scalar(
        select(ResumeVersion).where(
            ResumeVersion.id
            == resume.current_version_id,
            ResumeVersion.resume_id
            == resume.id,
        )
    )

    if version is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume version not found.",
        )

    if not version.extracted_text.strip():
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Resume contains no extractable text.",
        )

    try:
        extracted = extract_resume_profile(
            version.extracted_text,
        )

        profile = update_profile_from_extraction(
            db=db,
            user_id=current_user.id,
            extracted=extracted,
        )

        db.commit()
        db.refresh(profile)

        return profile

    except Exception as exc:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=(
                "Unable to update the profile "
                "from the resume."
            ),
        ) from exc