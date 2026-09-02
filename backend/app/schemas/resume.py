from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ResumeVersionResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int
    version_number: int
    extraction_status: str
    created_at: datetime


class ResumeResponse(BaseModel):
    model_config = ConfigDict(
        from_attributes=True,
    )

    id: int
    title: str
    original_filename: str
    file_type: str
    current_version_id: int | None
    created_at: datetime
    updated_at: datetime
    versions: list[ResumeVersionResponse]


class ResumeTextResponse(BaseModel):
    resume_id: int
    version_id: int
    version_number: int
    extracted_text: str


class ResumeSectionResponse(BaseModel):
    name: str
    text: str


class ResumeSectionsResponse(BaseModel):
    resume_id: int
    version_id: int
    sections: list[ResumeSectionResponse]


class ResumeSkillResponse(BaseModel):
    skill_id: int
    name: str
    category: str
    evidence_text: str | None
    evidence_source: str
    confidence: int


class ResumeSkillsResponse(BaseModel):
    resume_id: int
    version_id: int
    skills: list[ResumeSkillResponse]

class ResumeEducationResponse(BaseModel):
    id: int
    institution: str
    degree: str | None
    field_of_study: str | None
    start_year: int | None
    end_year: int | None
    grade: str | None
    description: str | None
    evidence_text: str | None


class ResumeExperienceResponse(BaseModel):
    id: int
    company: str
    role: str | None
    location: str | None
    start_date: str | None
    end_date: str | None
    description: str | None
    evidence_text: str | None


class ResumeProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None
    technologies: list[str]
    project_url: str | None
    start_date: str | None
    end_date: str | None
    evidence_text: str | None


class StructuredResumeResponse(BaseModel):
    resume_id: int
    version_id: int
    version_number: int
    education: list[ResumeEducationResponse]
    experience: list[ResumeExperienceResponse]
    projects: list[ResumeProjectResponse]
