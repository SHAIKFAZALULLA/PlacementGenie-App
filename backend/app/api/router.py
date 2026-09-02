from fastapi import APIRouter

from app.api.routes.ats import router as ats_router
from app.api.routes.analytics import router as analytics_router
from app.api.routes.career import router as career_router
from app.api.routes.interview import router as interview_router
from app.api.routes.readiness import router as readiness_router
from app.api.routes.skill_gaps import router as skill_gaps_router
from app.api.routes.auth import router as auth_router
from app.api.routes.health import router as health_router
from app.api.routes.job_descriptions import (
    router as job_descriptions_router,
)
from app.api.routes.profile import router as profile_router
from app.api.routes.resumes import router as resumes_router
from app.api.routes.users import router as users_router


api_router = APIRouter()


api_router.include_router(
    health_router,
)

api_router.include_router(
    auth_router,
)

api_router.include_router(
    users_router,
)

api_router.include_router(
    resumes_router,
)

api_router.include_router(
    profile_router,
)

api_router.include_router(
    job_descriptions_router,
)

api_router.include_router(
    ats_router,
)
api_router.include_router(skill_gaps_router)
api_router.include_router(career_router)
api_router.include_router(interview_router)
api_router.include_router(readiness_router)
api_router.include_router(analytics_router)
