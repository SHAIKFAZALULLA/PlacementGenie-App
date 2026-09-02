from pydantic import BaseModel, Field


class CareerProfile(BaseModel):
    name: str
    normalized_name: str
    category: str
    description: str
    skills: dict[str, int]


class CareerRecommendation(BaseModel):
    career: CareerProfile
    score: float = Field(ge=0, le=100)
    matched_skills: list[str]
    missing_skills: list[str]
    explanation: str


class CareerRecommendationResponse(BaseModel):
    resume_id: int
    resume_version_id: int
    recommendations: list[CareerRecommendation]
