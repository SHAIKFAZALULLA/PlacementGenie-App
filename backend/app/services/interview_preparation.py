from __future__ import annotations

import re

from app.data.interview_questions import INTERVIEW_QUESTIONS
from app.schemas.interview import InterviewEvaluation, InterviewQuestion


def _normalise(value: str) -> str:
    return " ".join(value.casefold().strip().split())


def prepare_questions(*, role: str, category: str | None = None, difficulty: str | None = None, limit: int = 10) -> list[InterviewQuestion]:
    role_norm = _normalise(role)
    rows = [q for q in INTERVIEW_QUESTIONS if _normalise(q.role) == role_norm]
    if not rows:
        rows = [q for q in INTERVIEW_QUESTIONS if role_norm in _normalise(q.role) or _normalise(q.role) in role_norm]
    if category:
        rows = [q for q in rows if q.category.casefold() == category.casefold()]
    if difficulty:
        rows = [q for q in rows if q.difficulty.casefold() == difficulty.casefold()]
    return [InterviewQuestion(id=q.id, role=q.role, category=q.category, difficulty=q.difficulty, question=q.question, focus_areas=list(q.focus_areas)) for q in rows[:limit]]


def evaluate_answer(*, question: InterviewQuestion, answer: str) -> InterviewEvaluation:
    text = answer.strip()
    words = re.findall(r"\b\w+\b", text)
    word_count = len(words)
    lower = text.casefold()
    focus_hits = sum(1 for area in question.focus_areas if area.casefold() in lower)
    structure_markers = sum(1 for marker in ("because", "for example", "however", "result", "impact", "learned") if marker in lower)
    length_score = min(35, word_count * 1.4)
    focus_score = min(45, focus_hits / max(1, len(question.focus_areas)) * 45)
    structure_score = min(20, structure_markers / 3 * 20)
    score = round(min(100, length_score + focus_score + structure_score), 2)

    strengths: list[str] = []
    improvements: list[str] = []
    if word_count >= 40:
        strengths.append("The answer provides enough detail to evaluate the reasoning.")
    else:
        improvements.append("Add more concrete detail and context.")
    if focus_hits:
        strengths.append("The answer addresses one or more expected focus areas.")
    else:
        improvements.append("Address the question's technical or behavioral focus areas explicitly.")
    if structure_markers:
        strengths.append("The answer contains some reasoning or outcome-oriented structure.")
    else:
        improvements.append("Use a clearer structure such as situation, action, and result where appropriate.")

    completeness = "strong" if score >= 75 else "adequate" if score >= 50 else "needs improvement"
    if not improvements:
        improvements.append("Add a measurable outcome or concrete example to make the answer more interview-ready.")
    recommendation = "Ready for another interview question." if score >= 75 else "Revise the answer and practice again."
    return InterviewEvaluation(score=score, strengths=strengths, improvements=improvements, completeness=completeness, recommendation=recommendation)
