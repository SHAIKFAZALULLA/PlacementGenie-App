from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    String,
    func,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class ResumeSkill(Base):
    __tablename__ = "resume_skills"

    __table_args__ = (
        UniqueConstraint(
            "resume_version_id",
            "skill_id",
            name="uq_resume_skills_version_skill",
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    resume_version_id: Mapped[int] = mapped_column(
        ForeignKey(
            "resume_versions.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    skill_id: Mapped[int] = mapped_column(
        ForeignKey(
            "skills.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    evidence_text: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )

    evidence_source: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default="resume",
    )

    confidence: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=100,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )