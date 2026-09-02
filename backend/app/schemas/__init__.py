from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from app.schemas.job_description import (
    JobDescriptionCreateRequest,
    JobDescriptionListItem,
    JobDescriptionResponse,
    JobRequiredSkillResponse,
)
from app.schemas.resume import (
    ResumeResponse,
    ResumeTextResponse,
    ResumeVersionResponse,
)
from app.schemas.learning_roadmap import (
    LearningRoadmap,
    LearningStep,
    SkillLearningRoadmap,
)
from app.schemas.skill_gap import (
    SkillGapAnalysis,
    SkillGapItem,
)
from app.schemas.user import CurrentUserResponse


__all__ = [
    "LoginRequest",
    "RegisterRequest",
    "TokenResponse",
    "UserResponse",
    "CurrentUserResponse",
    "ResumeResponse",
    "ResumeVersionResponse",
    "ResumeTextResponse",
    "JobDescriptionCreateRequest",
    "JobDescriptionListItem",
    "JobDescriptionResponse",
    "JobRequiredSkillResponse",
    "SkillGapAnalysis",
    "SkillGapItem",
    "LearningRoadmap",
    "LearningStep",
    "SkillLearningRoadmap",
]

from app.schemas.analytics import DashboardAnalytics, ResumeAnalytics, SkillAnalyticsItem
from app.schemas.career import CareerProfile, CareerRecommendation, CareerRecommendationResponse
from app.schemas.interview import (
    InterviewAnswerRequest,
    InterviewEvaluation,
    InterviewPreparationRequest,
    InterviewPreparationResponse,
    InterviewQuestion,
)
from app.schemas.readiness import PlacementReadinessRequest, PlacementReadinessResponse

__all__ += [
    "CareerProfile", "CareerRecommendation", "CareerRecommendationResponse",
    "InterviewQuestion", "InterviewPreparationRequest", "InterviewPreparationResponse",
    "InterviewAnswerRequest", "InterviewEvaluation",
    "PlacementReadinessRequest", "PlacementReadinessResponse",
    "SkillAnalyticsItem", "ResumeAnalytics", "ResumeProgressPoint", "ResumeProgressResponse", "DashboardAnalytics",
]
