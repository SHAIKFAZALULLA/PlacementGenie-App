from dataclasses import dataclass

import spacy
from spacy.matcher import PhraseMatcher

from app.data.skill_taxonomy import SKILL_TAXONOMY


@dataclass(frozen=True)
class ExtractedSkill:
    canonical_name: str
    category: str
    evidence_text: str
    evidence_source: str
    confidence: int


class SkillExtractor:
    def __init__(self) -> None:
        self.nlp = spacy.blank("en")

        # We disabled the dependency parser because it is not
        # required for phrase-based skill extraction.
        # The sentencizer provides the sentence boundaries needed
        # for evidence extraction.
        if "sentencizer" not in self.nlp.pipe_names:
            self.nlp.add_pipe(
                "sentencizer",
            )

        self.matcher = PhraseMatcher(
            self.nlp.vocab,
            attr="LOWER",
        )

        for skill in SKILL_TAXONOMY:
            patterns = [
                self.nlp.make_doc(alias)
                for alias in skill.aliases
            ]

            self.matcher.add(
                skill.name,
                patterns,
            )

    def extract(
        self,
        text: str,
        evidence_source: str = "resume",
    ) -> list[ExtractedSkill]:
        if not text.strip():
            return []

        doc = self.nlp(text)

        matches = self.matcher(doc)

        extracted: dict[str, ExtractedSkill] = {}

        for match_id, start, end in matches:
            canonical_name = self.nlp.vocab.strings[
                match_id
            ]

            matched_text = doc[start:end].text

            category = self._get_category(
                canonical_name,
            )

            evidence = self._build_evidence(
                doc,
                start,
                end,
            )

            confidence = self._calculate_confidence(
                matched_text=matched_text,
                canonical_name=canonical_name,
                evidence=evidence,
            )

            if canonical_name not in extracted:
                extracted[canonical_name] = ExtractedSkill(
                    canonical_name=canonical_name,
                    category=category,
                    evidence_text=evidence,
                    evidence_source=evidence_source,
                    confidence=confidence,
                )

        return sorted(
            extracted.values(),
            key=lambda item: (
                item.category,
                item.canonical_name.lower(),
            ),
        )

    @staticmethod
    def _get_category(
        canonical_name: str,
    ) -> str:
        for skill in SKILL_TAXONOMY:
            if skill.name == canonical_name:
                return skill.category

        return "technical"

    @staticmethod
    def _build_evidence(
        doc,
        start: int,
        end: int,
    ) -> str:
        sentence = doc[start:end].sent

        evidence = sentence.text.strip()

        max_length = 500

        if len(evidence) > max_length:
            evidence = (
                evidence[:max_length]
                .rstrip()
            )

        return evidence

    @staticmethod
    def _calculate_confidence(
        matched_text: str,
        canonical_name: str,
        evidence: str,
    ) -> int:
        confidence = 70

        normalized_match = (
            matched_text.strip().lower()
        )

        normalized_canonical = (
            canonical_name.strip().lower()
        )

        if normalized_match == normalized_canonical:
            confidence += 15

        if len(evidence) >= 20:
            confidence += 10

        if len(evidence) >= 80:
            confidence += 5

        return min(confidence, 100)


_skill_extractor: SkillExtractor | None = None


def get_skill_extractor() -> SkillExtractor:
    global _skill_extractor

    if _skill_extractor is None:
        _skill_extractor = SkillExtractor()

    return _skill_extractor


def extract_skills(
    text: str,
    evidence_source: str = "resume",
) -> list[ExtractedSkill]:
    extractor = get_skill_extractor()

    return extractor.extract(
        text,
        evidence_source=evidence_source,
    )