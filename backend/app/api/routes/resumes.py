import json
from pathlib import Path
from typing import Annotated

from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile,
    status,
)
from sqlalchemy import func, select
from sqlalchemy.orm import Session, selectinload

from app.api.dependencies import CurrentUser
from app.db.session import get_db
from app.models.resume import Resume
from app.models.resume_skill import ResumeSkill
from app.models.resume_education import ResumeEducation
from app.models.resume_experience import ResumeExperience
from app.models.resume_project import ResumeProject
from app.models.resume_version import ResumeVersion
from app.models.skill import Skill
from app.schemas.resume import (
    ResumeResponse,
    ResumeSectionResponse,
    ResumeSectionsResponse,
    ResumeSkillResponse,
    ResumeSkillsResponse,
    ResumeTextResponse,
    ResumeEducationResponse,
    ResumeExperienceResponse,
    ResumeProjectResponse,
    StructuredResumeResponse,
)
from app.services.file_storage import save_upload
from app.services.resume_parser import extract_resume_text
from app.services.resume_sections import detect_resume_sections
from app.services.skill_extractor import extract_skills
from app.services.skill_persistence import persist_resume_skills
from app.services.structured_resume_extractor import extract_structured_resume
from app.services.structured_resume_persistence import persist_structured_resume


router = APIRouter(
    prefix="/resumes",
    tags=["Resumes"],
)


ALLOWED_CONTENT_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
}


@router.post(
    "/upload",
    response_model=ResumeResponse,
    status_code=status.HTTP_201_CREATED,
)
async def upload_resume(
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
    file: Annotated[UploadFile, File(...)],
) -> Resume:
    """
    Upload a PDF or DOCX resume, extract its text, detect skills,
    and persist the resume and extracted skills.

    The uploaded file belongs exclusively to the authenticated user.
    """

    if file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=(
                "Only PDF and DOCX resumes are supported."
            ),
        )

    if not file.filename:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A filename is required.",
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=(
                "Only PDF and DOCX resumes are supported."
            ),
        )

    storage_path: str | None = None

    try:
        storage_path, _ = await save_upload(file)

        extracted_text = extract_resume_text(
            storage_path,
            extension.lstrip("."),
        )

    except ValueError as exc:
        if storage_path:
            try:
                Path(storage_path).unlink(
                    missing_ok=True,
                )
            except OSError:
                pass

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        if storage_path:
            try:
                Path(storage_path).unlink(
                    missing_ok=True,
                )
            except OSError:
                pass

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=(
                "Unable to process the uploaded resume."
            ),
        ) from exc

    if not extracted_text.strip():
        if storage_path:
            try:
                Path(storage_path).unlink(
                    missing_ok=True,
                )
            except OSError:
                pass

        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=(
                "No readable text was found in the resume. "
                "Scanned or image-only PDFs are not supported yet."
            ),
        )

    title = Path(file.filename).stem[:200]

    try:
        resume = Resume(
            user_id=current_user.id,
            title=title,
            original_filename=file.filename,
            file_type=extension.lstrip("."),
            storage_path=storage_path,
        )

        db.add(resume)
        db.flush()

        latest_version_number = db.scalar(
            select(
                func.coalesce(
                    func.max(
                        ResumeVersion.version_number
                    ),
                    0,
                )
            ).where(
                ResumeVersion.resume_id == resume.id
            )
        )

        version = ResumeVersion(
            resume_id=resume.id,
            version_number=(
                int(latest_version_number or 0) + 1
            ),
            extracted_text=extracted_text,
            extraction_status="completed",
        )

        db.add(version)
        db.flush()

        resume.current_version_id = version.id

        extracted_skills = extract_skills(
            extracted_text,
            evidence_source="resume",
        )

        persist_resume_skills(
            db=db,
            resume_version_id=version.id,
            extracted_skills=extracted_skills,
        )

        structured_resume = extract_structured_resume(
            extracted_text,
        )

        persist_structured_resume(
            db=db,
            resume_version_id=version.id,
            structured=structured_resume,
        )

        db.commit()

        db.refresh(resume)

        return resume

    except Exception as exc:
        db.rollback()

        if storage_path:
            try:
                Path(storage_path).unlink(
                    missing_ok=True,
                )
            except OSError:
                pass

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=(
                "An error occurred while saving the resume."
            ),
        ) from exc


@router.get(
    "",
    response_model=list[ResumeResponse],
)
def list_resumes(
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> list[Resume]:
    """
    Return all resumes belonging to the authenticated user.
    """

    statement = (
        select(Resume)
        .options(
            selectinload(Resume.versions),
        )
        .where(
            Resume.user_id == current_user.id,
        )
        .order_by(
            Resume.created_at.desc(),
        )
    )

    return list(
        db.scalars(statement).unique().all()
    )


@router.get(
    "/{resume_id}/text",
    response_model=ResumeTextResponse,
)
def get_resume_text(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> ResumeTextResponse:
    """
    Return the extracted text of the current resume version.
    """

    resume = db.scalar(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == current_user.id,
        )
    )

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found.",
        )

    if resume.current_version_id is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume has no processed version.",
        )

    version = db.scalar(
        select(ResumeVersion).where(
            ResumeVersion.id
            == resume.current_version_id,
        )
    )

    if version is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume version not found.",
        )

    return ResumeTextResponse(
        resume_id=resume.id,
        version_id=version.id,
        version_number=version.version_number,
        extracted_text=version.extracted_text,
    )


