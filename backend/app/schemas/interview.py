from pydantic import BaseModel, Field


class InterviewQuestion(BaseModel):
    id: str
    role: str
    category: str
    difficulty: str
    question: str
    focus_areas: list[str]


class InterviewPreparationRequest(BaseModel):
    role: str = Field(min_length=2, max_length=100)
    category: str | None = None
    difficulty: str | None = None
    limit: int = Field(default=10, ge=1, le=30)


class InterviewPreparationResponse(BaseModel):
    role: str
    questions: list[InterviewQuestion]


class InterviewAnswerRequest(BaseModel):
    question: InterviewQuestion
    answer: str = Field(min_length=1, max_length=5000)


class InterviewEvaluation(BaseModel):
    score: float = Field(ge=0, le=100)
    strengths: list[str]
    improvements: list[str]
    completeness: str
    recommendation: str
