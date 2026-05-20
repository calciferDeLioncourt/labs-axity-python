"""
Configuración global tests.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database.database import Base
from app.dependencies.database_dependency import get_db
from app.main import app

# SQLite temporal testing
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"


# Engine testing
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={
        "check_same_thread": False,
    },
    poolclass=StaticPool,
)


# Session testing
TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# Crear tablas testing
Base.metadata.create_all(bind=engine)


def override_get_db():
    """
    Override dependencia DB.
    """

    db = TestingSessionLocal()

    try:

        yield db

    finally:

        db.close()


# Override dependency
app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
def client() -> TestClient:
    """
    Cliente testing FastAPI.
    """

    return TestClient(app)
