from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProfileResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int
    user_id: int

    headline: str | None
    phone: str | None
    location: str | None

    college: str | None
    degree: str | None
    specialization: str | None
    graduation_year: int | None

    bio: str | None

    github_url: str | None
    linkedin_url: str | None
    portfolio_url: str | None

    created_at: datetime
    updated_at: datetime

class ProfileUpdateRequest(BaseModel):
    headline: str | None = None
    phone: str | None = None
    location: str | None = None
    college: str | None = None
    degree: str | None = None
    specialization: str | None = None
    graduation_year: int | None = None
    bio: str | None = None
    github_url: str | None = None
    linkedin_url: str | None = None
    portfolio_url: str | None = None
