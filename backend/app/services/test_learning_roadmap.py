from app.schemas.skill_gap import (
    SkillGapAnalysis,
    SkillGapItem,
)
from app.services.learning_roadmap import (
    build_learning_roadmap,
)


def make_gap(
    skill_id: int,
    skill_name: str,
    *,
    required: bool = True,
    weight: int = 5,
    matched: bool = False,
    severity: str = "critical",
) -> SkillGapItem:
    return SkillGapItem(
        skill_id=skill_id,
        skill_name=skill_name,
        normalized_name=skill_name.casefold(),
        is_required=required,
        importance_weight=weight,
        matched=matched,
        confidence=0 if not matched else 100,
        resume_evidence=None,
        job_evidence=f"{skill_name} is required.",
        severity=severity,
    )


def make_analysis(
    gaps: list[SkillGapItem],
) -> SkillGapAnalysis:
    return SkillGapAnalysis(
        total_skills=len(gaps),
        matched_skills=sum(
            1 for item in gaps if item.matched
        ),
        missing_skills=sum(
            1 for item in gaps if not item.matched
        ),
        total_required_skills=sum(
            1 for item in gaps if item.is_required
        ),
        matched_required_skills=sum(
            1
            for item in gaps
            if item.is_required and item.matched
        ),
        total_preferred_skills=sum(
            1 for item in gaps if not item.is_required
        ),
        matched_preferred_skills=sum(
            1
            for item in gaps
            if not item.is_required and item.matched
        ),
        required_coverage_percent=100.0,
        preferred_coverage_percent=100.0,
        overall_coverage_percent=100.0,
        gaps=gaps,
    )


def test_empty_analysis_returns_empty_roadmap() -> None:
    result = build_learning_roadmap(
        make_analysis([]),
    )

    assert result.total_missing_skills == 0
    assert result.roadmaps == []


def test_matched_skills_are_excluded() -> None:
    python = make_gap(
        1,
        "Python",
        matched=True,
        severity="critical",
    )

    result = build_learning_roadmap(
        make_analysis([python]),
    )

    assert result.total_missing_skills == 0
    assert result.roadmaps == []


def test_missing_required_skill_creates_roadmap() -> None:
    python = make_gap(
        1,
        "Python",
        required=True,
        weight=5,
        severity="critical",
    )

    result = build_learning_roadmap(
        make_analysis([python]),
    )

    assert result.total_missing_skills == 1
    assert len(result.roadmaps) == 1

    roadmap = result.roadmaps[0]

    assert roadmap.skill_id == 1
    assert roadmap.skill_name == "Python"
    assert roadmap.priority == 5
    assert roadmap.severity == "critical"
    assert roadmap.is_required is True

    assert len(roadmap.steps) == 3
    assert roadmap.steps[0].order == 1
    assert roadmap.steps[1].order == 2
    assert roadmap.steps[2].order == 3


def test_known_skill_uses_specific_learning_path() -> None:
    aws = make_gap(
        1,
        "AWS",
        required=True,
        weight=5,
        severity="critical",
    )

    result = build_learning_roadmap(
        make_analysis([aws]),
    )

    roadmap = result.roadmaps[0]

    assert roadmap.steps[0].topic == "AWS Fundamentals"
    assert roadmap.steps[1].topic == "Compute and Storage"
    assert roadmap.steps[2].topic == "Cloud Networking"


def test_unknown_skill_uses_generic_learning_path() -> None:
    kubernetes = make_gap(
        1,
        "Kubernetes",
        required=False,
        weight=2,
        severity="low",
    )

    result = build_learning_roadmap(
        make_analysis([kubernetes]),
    )

    roadmap = result.roadmaps[0]

    assert len(roadmap.steps) == 3
    assert roadmap.steps[0].topic == "Fundamentals"
    assert roadmap.steps[1].topic == "Applied Practice"
    assert roadmap.steps[2].topic == "Project Integration"


def test_missing_skills_are_ordered_by_priority() -> None:
    docker = make_gap(
        1,
        "Docker",
        required=False,
        weight=2,
        severity="low",
    )

    aws = make_gap(
        2,
        "AWS",
        required=True,
        weight=5,
        severity="critical",
    )

    python = make_gap(
        3,
        "Python",
        required=True,
        weight=3,
        severity="high",
    )

    result = build_learning_roadmap(
        make_analysis(
            [
                docker,
                aws,
                python,
            ]
        ),
    )

    assert [
        roadmap.skill_name
        for roadmap in result.roadmaps
    ] == [
        "AWS",
        "Python",
        "Docker",
    ]


def test_required_skill_reason_is_generated() -> None:
    fastapi = make_gap(
        1,
        "FastAPI",
        required=True,
        weight=3,
        severity="high",
    )

    result = build_learning_roadmap(
        make_analysis([fastapi]),
    )

    assert (
        result.roadmaps[0].reason
        == "High-priority required skill missing from the resume."
    )


def test_preferred_skill_reason_is_generated() -> None:
    docker = make_gap(
        1,
        "Docker",
        required=False,
        weight=2,
        severity="low",
    )

    result = build_learning_roadmap(
        make_analysis([docker]),
    )

    assert (
        result.roadmaps[0].reason
        == "Preferred skill missing from the resume."
    )