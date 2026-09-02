from pydantic import BaseModel, ConfigDict

from app.schemas.learning_roadmap import LearningRoadmap


class SkillGapItem(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    skill_id: int
    skill_name: str
    normalized_name: str

    is_required: bool
    importance_weight: int

    matched: bool
    confidence: int

    resume_evidence: str | None = None
    job_evidence: str | None = None

    severity: str


class SkillGapAnalysis(BaseModel):
    total_skills: int

    matched_skills: int
    missing_skills: int

    total_required_skills: int
    matched_required_skills: int

    total_preferred_skills: int
    matched_preferred_skills: int

    required_coverage_percent: float
    preferred_coverage_percent: float
    overall_coverage_percent: float

    gaps: list[SkillGapItem]
    learning_roadmap: LearningRoadmap | None = None
