from dataclasses import dataclass

from app.models.job_required_skill import JobRequiredSkill
from app.models.resume_skill import ResumeSkill
from app.schemas.skill_gap import (
    SkillGapAnalysis,
    SkillGapItem,
)


@dataclass(frozen=True)
class _ResumeSkillData:
    skill_id: int
    confidence: int
    evidence_text: str | None


def _severity(
    *,
    is_required: bool,
    importance_weight: int,
) -> str:
    if is_required and importance_weight >= 5:
        return "critical"

    if is_required:
        return "high"

    if importance_weight >= 3:
        return "moderate"

    return "low"


def analyze_skill_gaps(
    job_requirements: list[JobRequiredSkill],
    resume_skills: list[ResumeSkill],
) -> SkillGapAnalysis:
    """
    Compare the skills required by a job description against
    the canonical skills extracted from a resume.

    This function is deliberately deterministic and database-free.
    """

    resume_skill_map: dict[int, _ResumeSkillData] = {}

    for resume_skill in resume_skills:
        existing = resume_skill_map.get(
            resume_skill.skill_id,
        )

        candidate = _ResumeSkillData(
            skill_id=resume_skill.skill_id,
            confidence=resume_skill.confidence,
            evidence_text=resume_skill.evidence_text,
        )

        if existing is None:
            resume_skill_map[
                resume_skill.skill_id
            ] = candidate
            continue

        # If the same canonical skill appears more than once,
        # retain the strongest evidence.
        if candidate.confidence > existing.confidence:
            resume_skill_map[
                resume_skill.skill_id
            ] = candidate

    gaps: list[SkillGapItem] = []

    matched_skills = 0
    missing_skills = 0

    matched_required_skills = 0
    total_required_skills = 0

    matched_preferred_skills = 0
    total_preferred_skills = 0

    seen_requirement_skill_ids: set[int] = set()

    for requirement in job_requirements:
        skill = requirement.skill

        # Avoid double-counting the same canonical skill if a
        # malformed or duplicate requirement list contains it twice.
        if skill.id in seen_requirement_skill_ids:
            continue

        seen_requirement_skill_ids.add(skill.id)

        resume_skill = resume_skill_map.get(skill.id)

        matched = resume_skill is not None

        confidence = (
            resume_skill.confidence
            if resume_skill is not None
            else 0
        )

        resume_evidence = (
            resume_skill.evidence_text
            if resume_skill is not None
            else None
        )

        if requirement.is_required:
            total_required_skills += 1
        else:
            total_preferred_skills += 1

        if matched:
            matched_skills += 1

            if requirement.is_required:
                matched_required_skills += 1
            else:
                matched_preferred_skills += 1
        else:
            missing_skills += 1

        gaps.append(
            SkillGapItem(
                skill_id=skill.id,
                skill_name=skill.name,
                normalized_name=skill.normalized_name,
                is_required=requirement.is_required,
                importance_weight=requirement.importance_weight,
                matched=matched,
                confidence=confidence,
                resume_evidence=resume_evidence,
                job_evidence=requirement.evidence_text,
                severity=_severity(
                    is_required=requirement.is_required,
                    importance_weight=requirement.importance_weight,
                ),
            )
        )

    total_skills = len(gaps)

    required_coverage_percent = (
        (
            matched_required_skills
            / total_required_skills
        )
        * 100
        if total_required_skills
        else 100.0
    )

    preferred_coverage_percent = (
        (
            matched_preferred_skills
            / total_preferred_skills
        )
        * 100
        if total_preferred_skills
        else 100.0
    )

    overall_coverage_percent = (
        (matched_skills / total_skills) * 100
        if total_skills
        else 100.0
    )

    return SkillGapAnalysis(
        total_skills=total_skills,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        total_required_skills=total_required_skills,
        matched_required_skills=matched_required_skills,
        total_preferred_skills=total_preferred_skills,
        matched_preferred_skills=matched_preferred_skills,
        required_coverage_percent=round(
            required_coverage_percent,
            2,
        ),
        preferred_coverage_percent=round(
            preferred_coverage_percent,
            2,
        ),
        overall_coverage_percent=round(
            overall_coverage_percent,
            2,
        ),
        gaps=gaps,
    )