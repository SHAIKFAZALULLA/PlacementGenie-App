from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.profile import Profile
from app.services.resume_profile_extractor import ExtractedProfile


def get_or_create_profile(
    db: Session,
    user_id: int,
) -> Profile:
    profile = db.scalar(
        select(Profile).where(
            Profile.user_id == user_id,
        )
    )

    if profile is not None:
        return profile

    profile = Profile(
        user_id=user_id,
    )

    db.add(profile)
    db.flush()

    return profile


def update_profile_from_extraction(
    db: Session,
    user_id: int,
    extracted: ExtractedProfile,
) -> Profile:
    profile = get_or_create_profile(
        db=db,
        user_id=user_id,
    )

    # Only update fields for which the extractor
    # has reliable information.
    #
    # Existing user data is never replaced with None.

    if extracted.full_name:
        profile.headline = (
            profile.headline
            or extracted.full_name
        )

    if extracted.phone:
        profile.phone = extracted.phone

    if extracted.location:
        profile.location = extracted.location

    if extracted.college:
        profile.college = extracted.college

    if extracted.degree:
        profile.degree = extracted.degree

    if extracted.specialization:
        profile.specialization = (
            extracted.specialization
        )

    if extracted.graduation_year:
        profile.graduation_year = (
            extracted.graduation_year
        )

    if extracted.linkedin_url:
        profile.linkedin_url = (
            extracted.linkedin_url
        )

    if extracted.github_url:
        profile.github_url = (
            extracted.github_url
        )

    if extracted.portfolio_url:
        profile.portfolio_url = (
            extracted.portfolio_url
        )

    if extracted.bio:
        profile.bio = extracted.bio

    db.add(profile)
    db.flush()

    return profile