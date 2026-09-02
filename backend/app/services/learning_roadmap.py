from __future__ import annotations

from app.schemas.learning_roadmap import (
    LearningRoadmap,
    LearningStep,
    SkillLearningRoadmap,
)
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.schemas.skill_gap import SkillGapAnalysis


_LEARNING_PATHS: dict[str, list[tuple[str, str, str]]] = {
    "python": [
        (
            "Python Fundamentals",
            "Strengthen Python syntax, data structures, functions, and modules.",
            "Build a small command-line application using clean Python modules.",
        ),
        (
            "Object-Oriented Python",
            "Understand classes, inheritance, composition, and reusable components.",
            "Build a small Python application using classes and composition.",
        ),
        (
            "Python Backend Development",
            "Apply Python to backend development and API-oriented applications.",
            "Build a REST API using Python and FastAPI.",
        ),
    ],
    "fastapi": [
        (
            "FastAPI Fundamentals",
            "Understand routing, request validation, response models, and dependency injection.",
            "Build a CRUD API with FastAPI and Pydantic.",
        ),
        (
            "FastAPI Database Integration",
            "Connect FastAPI applications to a relational database using SQLAlchemy.",
            "Build a FastAPI application backed by PostgreSQL.",
        ),
        (
            "API Security",
            "Understand authentication, authorization, and protected API endpoints.",
            "Add JWT authentication and protected routes to a FastAPI project.",
        ),
    ],
    "postgresql": [
        (
            "PostgreSQL Fundamentals",
            "Understand relational tables, keys, constraints, and SQL queries.",
            "Design and create a normalized PostgreSQL database.",
        ),
        (
            "Advanced SQL",
            "Use joins, aggregation, subqueries, indexes, and transactions effectively.",
            "Build reporting queries over a multi-table PostgreSQL database.",
        ),
        (
            "Application Integration",
            "Connect PostgreSQL to an application through an ORM.",
            "Build a Python application using SQLAlchemy and PostgreSQL.",
        ),
    ],
    "sql": [
        (
            "SQL Fundamentals",
            "Understand SELECT, INSERT, UPDATE, DELETE, filtering, and sorting.",
            "Create a small relational database and perform CRUD operations.",
        ),
        (
            "SQL Joins and Aggregation",
            "Work confidently with joins, grouping, aggregation, and subqueries.",
            "Build analytical queries across multiple related tables.",
        ),
        (
            "Database Design",
            "Understand normalization, keys, constraints, and indexing.",
            "Design a normalized database for a real-world application.",
        ),
    ],
    "javascript": [
        (
            "JavaScript Fundamentals",
            "Understand variables, functions, objects, arrays, and control flow.",
            "Build an interactive browser application using JavaScript.",
        ),
        (
            "Modern JavaScript",
            "Use modules, promises, async/await, and modern language features.",
            "Build an asynchronous application that consumes a REST API.",
        ),
        (
            "Frontend Application Development",
            "Apply JavaScript to component-based frontend development.",
            "Build a small frontend application connected to a backend API.",
        ),
    ],
    "typescript": [
        (
            "TypeScript Fundamentals",
            "Understand types, interfaces, unions, generics, and type inference.",
            "Convert a small JavaScript application to TypeScript.",
        ),
        (
            "Typed Application Design",
            "Use interfaces and reusable types to design maintainable applications.",
            "Create typed models for a frontend application.",
        ),
        (
            "API Integration",
            "Use TypeScript types when consuming backend APIs.",
            "Build a typed frontend client for a REST API.",
        ),
    ],
    "react": [
        (
            "React Fundamentals",
            "Understand components, props, state, and rendering.",
            "Build a multi-component React application.",
        ),
        (
            "React State and Data Flow",
            "Manage application state and asynchronous data fetching.",
            "Build a React dashboard that consumes a REST API.",
        ),
        (
            "Production React",
            "Structure reusable components and handle loading and error states.",
            "Build a complete responsive dashboard with reusable components.",
        ),
    ],
    "docker": [
        (
            "Docker Fundamentals",
            "Understand images, containers, Dockerfiles, and container lifecycle.",
            "Containerize a small backend application.",
        ),
        (
            "Multi-Container Applications",
            "Understand networking, volumes, and multi-service environments.",
            "Run an application and PostgreSQL using Docker Compose.",
        ),
        (
            "Containerized Deployment",
            "Prepare applications for repeatable deployment using containers.",
            "Create a production-oriented container configuration.",
        ),
    ],
    "aws": [
        (
            "AWS Fundamentals",
            "Understand core AWS concepts, services, regions, and security.",
            "Create a basic AWS environment and explore core services.",
        ),
        (
            "Compute and Storage",
            "Understand EC2, S3, and basic cloud deployment concepts.",
            "Deploy a small backend application and store an object in S3.",
        ),
        (
            "Cloud Networking",
            "Understand basic VPC, networking, and security concepts.",
            "Design a basic cloud network for a backend application.",
        ),
    ],
    "git": [
        (
            "Git Fundamentals",
            "Understand repositories, commits, branches, and merges.",
            "Create a repository and manage a feature using a branch.",
        ),
        (
            "Collaborative Git",
            "Understand pull requests, rebasing, conflict resolution, and remote workflows.",
            "Collaborate on a project using branches and pull requests.",
        ),
        (
            "Git Workflow",
            "Apply a consistent version-control workflow to software projects.",
            "Use a structured Git workflow throughout a complete project.",
        ),
    ],
}


