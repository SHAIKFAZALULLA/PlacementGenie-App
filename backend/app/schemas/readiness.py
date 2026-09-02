from pydantic import BaseModel, Field


class PlacementReadinessRequest(BaseModel):
    resume_score: float = Field(ge=0, le=100)
    skill_score: float = Field(ge=0, le=100)
    interview_score: float = Field(ge=0, le=100)
    job_match_score: float = Field(ge=0, le=100)


class PlacementReadinessResponse(BaseModel):
    overall_score: float = Field(ge=0, le=100)
    level: str
    resume_score: float
    skill_score: float
    interview_score: float
    job_match_score: float
    strengths: list[str]
    focus_areas: list[str]
    explanation: str
