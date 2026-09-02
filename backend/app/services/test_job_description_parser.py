from app.models.skill import Skill
from app.services.job_description_parser import (
    extract_skill_requirements,
    normalize_for_matching,
)


def make_skill(
    skill_id: int,
    name: str,
    normalized_name: str | None = None,
) -> Skill:
    return Skill(
        id=skill_id,
        name=name,
        normalized_name=normalized_name or name.casefold(),
        category="technical",
        is_active=True,
    )


def test_normalize_for_matching() -> None:
    assert normalize_for_matching(
        "Machine-Learning & Python!"
    ) == "machine-learning and python"


def test_parser_returns_no_requirements_without_skills() -> None:
    result = extract_skill_requirements(
        raw_text="""
        We are looking for a talented developer.
        Experience with Python and FastAPI is preferred.
        """,
        skills=[],
    )

    assert result == []


def test_parser_extracts_known_skill() -> None:
    python = make_skill(
        skill_id=1,
        name="Python",
        normalized_name="python",
    )

    result = extract_skill_requirements(
        raw_text="""
        REQUIRED SKILLS

        Python experience is required.
        """,
        skills=[python],
    )

    assert len(result) == 1

    assert result[0].skill.id == 1
    assert result[0].skill.normalized_name == "python"
    assert result[0].is_required is True
    assert result[0].importance_weight == 5

    assert (
        result[0].evidence_text
        == "Python experience is required."
    )


def test_parser_does_not_match_java_inside_javascript() -> None:
    java = make_skill(
        skill_id=1,
        name="Java",
        normalized_name="java",
    )

    javascript = make_skill(
        skill_id=2,
        name="JavaScript",
        normalized_name="javascript",
    )

    result = extract_skill_requirements(
        raw_text="""
        REQUIRED SKILLS

        JavaScript development experience is required.
        """,
        skills=[
            java,
            javascript,
        ],
    )

    normalized_names = {
        item.skill.normalized_name
        for item in result
    }

    assert "javascript" in normalized_names
    assert "java" not in normalized_names


def test_preferred_skill_gets_lower_weight() -> None:
    docker = make_skill(
        skill_id=1,
        name="Docker",
        normalized_name="docker",
    )

    result = extract_skill_requirements(
        raw_text="""
        Preferred Skills

        Docker is a nice to have.
        """,
        skills=[docker],
    )

    assert len(result) == 1
    assert result[0].is_required is False
    assert result[0].importance_weight == 2