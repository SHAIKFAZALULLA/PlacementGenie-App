"""Seed canonical skill catalog.

Revision ID: 0006_seed_canonical_skill_catalog
Revises: 0005_structured_resume_data
Create Date: 2026-08-25
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "0006_seed_canonical_skill_catalog"
down_revision: Union[str, Sequence[str], None] = (
    "0005_structured_resume_data"
)
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


SKILLS = (
    ("Python", "python", "programming"),
    ("Java", "java", "programming"),
    ("JavaScript", "javascript", "programming"),
    ("TypeScript", "typescript", "programming"),
    ("C", "c", "programming"),
    ("C++", "c++", "programming"),
    ("C#", "c#", "programming"),
    ("Go", "go", "programming"),
    ("Rust", "rust", "programming"),
    ("PHP", "php", "programming"),
    ("Ruby", "ruby", "programming"),
    ("Kotlin", "kotlin", "programming"),
    ("Swift", "swift", "programming"),

    ("FastAPI", "fastapi", "backend"),
    ("Django", "django", "backend"),
    ("Flask", "flask", "backend"),
    ("Node.js", "node.js", "backend"),
    ("Express.js", "express.js", "backend"),
    ("Spring Boot", "spring boot", "backend"),
    (".NET", ".net", "backend"),

    ("React", "react", "frontend"),
    ("Next.js", "next.js", "frontend"),
    ("Angular", "angular", "frontend"),
    ("Vue.js", "vue.js", "frontend"),
    ("HTML", "html", "frontend"),
    ("CSS", "css", "frontend"),
    ("Tailwind CSS", "tailwind css", "frontend"),

    ("PostgreSQL", "postgresql", "database"),
    ("MySQL", "mysql", "database"),
    ("SQLite", "sqlite", "database"),
    ("MongoDB", "mongodb", "database"),
    ("Redis", "redis", "database"),

    ("SQL", "sql", "database"),
    ("NoSQL", "nosql", "database"),

    ("Docker", "docker", "devops"),
    ("Kubernetes", "kubernetes", "devops"),
    ("Git", "git", "devops"),
    ("GitHub", "github", "devops"),
    ("GitLab", "gitlab", "devops"),
    ("CI/CD", "ci/cd", "devops"),
    ("Linux", "linux", "devops"),

    ("AWS", "aws", "cloud"),
    ("Microsoft Azure", "microsoft azure", "cloud"),
    ("Google Cloud", "google cloud", "cloud"),

    ("Machine Learning", "machine learning", "ai_ml"),
    ("Deep Learning", "deep learning", "ai_ml"),
    ("Natural Language Processing", "natural language processing", "ai_ml"),
    ("NLP", "nlp", "ai_ml"),
    ("Computer Vision", "computer vision", "ai_ml"),
    ("Scikit-learn", "scikit-learn", "ai_ml"),
    ("TensorFlow", "tensorflow", "ai_ml"),
    ("PyTorch", "pytorch", "ai_ml"),
    ("Pandas", "pandas", "data"),
    ("NumPy", "numpy", "data"),
    ("Matplotlib", "matplotlib", "data"),
    ("Seaborn", "seaborn", "data"),

    ("REST API", "rest api", "api"),
    ("GraphQL", "graphql", "api"),
    ("API Integration", "api integration", "api"),

    ("Data Structures", "data structures", "computer_science"),
    ("Algorithms", "algorithms", "computer_science"),
    ("Object-Oriented Programming", "object-oriented programming", "computer_science"),
    ("Operating Systems", "operating systems", "computer_science"),
    ("Computer Networks", "computer networks", "computer_science"),
    ("DBMS", "dbms", "computer_science"),

    ("Power BI", "power bi", "analytics"),
    ("Tableau", "tableau", "analytics"),
    ("Microsoft Excel", "microsoft excel", "analytics"),

    ("Figma", "figma", "design"),
)


def upgrade() -> None:
    """Seed the canonical catalog without duplicating existing skills."""
    for name, normalized_name, category in SKILLS:
        op.execute(
            sa.text(
                """
                INSERT INTO skills
                    (name, normalized_name, category, is_active)
                VALUES
                    (:name, :normalized_name, :category, TRUE)
                ON CONFLICT DO NOTHING
                """
            ).bindparams(
                name=name,
                normalized_name=normalized_name,
                category=category,
            )
        )


def downgrade() -> None:
    skills_table = sa.table(
        "skills",
        sa.column(
            "name",
            sa.String(length=100),
        ),
        sa.column(
            "normalized_name",
            sa.String(length=100),
        ),
    )

    connection = op.get_bind()

    normalized_names = [
        normalized_name
        for _, normalized_name, _ in SKILLS
    ]

    connection.execute(
        skills_table.delete().where(
            skills_table.c.normalized_name.in_(
                normalized_names,
            )
        )
    )