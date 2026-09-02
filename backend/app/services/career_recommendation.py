from __future__ import annotations

from dataclasses import dataclass

from app.data.career_profiles import CAREER_PROFILES, CareerProfileDefinition
from app.schemas.career import CareerProfile, CareerRecommendation, CareerRecommendationResponse


@dataclass(frozen=True)
class _CandidateSkill:
    name: str
    confidence: int


def _normalise(value: str) -> str:
    return " ".join(value.casefold().strip().split())


def _score_profile(profile: CareerProfileDefinition, candidate: list[_CandidateSkill]) -> tuple[float, list[str], list[str]]:
    candidate_map = {_normalise(item.name): max(0, min(100, item.confidence)) for item in candidate}
    total_weight = sum(profile.skills.values())
    earned = 0.0
    matched: list[str] = []
    missing: list[str] = []

    for skill, weight in profile.skills.items():
        confidence = candidate_map.get(skill, 0)
        earned += weight * confidence / 100
        if confidence > 0:
            matched.append(skill)
        else:
            missing.append(skill)

    score = earned / total_weight * 100 if total_weight else 0.0
    return round(score, 2), matched, missing


def _to_schema(profile: CareerProfileDefinition) -> CareerProfile:
    return CareerProfile(
        name=profile.name,
        normalized_name=_normalise(profile.name),
        category=profile.category,
        description=profile.description,
        skills=dict(profile.skills),
    )


def recommend_careers(candidate_skills: list[tuple[str, int]], *, limit: int = 5) -> list[CareerRecommendation]:
    candidate = [_CandidateSkill(name=name, confidence=confidence) for name, confidence in candidate_skills]
    recommendations: list[CareerRecommendation] = []

    for profile in CAREER_PROFILES:
        score, matched, missing = _score_profile(profile, candidate)
        if matched:
            explanation = (
                f"Your resume evidence matches {len(matched)} of {len(profile.skills)} "
                f"profile skills; the current weighted fit is {score:.2f}%."
            )
        else:
            explanation = "No profile skills were detected in the current resume."
        recommendations.append(
            CareerRecommendation(
                career=_to_schema(profile),
                score=score,
                matched_skills=matched,
                missing_skills=missing,
                explanation=explanation,
            )
        )

    recommendations.sort(key=lambda item: (-item.score, item.career.name.casefold()))
    return recommendations[: max(1, min(limit, len(recommendations)))]
