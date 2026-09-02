from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from app.models.job_required_skill import JobRequiredSkill
from app.models.resume_skill import ResumeSkill


@dataclass(frozen=True)
class ATSMatchResult:
    skill_id: int
    skill_name: str
    normalized_name: str

    is_required: bool
    importance_weight: int

    matched: bool
    confidence: int

    evidence_text: str | None
    evidence_source: str | None


@dataclass(frozen=True)
class ATSAnalysisResult:
    score: float

    matched_required_count: int
    total_required_count: int

    matched_preferred_count: int
    total_preferred_count: int

    matched_count: int
    total_count: int

    missing_required_skills: list[str]
    missing_preferred_skills: list[str]

    matches: list[ATSMatchResult]


def _clamp_confidence(value: int | None) -> int:
    if value is None:
        return 0

    return max(
        0,
        min(
            100,
            int(value),
        ),
    )


def _build_resume_skill_index(
    resume_skills: Sequence[ResumeSkill],
) -> dict[int, ResumeSkill]:
    """
    Build a deterministic lookup by skill ID.

    If duplicate ResumeSkill records exist, retain the record
    with the highest confidence.
    """

    index: dict[int, ResumeSkill] = {}

    for resume_skill in resume_skills:
        existing = index.get(resume_skill.skill_id)

        if existing is None:
            index[resume_skill.skill_id] = resume_skill
            continue

        current_confidence = _clamp_confidence(
            resume_skill.confidence,
        )

        existing_confidence = _clamp_confidence(
            existing.confidence,
        )

        if current_confidence > existing_confidence:
            index[resume_skill.skill_id] = resume_skill

    return index


def calculate_ats_score(
    job_requirements: Sequence[JobRequiredSkill],
    resume_skills: Sequence[ResumeSkill],
) -> ATSAnalysisResult:
    """
    Calculate an explainable ATS compatibility score.

    The score is based only on actual job requirements and
    actual resume skill evidence.

    Required skills receive greater weight than preferred skills.
    ResumeSkill.confidence determines the strength of a match.

    No random values, external LLM output, or keyword-count
    heuristics are used here.
    """

    if not job_requirements:
        return ATSAnalysisResult(
            score=0.0,
            matched_required_count=0,
            total_required_count=0,
            matched_preferred_count=0,
            total_preferred_count=0,
            matched_count=0,
            total_count=0,
            missing_required_skills=[],
            missing_preferred_skills=[],
            matches=[],
        )

    resume_index = _build_resume_skill_index(
        resume_skills,
    )

    matches: list[ATSMatchResult] = []

    total_weight = 0.0
    earned_weight = 0.0

    matched_required_count = 0
    total_required_count = 0

    matched_preferred_count = 0
    total_preferred_count = 0

    missing_required_skills: list[str] = []
    missing_preferred_skills: list[str] = []

    processed_skill_ids: set[int] = set()

    for requirement in job_requirements:
        skill = requirement.skill

        if skill is None:
            continue

        if skill.id in processed_skill_ids:
            continue

        processed_skill_ids.add(skill.id)

        weight = max(
            1,
            int(requirement.importance_weight),
        )

        total_weight += weight

        if requirement.is_required:
            total_required_count += 1
        else:
            total_preferred_count += 1

        resume_skill = resume_index.get(skill.id)

        if resume_skill is None:
            matched = False
            confidence = 0
            evidence_text = None
            evidence_source = None

            if requirement.is_required:
                missing_required_skills.append(
                    skill.name,
                )
            else:
                missing_preferred_skills.append(
                    skill.name,
                )

        else:
            confidence = _clamp_confidence(
                resume_skill.confidence,
            )

            matched = confidence > 0

            evidence_text = resume_skill.evidence_text
            evidence_source = resume_skill.evidence_source

            earned_weight += (
                weight * confidence / 100
            )

            if requirement.is_required:
                if matched:
                    matched_required_count += 1
            else:
                if matched:
                    matched_preferred_count += 1

        matches.append(
            ATSMatchResult(
                skill_id=skill.id,
                skill_name=skill.name,
                normalized_name=skill.normalized_name,
                is_required=requirement.is_required,
                importance_weight=weight,
                matched=matched,
                confidence=confidence,
                evidence_text=evidence_text,
                evidence_source=evidence_source,
            )
        )

    score = (
        earned_weight / total_weight * 100
        if total_weight > 0
        else 0.0
    )

    matched_count = sum(
        1
        for match in matches
        if match.matched
    )

    total_count = len(matches)

    return ATSAnalysisResult(
        score=round(score, 2),
        matched_required_count=matched_required_count,
        total_required_count=total_required_count,
        matched_preferred_count=matched_preferred_count,
        total_preferred_count=total_preferred_count,
        matched_count=matched_count,
        total_count=total_count,
        missing_required_skills=missing_required_skills,
        missing_preferred_skills=missing_preferred_skills,
        matches=matches,
    )