_GENERIC_PATH = [
    (
        "Fundamentals",
        "Build a strong foundation in the missing skill and understand its core concepts.",
        "Create a small practical project demonstrating the fundamental concepts.",
    ),
    (
        "Applied Practice",
        "Apply the skill to realistic development tasks and common workflows.",
        "Build a practical feature using the skill in a small application.",
    ),
    (
        "Project Integration",
        "Use the skill in an end-to-end project and demonstrate practical proficiency.",
        "Build and document a portfolio-ready project using the skill.",
    ),
]


def _normalize_skill_name(skill_name: str) -> str:
    return skill_name.casefold().strip()


def _build_reason(
    *,
    is_required: bool,
    severity: str,
) -> str:
    if severity == "critical":
        return "Critical required skill missing from the resume."

    if severity == "high":
        return "High-priority required skill missing from the resume."

    if severity == "moderate":
        return "Moderate-priority preferred skill missing from the resume."

    if is_required:
        return "Required skill missing from the resume."

    return "Preferred skill missing from the resume."


def build_learning_roadmap(
    analysis: SkillGapAnalysis,
) -> LearningRoadmap:
    """
    Build a deterministic learning roadmap from missing skills.

    Matched skills are excluded because the roadmap is intended
    to address the candidate's current skill gaps.
    """

    missing_items = [
        item
        for item in analysis.gaps
        if not item.matched
    ]

    missing_items.sort(
        key=lambda item: (
            -item.importance_weight,
            not item.is_required,
            item.skill_name.casefold(),
        )
    )

    roadmaps: list[SkillLearningRoadmap] = []

    for item in missing_items:
        normalized_name = _normalize_skill_name(
            item.skill_name,
        )

        path = _LEARNING_PATHS.get(
            normalized_name,
            _GENERIC_PATH,
        )

        steps = [
            LearningStep(
                order=index,
                topic=topic,
                objective=objective,
                project_task=project_task,
            )
            for index, (
                topic,
                objective,
                project_task,
            ) in enumerate(path, start=1)
        ]

        roadmaps.append(
            SkillLearningRoadmap(
                skill_id=item.skill_id,
                skill_name=item.skill_name,
                priority=item.importance_weight,
                severity=item.severity,
                is_required=item.is_required,
                reason=_build_reason(
                    is_required=item.is_required,
                    severity=item.severity,
                ),
                steps=steps,
            )
        )

    return LearningRoadmap(
        total_missing_skills=len(roadmaps),
        roadmaps=roadmaps,
    )