@router.get(
    "/{resume_id}/sections",
    response_model=ResumeSectionsResponse,
)
def get_resume_sections(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> ResumeSectionsResponse:
    """
    Detect and return the logical sections of the current resume.
    """

    resume = db.scalar(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == current_user.id,
        )
    )

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found.",
        )

    if resume.current_version_id is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume has no processed version.",
        )

    version = db.scalar(
        select(ResumeVersion).where(
            ResumeVersion.id
            == resume.current_version_id,
        )
    )

    if version is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume version not found.",
        )

    sections = detect_resume_sections(
        version.extracted_text,
    )

    return ResumeSectionsResponse(
        resume_id=resume.id,
        version_id=version.id,
        sections=[
            ResumeSectionResponse(
                name=section.name,
                text=section.text,
            )
            for section in sections
        ],
    )


@router.get(
    "/{resume_id}/skills",
    response_model=ResumeSkillsResponse,
)
def get_resume_skills(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> ResumeSkillsResponse:
    """
    Return the canonical skills extracted from the current
    resume version, including evidence and extraction confidence.
    """

    resume = db.scalar(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == current_user.id,
        )
    )

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found.",
        )

    if resume.current_version_id is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume has no processed version.",
        )

    statement = (
        select(
            ResumeSkill,
            Skill,
        )
        .join(
            Skill,
            Skill.id == ResumeSkill.skill_id,
        )
        .where(
            ResumeSkill.resume_version_id
            == resume.current_version_id,
        )
        .order_by(
            Skill.category.asc(),
            Skill.name.asc(),
        )
    )

    rows = db.execute(statement).all()

    return ResumeSkillsResponse(
        resume_id=resume.id,
        version_id=resume.current_version_id,
        skills=[
            ResumeSkillResponse(
                skill_id=resume_skill.skill_id,
                name=skill.name,
                category=skill.category,
                evidence_text=resume_skill.evidence_text,
                evidence_source=(
                    resume_skill.evidence_source
                ),
                confidence=resume_skill.confidence,
            )
            for resume_skill, skill in rows
        ],
    )

@router.get(
    "/{resume_id}/structured",
    response_model=StructuredResumeResponse,
)
def get_structured_resume(
    resume_id: int,
    current_user: CurrentUser,
    db: Annotated[Session, Depends(get_db)],
) -> StructuredResumeResponse:
    """Return structured education, experience and project data."""

    resume = db.scalar(
        select(Resume).where(
            Resume.id == resume_id,
            Resume.user_id == current_user.id,
        )
    )

    if resume is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found.",
        )

    if resume.current_version_id is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume has no processed version.",
        )

    version = db.scalar(
        select(ResumeVersion).where(
            ResumeVersion.id == resume.current_version_id,
        )
    )

    if version is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume version not found.",
        )

    education = list(
        db.scalars(
            select(ResumeEducation)
            .where(
                ResumeEducation.resume_version_id == version.id,
            )
            .order_by(ResumeEducation.id.asc())
        ).all()
    )

    experience = list(
        db.scalars(
            select(ResumeExperience)
            .where(
                ResumeExperience.resume_version_id == version.id,
            )
            .order_by(ResumeExperience.id.asc())
        ).all()
    )

    projects = list(
        db.scalars(
            select(ResumeProject)
            .where(
                ResumeProject.resume_version_id == version.id,
            )
            .order_by(ResumeProject.id.asc())
        ).all()
    )

    return StructuredResumeResponse(
        resume_id=resume.id,
        version_id=version.id,
        version_number=version.version_number,
        education=[
            ResumeEducationResponse(
                id=item.id,
                institution=item.institution,
                degree=item.degree,
                field_of_study=item.field_of_study,
                start_year=item.start_year,
                end_year=item.end_year,
                grade=item.grade,
                description=item.description,
                evidence_text=item.evidence_text,
            )
            for item in education
        ],
        experience=[
            ResumeExperienceResponse(
                id=item.id,
                company=item.company,
                role=item.role,
                location=item.location,
                start_date=item.start_date,
                end_date=item.end_date,
                description=item.description,
                evidence_text=item.evidence_text,
            )
            for item in experience
        ],
        projects=[
            ResumeProjectResponse(
                id=item.id,
                name=item.name,
                description=item.description,
                technologies=(
                    json.loads(item.technologies)
                    if item.technologies
                    else []
                ),
                project_url=item.project_url,
                start_date=item.start_date,
                end_date=item.end_date,
                evidence_text=item.evidence_text,
            )
            for item in projects
        ],
    )
