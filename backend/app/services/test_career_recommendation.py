from app.services.career_recommendation import recommend_careers


def test_backend_skills_rank_backend_developer_first() -> None:
    result = recommend_careers([
        ("Python", 100),
        ("FastAPI", 100),
        ("PostgreSQL", 100),
        ("SQL", 100),
        ("Docker", 100),
        ("Git", 100),
    ])
    assert result[0].career.name == "Backend Developer"
    assert result[0].score == 100.0


def test_empty_candidate_still_returns_catalog() -> None:
    result = recommend_careers([])
    assert len(result) == 5
    assert all(item.score == 0.0 for item in result)


def test_limit_is_respected() -> None:
    result = recommend_careers([("Python", 100)], limit=2)
    assert len(result) == 2


def test_confidence_affects_score() -> None:
    full = recommend_careers([("Python", 100), ("FastAPI", 100)])[0]
    partial = recommend_careers([("Python", 50), ("FastAPI", 100)])[0]
    assert partial.score < full.score


def test_missing_skills_are_explained() -> None:
    result = recommend_careers([("Python", 100)])
    backend = next(item for item in result if item.career.name == "Backend Developer")
    assert "python" in backend.matched_skills
    assert "fastapi" in backend.missing_skills
    assert "weighted fit" in backend.explanation
