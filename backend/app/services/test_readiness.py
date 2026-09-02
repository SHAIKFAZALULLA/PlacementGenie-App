from app.schemas.readiness import PlacementReadinessRequest
from app.services.readiness import calculate_readiness


def test_high_scores_are_placement_ready() -> None:
    result = calculate_readiness(PlacementReadinessRequest(resume_score=90, skill_score=85, interview_score=80, job_match_score=95))
    assert result.overall_score == 87.25
    assert result.level == "placement-ready"


def test_low_component_becomes_focus_area() -> None:
    result = calculate_readiness(PlacementReadinessRequest(resume_score=90, skill_score=40, interview_score=80, job_match_score=90))
    assert "Skills" in result.focus_areas
