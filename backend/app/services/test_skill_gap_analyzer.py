from app.models.job_required_skill import JobRequiredSkill
from app.models.resume_skill import ResumeSkill
from app.models.skill import Skill
from app.services.skill_gap_analyzer import analyze_skill_gaps


def make_skill(
    skill_id: int,
    name: str,
) -> Skill:
    return Skill(
        id=skill_id,
        name=name,
        normalized_name=name.casefold(),
        category="technical",
        is_active=True,
    )


def make_requirement(
    skill: Skill,
    *,
    required: bool = True,
    weight: int = 5,
    evidence: str | None = None,
) -> JobRequiredSkill:
    return JobRequiredSkill(
        id=skill.id,
        job_description_id=1,
        skill_id=skill.id,
        skill=skill,
        is_required=required,
        importance_weight=weight,
        evidence_text=evidence,
    )


def make_resume_skill(
    skill: Skill,
    *,
    confidence: int = 100,
    evidence: str | None = None,
) -> ResumeSkill:
    return ResumeSkill(
        id=skill.id,
        resume_version_id=1,
        skill_id=skill.id,
        confidence=confidence,
        evidence_text=evidence,
        evidence_source="resume",
    )


def test_all_required_skills_are_matched() -> None:
    python = make_skill(1, "Python")
    fastapi = make_skill(2, "FastAPI")

    requirements = [
        make_requirement(
            python,
            required=True,
            weight=5,
            evidence="Python experience is required.",
        ),
        make_requirement(
            fastapi,
            required=True,
            weight=5,
            evidence="FastAPI experience is required.",
        ),
    ]

    resume_skills = [
        make_resume_skill(
            python,
            confidence=100,
            evidence="Developed applications using Python.",
        ),
        make_resume_skill(
            fastapi,
            confidence=90,
            evidence="Built APIs using FastAPI.",
        ),
    ]

    result = analyze_skill_gaps(
        requirements,
        resume_skills,
    )

    assert result.total_skills == 2
    assert result.matched_skills == 2
    assert result.missing_skills == 0

    assert result.total_required_skills == 2
    assert result.matched_required_skills == 2

    assert result.required_coverage_percent == 100.0
    assert result.overall_coverage_percent == 100.0

    assert all(
        item.matched
        for item in result.gaps
    )


def test_missing_required_skill_is_detected() -> None:
    python = make_skill(1, "Python")
    fastapi = make_skill(2, "FastAPI")

    requirements = [
        make_requirement(
            python,
            required=True,
            weight=5,
            evidence="Python is required.",
        ),
        make_requirement(
            fastapi,
            required=True,
            weight=5,
            evidence="FastAPI is required.",
        ),
    ]

    resume_skills = [
        make_resume_skill(
            python,
            confidence=100,
            evidence="Python backend development.",
        ),
    ]

    result = analyze_skill_gaps(
        requirements,
        resume_skills,
    )

    assert result.total_skills == 2
    assert result.matched_skills == 1
    assert result.missing_skills == 1

    assert result.total_required_skills == 2
    assert result.matched_required_skills == 1

    assert result.required_coverage_percent == 50.0

    missing = next(
        item
        for item in result.gaps
        if item.skill_id == fastapi.id
    )

    assert missing.matched is False
    assert missing.confidence == 0
    assert missing.resume_evidence is None
    assert missing.job_evidence == "FastAPI is required."
    assert missing.severity == "critical"


def test_missing_preferred_skill_is_detected_separately() -> None:
    python = make_skill(1, "Python")
    aws = make_skill(2, "AWS")

    requirements = [
        make_requirement(
            python,
            required=True,
            weight=5,
            evidence="Python is required.",
        ),
        make_requirement(
            aws,
            required=False,
            weight=2,
            evidence="AWS is preferred.",
        ),
    ]

    resume_skills = [
        make_resume_skill(
            python,
            confidence=100,
            evidence="Python development.",
        ),
    ]

    result = analyze_skill_gaps(
        requirements,
        resume_skills,
    )

    assert result.total_skills == 2
    assert result.matched_skills == 1
    assert result.missing_skills == 1

    assert result.total_required_skills == 1
    assert result.matched_required_skills == 1

    assert result.total_preferred_skills == 1
    assert result.matched_preferred_skills == 0

    assert result.required_coverage_percent == 100.0
    assert result.preferred_coverage_percent == 0.0
    assert result.overall_coverage_percent == 50.0

    missing = next(
        item
        for item in result.gaps
        if item.skill_id == aws.id
    )

    assert missing.matched is False
    assert missing.is_required is False
    assert missing.severity == "low"


