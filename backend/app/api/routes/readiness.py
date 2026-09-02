from fastapi import APIRouter

from app.api.dependencies import CurrentUser
from app.schemas.readiness import PlacementReadinessRequest, PlacementReadinessResponse
from app.services.readiness import calculate_readiness

router = APIRouter(prefix="/readiness", tags=["Placement Readiness"])


@router.post("/analyze", response_model=PlacementReadinessResponse)
def analyze_readiness(payload: PlacementReadinessRequest, current_user: CurrentUser) -> PlacementReadinessResponse:
    return calculate_readiness(payload)
