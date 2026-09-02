from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class JobDescriptionCreateRequest(BaseModel):
    title: str = Field(
        min_length=1,
        max_length=200,
    )

    company_name: str | None = Field(
        default=None,
        max_length=200,
    )

    source_url: str | None = Field(
        default=None,
        max_length=1000,
    )

    raw_text: str = Field(
        min_length=1,
    )


class JobRequiredSkillResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int
    skill_id: int
    skill_name: str
    normalized_name: str

    is_required: bool
    importance_weight: int
    evidence_text: str | None


class JobDescriptionResponse(BaseModel):
    id: int
    title: str
    company_name: str | None
    source_url: str | None
    raw_text: str

    created_at: datetime
    updated_at: datetime

    required_skills: list[JobRequiredSkillResponse]


class JobDescriptionListItem(BaseModel):
    id: int
    title: str
    company_name: str | None
    source_url: str | None
    created_at: datetime
    updated_at: datetime

    required_skill_count: int