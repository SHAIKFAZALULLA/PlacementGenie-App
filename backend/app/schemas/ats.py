from pydantic import BaseModel, Field


class ATSAnalysisRequest(BaseModel):
    resume_id: int = Field(
        gt=0,
    )

    job_description_id: int = Field(
        gt=0,
    )


class ATSMatchResponse(BaseModel):
    skill_id: int
    skill_name: str
    normalized_name: str

    is_required: bool
    importance_weight: int

    matched: bool
    confidence: int

    evidence_text: str | None
    evidence_source: str | None


class ATSAnalysisResponse(BaseModel):
    resume_id: int
    resume_version_id: int

    job_description_id: int

    score: float = Field(
        ge=0,
        le=100,
    )

    matched_required_count: int
    total_required_count: int

    matched_preferred_count: int
    total_preferred_count: int

    matched_count: int
    total_count: int

    missing_required_skills: list[str]
    missing_preferred_skills: list[str]

    matches: list[ATSMatchResponse]