def test_required_and_preferred_coverage_are_calculated_separately() -> None:
    python = make_skill(1, "Python")
    fastapi = make_skill(2, "FastAPI")
    aws = make_skill(3, "AWS")
    docker = make_skill(4, "Docker")

    requirements = [
        make_requirement(
            python,
            required=True,
            weight=5,
        ),
        make_requirement(
            fastapi,
            required=True,
            weight=5,
        ),
        make_requirement(
            aws,
            required=False,
            weight=2,
        ),
        make_requirement(
            docker,
            required=False,
            weight=2,
        ),
    ]

    resume_skills = [
        make_resume_skill(python),
        make_resume_skill(aws),
    ]

    result = analyze_skill_gaps(
        requirements,
        resume_skills,
    )

    assert result.total_required_skills == 2
    assert result.matched_required_skills == 1
    assert result.required_coverage_percent == 50.0

    assert result.total_preferred_skills == 2
    assert result.matched_preferred_skills == 1
    assert result.preferred_coverage_percent == 50.0

    assert result.total_skills == 4
    assert result.matched_skills == 2
    assert result.missing_skills == 2
    assert result.overall_coverage_percent == 50.0


def test_critical_severity_for_required_weight_five() -> None:
    python = make_skill(1, "Python")

    result = analyze_skill_gaps(
        [
            make_requirement(
                python,
                required=True,
                weight=5,
            ),
        ],
        [],
    )

    assert result.gaps[0].severity == "critical"


def test_high_severity_for_required_weight_below_five() -> None:
    python = make_skill(1, "Python")

    result = analyze_skill_gaps(
        [
            make_requirement(
                python,
                required=True,
                weight=3,
            ),
        ],
        [],
    )

    assert result.gaps[0].severity == "high"


def test_moderate_severity_for_preferred_weight_three_or_more() -> None:
    aws = make_skill(1, "AWS")

    result = analyze_skill_gaps(
        [
            make_requirement(
                aws,
                required=False,
                weight=3,
            ),
        ],
        [],
    )

    assert result.gaps[0].severity == "moderate"


def test_low_severity_for_preferred_weight_two() -> None:
    docker = make_skill(1, "Docker")

    result = analyze_skill_gaps(
        [
            make_requirement(
                docker,
                required=False,
                weight=2,
            ),
        ],
        [],
    )

    assert result.gaps[0].severity == "low"


def test_duplicate_requirements_are_not_double_counted() -> None:
    python = make_skill(1, "Python")

    requirements = [
        make_requirement(
            python,
            required=True,
            weight=5,
        ),
        make_requirement(
            python,
            required=True,
            weight=5,
        ),
    ]

    resume_skills = [
        make_resume_skill(
            python,
            confidence=100,
            evidence="Python development.",
        ),
    ]

    result = analyze_skill_gaps(
        requirements,
        resume_skills,
    )

    assert result.total_skills == 1
    assert result.matched_skills == 1
    assert result.total_required_skills == 1
    assert result.matched_required_skills == 1
    assert len(result.gaps) == 1


def test_duplicate_resume_skills_keep_strongest_confidence() -> None:
    python = make_skill(1, "Python")

    requirements = [
        make_requirement(
            python,
            required=True,
            weight=5,
        ),
    ]

    resume_skills = [
        make_resume_skill(
            python,
            confidence=60,
            evidence="Weak Python evidence.",
        ),
        make_resume_skill(
            python,
            confidence=95,
            evidence="Strong Python evidence.",
        ),
    ]

    result = analyze_skill_gaps(
        requirements,
        resume_skills,
    )

    assert result.matched_skills == 1
    assert result.gaps[0].matched is True
    assert result.gaps[0].confidence == 95
    assert result.gaps[0].resume_evidence == (
        "Strong Python evidence."
    )


def test_empty_job_requirements_return_full_coverage() -> None:
    python = make_skill(1, "Python")

    resume_skills = [
        make_resume_skill(
            python,
            confidence=100,
            evidence="Python development.",
        ),
    ]

    result = analyze_skill_gaps(
        [],
        resume_skills,
    )

    assert result.total_skills == 0
    assert result.matched_skills == 0
    assert result.missing_skills == 0

    assert result.total_required_skills == 0
    assert result.matched_required_skills == 0

    assert result.total_preferred_skills == 0
    assert result.matched_preferred_skills == 0

    assert result.required_coverage_percent == 100.0
    assert result.preferred_coverage_percent == 100.0
    assert result.overall_coverage_percent == 100.0

    assert result.gaps == []


def test_empty_resume_marks_all_requirements_missing() -> None:
    python = make_skill(1, "Python")
    aws = make_skill(2, "AWS")

    requirements = [
        make_requirement(
            python,
            required=True,
            weight=5,
        ),
        make_requirement(
            aws,
            required=False,
            weight=2,
        ),
    ]

    result = analyze_skill_gaps(
        requirements,
        [],
    )

    assert result.total_skills == 2
    assert result.matched_skills == 0
    assert result.missing_skills == 2

    assert result.required_coverage_percent == 0.0
    assert result.preferred_coverage_percent == 0.0
    assert result.overall_coverage_percent == 0.0

    assert all(
        not item.matched
        for item in result.gaps
    )