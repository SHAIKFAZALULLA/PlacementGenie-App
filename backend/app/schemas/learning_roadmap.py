from pydantic import BaseModel


class LearningStep(BaseModel):
    order: int
    topic: str
    objective: str
    project_task: str


class SkillLearningRoadmap(BaseModel):
    skill_id: int
    skill_name: str
    priority: int
    severity: str
    is_required: bool
    reason: str
    steps: list[LearningStep]


class LearningRoadmap(BaseModel):
    total_missing_skills: int
    roadmaps: list[SkillLearningRoadmap]
