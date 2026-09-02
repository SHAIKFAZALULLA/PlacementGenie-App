import re
from dataclasses import dataclass

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.skill import Skill


@dataclass(frozen=True)
class ParsedSkillRequirement:
    skill: Skill
    is_required: bool
    importance_weight: int
    evidence_text: str


REQUIRED_PATTERNS = (
    "required",
    "must have",
    "must-have",
    "mandatory",
    "essential",
    "strong experience",
    "strong knowledge",
    "proficient",
    "proficiency",
    "expertise",
    "hands-on experience",
    "experience with",
    "experience in",
    "knowledge of",
    "working knowledge",
)

PREFERRED_PATTERNS = (
    "preferred",
    "nice to have",
    "nice-to-have",
    "plus",
    "bonus",
    "desirable",
    "good to have",
    "good-to-have",
)

SECTION_REQUIRED_PATTERNS = (
    "required skills",
    "requirements",
    "qualifications",
    "must have",
    "technical skills",
)

SECTION_PREFERRED_PATTERNS = (
    "preferred skills",
    "preferred qualifications",
    "nice to have",
    "bonus skills",
)


def normalize_text(value: str) -> str:
    value = value.replace("\r\n", "\n")
    value = value.replace("\r", "\n")
    value = re.sub(r"[ \t]+", " ", value)
    value = re.sub(r"\n{3,}", "\n\n", value)
    return value.strip()


def normalize_for_matching(value: str) -> str:
    value = value.casefold().strip()
    value = value.replace("&", " and ")
    value = re.sub(r"[^a-z0-9+#./ -]", " ", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def _contains_phrase(text: str, phrase: str) -> bool:
    normalized_text = normalize_for_matching(text)
    normalized_phrase = normalize_for_matching(phrase)

    if not normalized_phrase:
        return False

    pattern = (
        rf"(?<![a-z0-9])"
        rf"{re.escape(normalized_phrase)}"
        rf"(?![a-z0-9])"
    )

    return re.search(pattern, normalized_text) is not None


def _split_evidence_units(text: str) -> list[str]:
    units: list[str] = []

    for paragraph in re.split(r"\n\s*\n", text):
        paragraph = paragraph.strip()

        if not paragraph:
            continue

        for line in paragraph.splitlines():
            line = line.strip()

            if not line:
                continue

            parts = re.split(
                r"(?<=[.!?])\s+",
                line,
            )

            for part in parts:
                part = part.strip()

                if part:
                    units.append(part)

    return units


def _section_context(
    units: list[str],
    index: int,
) -> tuple[bool, bool]:
    required_section = False
    preferred_section = False

    start = max(0, index - 5)

    for previous in units[start:index]:
        normalized = normalize_for_matching(previous)

        if any(
            _contains_phrase(
                normalized,
                pattern,
            )
            for pattern in SECTION_REQUIRED_PATTERNS
        ):
            required_section = True

        if any(
            _contains_phrase(
                normalized,
                pattern,
            )
            for pattern in SECTION_PREFERRED_PATTERNS
        ):
            preferred_section = True

    return required_section, preferred_section


def _classify_requirement(
    evidence_text: str,
    required_section: bool,
    preferred_section: bool,
) -> tuple[bool, int]:
    normalized = normalize_for_matching(evidence_text)

    required_signal = any(
        _contains_phrase(
            normalized,
            pattern,
        )
        for pattern in REQUIRED_PATTERNS
    )

    preferred_signal = any(
        _contains_phrase(
            normalized,
            pattern,
        )
        for pattern in PREFERRED_PATTERNS
    )

    if preferred_section and not required_signal:
        return False, 2

    if required_section or required_signal:
        return True, 5

    if preferred_signal:
        return False, 2

    return True, 3


def extract_skill_requirements(
    raw_text: str,
    skills: list[Skill],
) -> list[ParsedSkillRequirement]:
    """
    Pure skill-requirement extraction.

    This function does not access the database. It receives the
    active skill catalog explicitly, which makes the NLP behavior
    deterministic and independently testable.
    """

    normalized_text = normalize_text(raw_text)

    if not normalized_text:
        return []

    if not skills:
        return []

    units = _split_evidence_units(normalized_text)

    requirements: dict[int, ParsedSkillRequirement] = {}

    for skill in skills:
        normalized_skill = normalize_for_matching(
            skill.normalized_name,
        )

        if not normalized_skill:
            continue

        for index, unit in enumerate(units):
            normalized_unit = normalize_for_matching(unit)

            if not _contains_phrase(
                normalized_unit,
                normalized_skill,
            ):
                continue

            required_section, preferred_section = _section_context(
                units,
                index,
            )

            is_required, importance_weight = _classify_requirement(
                unit,
                required_section,
                preferred_section,
            )

            candidate = ParsedSkillRequirement(
                skill=skill,
                is_required=is_required,
                importance_weight=importance_weight,
                evidence_text=unit[:500],
            )

            existing = requirements.get(skill.id)

            if existing is None:
                requirements[skill.id] = candidate
                continue

            if candidate.importance_weight > existing.importance_weight:
                requirements[skill.id] = candidate

    return sorted(
        requirements.values(),
        key=lambda item: (
            not item.is_required,
            -item.importance_weight,
            item.skill.normalized_name,
        ),
    )


def parse_job_description(
    db: Session,
    raw_text: str,
) -> list[ParsedSkillRequirement]:
    """
    Database-backed adapter around the pure parser.

    The database is responsible only for supplying the active
    skill catalog. The extraction itself remains deterministic.
    """

    skills = db.scalars(
        select(Skill).where(
            Skill.is_active.is_(True),
        )
    ).all()

    return extract_skill_requirements(
        raw_text=raw_text,
        skills=list(skills),
    )