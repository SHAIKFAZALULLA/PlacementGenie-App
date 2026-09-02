import re
from dataclasses import dataclass


@dataclass(frozen=True)
class ResumeSection:
    name: str
    text: str


SECTION_ALIASES: dict[str, set[str]] = {
    "summary": {
        "summary",
        "professional summary",
        "profile",
        "professional profile",
        "career summary",
        "career objective",
        "objective",
        "about me",
    },
    "education": {
        "education",
        "academic background",
        "academic qualifications",
        "educational background",
        "qualifications",
    },
    "experience": {
        "experience",
        "work experience",
        "professional experience",
        "employment history",
        "work history",
        "internship experience",
        "internships",
    },
    "projects": {
        "projects",
        "academic projects",
        "personal projects",
        "key projects",
        "project experience",
    },
    "skills": {
        "skills",
        "technical skills",
        "technical skill",
        "core skills",
        "key skills",
        "skills & technologies",
        "skills and technologies",
        "technologies",
        "technical expertise",
    },
    "certifications": {
        "certifications",
        "certificates",
        "professional certifications",
        "licenses & certifications",
        "licenses and certifications",
    },
    "achievements": {
        "achievements",
        "accomplishments",
        "awards",
        "honors",
        "honours",
    },
    "publications": {
        "publications",
        "research publications",
        "papers",
        "research papers",
    },
    "activities": {
        "activities",
        "extracurricular activities",
        "extra curricular activities",
        "leadership",
        "volunteering",
        "volunteer experience",
    },
}


def normalize_heading(text: str) -> str:
    """
    Normalize a possible section heading.

    This intentionally removes formatting noise but does not
    aggressively modify arbitrary resume content.
    """
    value = text.strip().lower()

    value = value.replace("&", " and ")

    value = re.sub(
        r"[\u2022\u25aa\u25cf\u00b7]",
        " ",
        value,
    )

    value = re.sub(
        r"[^a-z0-9\s]",
        " ",
        value,
    )

    value = re.sub(
        r"\s+",
        " ",
        value,
    )

    return value.strip()


def build_alias_lookup() -> dict[str, str]:
    lookup: dict[str, str] = {}

    for canonical_name, aliases in SECTION_ALIASES.items():
        for alias in aliases:
            lookup[normalize_heading(alias)] = canonical_name

    return lookup


SECTION_LOOKUP = build_alias_lookup()


def detect_section_heading(line: str) -> str | None:
    normalized = normalize_heading(line)

    if not normalized:
        return None

    return SECTION_LOOKUP.get(normalized)


def clean_section_text(text: str) -> str:
    lines = [
        line.strip()
        for line in text.splitlines()
    ]

    cleaned: list[str] = []

    previous_blank = False

    for line in lines:
        if not line:
            if not previous_blank:
                cleaned.append("")

            previous_blank = True
            continue

        cleaned.append(line)
        previous_blank = False

    return "\n".join(cleaned).strip()


def detect_resume_sections(
    resume_text: str,
) -> list[ResumeSection]:
    lines = resume_text.splitlines()

    sections: list[ResumeSection] = []

    current_section_name = "contact"
    current_lines: list[str] = []

    def flush_current_section() -> None:
        nonlocal current_lines

        cleaned_text = clean_section_text(
            "\n".join(current_lines)
        )

        if cleaned_text:
            sections.append(
                ResumeSection(
                    name=current_section_name,
                    text=cleaned_text,
                )
            )

        current_lines = []

    for raw_line in lines:
        line = raw_line.strip()

        detected_heading = detect_section_heading(line)

        if detected_heading is not None:
            flush_current_section()

            current_section_name = detected_heading

            continue

        current_lines.append(raw_line)

    flush_current_section()

    return sections


def sections_to_dict(
    sections: list[ResumeSection],
) -> dict[str, str]:
    result: dict[str, str] = {}

    for section in sections:
        if section.name not in result:
            result[section.name] = section.text
        else:
            result[section.name] = (
                f"{result[section.name]}\n\n"
                f"{section.text}"
            )

    return result