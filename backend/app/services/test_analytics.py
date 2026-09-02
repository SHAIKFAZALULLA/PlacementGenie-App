from app.services.analytics import build_dashboard_analytics, build_resume_analytics


def test_resume_analytics_calculates_confidence_metrics() -> None:
    result = build_resume_analytics(resume_id=1, resume_version_id=2, skills=[("Python", 100), ("FastAPI", 80), ("Docker", 50)])
    assert result.total_skills == 3
    assert result.high_confidence_skills == 2
    assert result.average_confidence == 76.67


def test_dashboard_summary_is_generated() -> None:
    resume = build_resume_analytics(resume_id=1, resume_version_id=2, skills=[])
    result = build_dashboard_analytics(resume=resume, ats_score=75)
    assert result.ats_score == 75
    assert "0 extracted skills" in result.summary


def test_progress_point_calculates_version_metrics() -> None:
    from datetime import datetime, timezone
    from app.services.analytics import build_progress_point
    point = build_progress_point(
        resume_version_id=2,
        version_number=2,
        created_at=datetime.now(timezone.utc),
        extraction_status="completed",
        skills=[("Python", 100), ("SQL", 60)],
    )
    assert point.total_skills == 2
    assert point.average_confidence == 80.0
