from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class ResumeVersion(Base):
    __tablename__ = "resume_versions"

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    resume_id: Mapped[int] = mapped_column(
        ForeignKey(
            "resumes.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    version_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    extracted_text: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    extraction_status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="pending",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    resume = relationship(
        "Resume",
        back_populates="versions",
        foreign_keys=[resume_id],
    )

    education_entries = relationship(
        "ResumeEducation",
        back_populates="resume_version",
        cascade="all, delete-orphan",
    )

    experience_entries = relationship(
        "ResumeExperience",
        back_populates="resume_version",
        cascade="all, delete-orphan",
    )

    project_entries = relationship(
        "ResumeProject",
        back_populates="resume_version",
        cascade="all, delete-orphan",
    )