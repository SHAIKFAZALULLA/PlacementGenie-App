from app.schemas.readiness import PlacementReadinessRequest, PlacementReadinessResponse


def calculate_readiness(payload: PlacementReadinessRequest) -> PlacementReadinessResponse:
    components = {
        "Resume": payload.resume_score,
        "Skills": payload.skill_score,
        "Interview": payload.interview_score,
        "Job match": payload.job_match_score,
    }
    weights = {"Resume": 0.2, "Skills": 0.3, "Interview": 0.25, "Job match": 0.25}
    overall = round(sum(components[key] * weights[key] for key in components), 2)
    level = "placement-ready" if overall >= 80 else "on-track" if overall >= 60 else "needs-improvement"
    strengths = [name for name, score in components.items() if score >= 75]
    focus_areas = [name for name, score in sorted(components.items(), key=lambda item: item[1]) if score < 70]
    explanation = f"Overall readiness is {overall:.2f}%, weighted across resume, skills, interview, and job-match performance."
    return PlacementReadinessResponse(
        overall_score=overall,
        level=level,
        resume_score=payload.resume_score,
        skill_score=payload.skill_score,
        interview_score=payload.interview_score,
        job_match_score=payload.job_match_score,
        strengths=strengths,
        focus_areas=focus_areas,
        explanation=explanation,
    )
