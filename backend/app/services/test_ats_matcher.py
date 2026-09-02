from app.models.job_required_skill import JobRequiredSkill
from app.models.resume_skill import ResumeSkill
from app.models.skill import Skill
from app.services.ats_matcher import calculate_ats_score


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
    required: bool,
    weight: int,
) -> JobRequiredSkill:
    return JobRequiredSkill(
        id=skill.id,
        job_description_id=1,
        skill_id=skill.id,
        is_required=required,
        importance_weight=weight,
        evidence_text=None,
        skill=skill,
    )


def make_resume_skill(
    skill: Skill,
    *,
    confidence: int,
    evidence: str,
    source: str = "resume",
) -> ResumeSkill:
    return ResumeSkill(
        id=skill.id,
        resume_version_id=1,
        skill_id=skill.id,
        evidence_text=evidence,
        evidence_source=source,
        confidence=confidence,
    )


def test_all_required_skills_produce_full_score() -> None:
    python = make_skill(1, "Python")
    fastapi = make_skill(2, "FastAPI")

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
    ]

    resume_skills = [
        make_resume_skill(
            python,
            confidence=100,
            evidence="Built backend services using Python.",
        ),
        make_resume_skill(
            fastapi,
            confidence=100,
            evidence="Developed REST APIs using FastAPI.",
        ),
    ]

    result = calculate_ats_score(
        requirements,
        resume_skills,
    )

    assert result.score == 100.0
    assert result.matched_required_count == 2
    assert result.total_required_count == 2
    assert result.missing_required_skills == []


def test_missing_required_skill_reduces_score() -> None:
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
            required=True,
            weight=5,
        ),
    ]

    resume_skills = [
        make_resume_skill(
            python,
            confidence=100,
            evidence="Python backend development.",
        ),
    ]

    result = calculate_ats_score(
        requirements,
        resume_skills,
    )

    assert result.score == 50.0
    assert result.matched_required_count == 1
    assert result.total_required_count == 2
    assert result.missing_required_skills == ["AWS"]


def test_confidence_affects_score() -> None:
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
            confidence=80,
            evidence="Python development experience.",
        ),
    ]

    result = calculate_ats_score(
        requirements,
        resume_skills,
    )

    assert result.score == 80.0
    assert result.matches[0].confidence == 80


def test_preferred_skill_has_lower_weight() -> None:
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

    resume_skills = [
        make_resume_skill(
            python,
            confidence=100,
            evidence="Python development.",
        ),
    ]

    result = calculate_ats_score(
        requirements,
        resume_skills,
    )

    assert result.score == 71.43
    assert result.matched_required_count == 1
    assert result.matched_preferred_count == 0
    assert result.missing_preferred_skills == ["AWS"]


def test_empty_requirements_return_zero_score() -> None:
    result = calculate_ats_score(
        [],
        [],
    )

    assert result.score == 0.0
    assert result.matches == []
    assert result.total_count == 0