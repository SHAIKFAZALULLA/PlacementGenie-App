from app.schemas.analytics import DashboardAnalytics, ResumeAnalytics, SkillAnalyticsItem


def build_resume_analytics(*, resume_id: int, resume_version_id: int, skills: list[tuple[str, int]]) -> ResumeAnalytics:
    ordered = sorted(((name, max(0, min(100, confidence))) for name, confidence in skills), key=lambda item: (-item[1], item[0].casefold()))
    total = len(ordered)
    average = round(sum(confidence for _, confidence in ordered) / total, 2) if total else 0.0
    high = sum(1 for _, confidence in ordered if confidence >= 80)
    return ResumeAnalytics(
        resume_id=resume_id,
        resume_version_id=resume_version_id,
        total_skills=total,
        high_confidence_skills=high,
        average_confidence=average,
        skills=[SkillAnalyticsItem(skill_name=name, confidence=confidence) for name, confidence in ordered],
    )


def build_dashboard_analytics(*, resume: ResumeAnalytics, ats_score: float | None = None, readiness_score: float | None = None) -> DashboardAnalytics:
    summary = f"The current resume contains {resume.total_skills} extracted skills with an average confidence of {resume.average_confidence:.2f}%."
    return DashboardAnalytics(resume=resume, ats_score=ats_score, readiness_score=readiness_score, summary=summary)


def build_progress_point(*, resume_version_id: int, version_number: int, created_at, extraction_status: str, skills: list[tuple[str, int]]):
    ordered = [(name, max(0, min(100, confidence))) for name, confidence in skills]
    total = len(ordered)
    average = round(sum(confidence for _, confidence in ordered) / total, 2) if total else 0.0
    from app.schemas.analytics import ResumeProgressPoint
    return ResumeProgressPoint(
        resume_version_id=resume_version_id,
        version_number=version_number,
        created_at=created_at,
        extraction_status=extraction_status,
        total_skills=total,
        average_confidence=average,
    )
