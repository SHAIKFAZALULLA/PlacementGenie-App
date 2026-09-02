from app.services.resume_sections import (
    detect_resume_sections,
    sections_to_dict,
)


def test_detect_resume_sections() -> None:
    resume_text = """
    JOHN DOE
    john@example.com
    Hyderabad, India

    PROFESSIONAL SUMMARY

    Computer Science student interested in backend development.

    EDUCATION

    B.Tech in Computer Science
    ABC University

    TECHNICAL SKILLS

    Python, FastAPI, PostgreSQL

    PROJECTS

    PlacementGenie
    Built a career assistance platform.
    """

    sections = detect_resume_sections(
        resume_text
    )

    section_names = [
        section.name
        for section in sections
    ]

    assert section_names == [
        "contact",
        "summary",
        "education",
        "skills",
        "projects",
    ]


def test_sections_to_dict() -> None:
    resume_text = """
    JOHN DOE

    EDUCATION

    B.Tech Computer Science

    SKILLS

    Python
    SQL
    """

    sections = detect_resume_sections(
        resume_text
    )

    result = sections_to_dict(sections)

    assert "contact" in result
    assert "education" in result
    assert "skills" in result

    assert "B.Tech Computer Science" in result["education"]
    assert "Python" in result["skills"]