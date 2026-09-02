from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencies import CurrentUser
from app.schemas.interview import (
    InterviewAnswerRequest,
    InterviewEvaluation,
    InterviewPreparationRequest,
    InterviewPreparationResponse,
)
from app.services.interview_preparation import evaluate_answer, prepare_questions

router = APIRouter(prefix="/interview", tags=["Interview Preparation"])


@router.post("/prepare", response_model=InterviewPreparationResponse)
def prepare_interview(payload: InterviewPreparationRequest, current_user: CurrentUser) -> InterviewPreparationResponse:
    questions = prepare_questions(role=payload.role, category=payload.category, difficulty=payload.difficulty, limit=payload.limit)
    return InterviewPreparationResponse(role=payload.role, questions=questions)


@router.post("/evaluate", response_model=InterviewEvaluation)
def evaluate_interview_answer(payload: InterviewAnswerRequest, current_user: CurrentUser) -> InterviewEvaluation:
    return evaluate_answer(question=payload.question, answer=payload.answer)
