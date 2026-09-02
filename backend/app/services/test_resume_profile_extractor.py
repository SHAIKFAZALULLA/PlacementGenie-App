from app.services.resume_profile_extractor import (
    extract_resume_profile,
)


def test_extract_contact_information() -> None:
    text = """
    Shaik Fazalulla
    fazal@example.com
    +91 98765 43210
    Hyderabad, India

    LinkedIn: https://linkedin.com/in/fazal
    GitHub: https://github.com/fazal
    Portfolio: https://fazal.dev
    """

    profile = extract_resume_profile(text)

    assert profile.full_name == "Shaik Fazalulla"
    assert profile.email == "fazal@example.com"

    assert profile.phone is not None
    assert "98765" in profile.phone

    assert (
        profile.linkedin_url
        == "https://linkedin.com/in/fazal"
    )

    assert (
        profile.github_url
        == "https://github.com/fazal"
    )

    assert (
        profile.portfolio_url
        == "https://fazal.dev"
    )

    assert profile.location == "Hyderabad, India"


def test_extract_education_information() -> None:
    text = """
    Shaik Fazalulla

    EDUCATION

    B.Tech in Computer Science and Data Science
    ABC Institute of Technology
    2023 - 2027
    """

    profile = extract_resume_profile(text)

    assert profile.degree == "B.Tech"

    assert (
        profile.college
        == "ABC Institute of Technology"
    )

    assert profile.graduation_year == 2027


def test_extract_summary() -> None:
    text = """
    Shaik Fazalulla

    PROFESSIONAL SUMMARY

    Computer Science student interested in
    backend development, machine learning,
    and data science.

    EDUCATION

    B.Tech
    ABC University
    """

    profile = extract_resume_profile(text)

    assert profile.bio is not None

    assert (
        "backend development"
        in profile.bio.lower()
    )

    assert (
        "machine learning"
        in profile.bio.lower()
    )


def test_missing_information_is_not_invented() -> None:
    text = """
    Shaik Fazalulla

    EDUCATION

    ABC University
    """

    profile = extract_resume_profile(text)

    assert profile.full_name == "Shaik Fazalulla"

    assert (
        profile.college
        == "ABC University"
    )

    assert profile.email is None
    assert profile.phone is None
    assert profile.degree is None
    assert profile.graduation_year is None
    assert profile.linkedin_url is None
    assert profile.github_url is None
    assert profile.portfolio_url is None


def test_empty_resume_returns_empty_profile() -> None:
    profile = extract_resume_profile("")

    assert profile.full_name is None
    assert profile.email is None
    assert profile.phone is None
    assert profile.location is None
    assert profile.college is None
    assert profile.degree is None
    assert profile.specialization is None
    assert profile.graduation_year is None
    assert profile.linkedin_url is None
    assert profile.github_url is None
    assert profile.portfolio_url is None
    assert profile.headline is None
    assert profile.bio is None