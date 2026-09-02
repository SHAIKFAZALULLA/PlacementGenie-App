from app.services.skill_extractor import (
    extract_skills,
)


def test_extract_common_technical_skills() -> None:
    text = """
    Developed REST APIs using Python and FastAPI.
    Used PostgreSQL for application data.
    Built the frontend with React.
    Used Docker for local development.
    """

    skills = extract_skills(text)

    names = {
        skill.canonical_name
        for skill in skills
    }

    assert "Python" in names
    assert "FastAPI" in names
    assert "REST API" in names
    assert "PostgreSQL" in names
    assert "React" in names
    assert "Docker" in names


def test_skill_aliases_are_normalized() -> None:
    text = """
    Experienced with Python3, NodeJS, Postgres,
    and machine-learning.
    """

    skills = extract_skills(text)

    names = {
        skill.canonical_name
        for skill in skills
    }

    assert "Python" in names
    assert "Node.js" in names
    assert "PostgreSQL" in names
    assert "Machine Learning" in names


def test_duplicate_skill_mentions_are_deduplicated() -> None:
    text = """
    Python developer.
    Built Python applications.
    Python was used for backend services.
    """

    skills = extract_skills(text)

    python_skills = [
        skill
        for skill in skills
        if skill.canonical_name == "Python"
    ]

    assert len(python_skills) == 1


def test_empty_text_returns_no_skills() -> None:
    skills = extract_skills("")

    assert skills == []