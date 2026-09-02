from collections.abc import Generator
from pathlib import Path
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app import models  # noqa: F401
from app.api.dependencies import CurrentUser
from app.db.base import Base
from app.db.session import get_db
from app.main import app


TEST_DATABASE_PREFIX = "test_placementgenie_"


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    database_path = (
        Path.cwd()
        / f"{TEST_DATABASE_PREFIX}{uuid4().hex}.db"
    )

    database_url = f"sqlite:///{database_path}"

    test_engine = create_engine(
        database_url,
        connect_args={"check_same_thread": False},
    )

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db() -> Generator[Session, None, None]:
        db = TestingSessionLocal()

        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.clear()
        test_engine.dispose()

        if database_path.exists():
            database_path.unlink()


@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    database_path = (
        Path.cwd()
        / f"{TEST_DATABASE_PREFIX}{uuid4().hex}.db"
    )

    database_url = f"sqlite:///{database_path}"

    test_engine = create_engine(
        database_url,
        connect_args={"check_same_thread": False},
    )

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
    )

    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()
        test_engine.dispose()

        if database_path.exists():
            database_path.unlink()