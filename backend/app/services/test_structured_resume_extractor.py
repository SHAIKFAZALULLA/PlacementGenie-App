from app.services.structured_resume_extractor import (
    extract_structured_resume,
)


def test_extract_education() -> None:
    text = """
    EDUCATION

    B.Tech in Computer Science and Data Science
    ABC Institute of Technology
    2023 - 2027
    CGPA: 8.5

    """

    result = extract_structured_resume(text)

    assert len(result.education) == 1

    education = result.education[0]

    assert education.institution == (
        "ABC Institute of Technology"
    )

    assert education.degree == "B.Tech"

    assert education.start_year == 2023
    assert education.end_year == 2027

    assert education.grade == "8.5"


def test_extract_experience() -> None:
    text = """
    EXPERIENCE

    Backend Developer Intern
    ABC Technologies
    June 2025 - August 2025
    Developed REST APIs using Python and FastAPI.
    Worked with PostgreSQL.
    """

    result = extract_structured_resume(text)

    assert len(result.experience) == 1

    experience = result.experience[0]

    assert experience.company == "ABC Technologies"

    assert experience.role == (
        "Backend Developer Intern"
    )

    assert experience.start_date == "June 2025"

    assert experience.end_date == "August 2025"

    assert experience.description is not None

    assert "FastAPI" in experience.description


def test_extract_project() -> None:
    text = """
    PROJECTS

    PlacementGenie
    AI-powered career and placement assistant
    built using Python, FastAPI, PostgreSQL and React.
    """

    result = extract_structured_resume(text)

    assert len(result.projects) == 1

    project = result.projects[0]

    assert project.name == "PlacementGenie"

    assert project.description is not None

    assert "FastAPI" in project.technologies

    assert "PostgreSQL" in project.technologies

    assert "React" in project.technologies


def test_missing_sections_return_empty_lists() -> None:
    text = """
    John Doe

    Python developer interested in backend systems.
    """

    result = extract_structured_resume(text)

    assert result.education == []
    assert result.experience == []
    assert result.projects == []


def test_evidence_is_preserved() -> None:
    text = """
    PROJECTS

    PlacementGenie
    Built a career assistant using FastAPI.
    """

    result = extract_structured_resume(text)

    assert len(result.projects) == 1

    project = result.projects[0]

    assert "PlacementGenie" in project.evidence_text

    assert "FastAPI" in project.evidence_text