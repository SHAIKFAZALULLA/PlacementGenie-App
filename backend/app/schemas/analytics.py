from datetime import datetime

from pydantic import BaseModel, Field


class SkillAnalyticsItem(BaseModel):
    skill_name: str
    confidence: int = Field(ge=0, le=100)


class ResumeAnalytics(BaseModel):
    resume_id: int
    resume_version_id: int
    total_skills: int
    high_confidence_skills: int
    average_confidence: float
    skills: list[SkillAnalyticsItem]


class ResumeProgressPoint(BaseModel):
    resume_version_id: int
    version_number: int
    created_at: datetime
    extraction_status: str
    total_skills: int
    average_confidence: float


class ResumeProgressResponse(BaseModel):
    resume_id: int
    points: list[ResumeProgressPoint]


class DashboardAnalytics(BaseModel):
    resume: ResumeAnalytics
    ats_score: float | None = Field(default=None, ge=0, le=100)
    readiness_score: float | None = Field(default=None, ge=0, le=100)
    summary: str
