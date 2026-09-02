from dataclasses import dataclass


@dataclass(frozen=True)
class CareerProfileDefinition:
    name: str
    category: str
    description: str
    skills: dict[str, int]


CAREER_PROFILES = (
    CareerProfileDefinition(
        name="Backend Developer",
        category="Software Development",
        description="Builds server-side applications, APIs, business logic, and data integrations.",
        skills={"python": 5, "fastapi": 4, "sql": 4, "postgresql": 4, "git": 3, "docker": 3},
    ),
    CareerProfileDefinition(
        name="Frontend Developer",
        category="Software Development",
        description="Builds responsive user interfaces and client-side applications.",
        skills={"javascript": 5, "typescript": 4, "react": 5, "html": 3, "css": 3, "git": 3},
    ),
    CareerProfileDefinition(
        name="Full Stack Developer",
        category="Software Development",
        description="Develops complete web applications across frontend, backend, APIs, and databases.",
        skills={"javascript": 4, "typescript": 3, "react": 4, "python": 4, "fastapi": 3, "sql": 4, "postgresql": 3, "git": 3, "docker": 3},
    ),
    CareerProfileDefinition(
        name="Data Analyst",
        category="Data",
        description="Uses data preparation, SQL, statistics, and visualization to support decisions.",
        skills={"sql": 5, "python": 4, "excel": 4, "pandas": 4, "statistics": 4, "power bi": 3},
    ),
    CareerProfileDefinition(
        name="Data Scientist",
        category="Data",
        description="Uses statistics, programming, machine learning, and experimentation to solve data problems.",
        skills={"python": 5, "pandas": 4, "numpy": 4, "statistics": 5, "scikit-learn": 4, "sql": 3, "machine learning": 5},
    ),
    CareerProfileDefinition(
        name="ML Engineer",
        category="Artificial Intelligence",
        description="Builds, deploys, and maintains machine-learning systems and model-serving pipelines.",
        skills={"python": 5, "machine learning": 5, "scikit-learn": 4, "docker": 4, "sql": 3, "git": 3, "aws": 3},
    ),
    CareerProfileDefinition(
        name="DevOps Engineer",
        category="Cloud & Infrastructure",
        description="Automates software delivery, infrastructure, deployment, observability, and reliability workflows.",
        skills={"linux": 5, "docker": 5, "git": 4, "aws": 4, "kubernetes": 4, "ci/cd": 5},
    ),
    CareerProfileDefinition(
        name="Cloud Engineer",
        category="Cloud & Infrastructure",
        description="Designs and operates scalable cloud infrastructure, networking, security, and services.",
        skills={"aws": 5, "linux": 4, "docker": 4, "networking": 4, "terraform": 4, "git": 3},
    ),
)
