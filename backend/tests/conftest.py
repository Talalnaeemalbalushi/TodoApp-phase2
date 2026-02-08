import pytest
from jose import jwt
from sqlalchemy.pool import StaticPool
from sqlmodel import SQLModel, Session, create_engine

from app.config import settings
from app.models import Task  # noqa: F401 — register model in metadata

TEST_SECRET = settings.BETTER_AUTH_SECRET


@pytest.fixture(scope="session")
def engine():
    # StaticPool ensures all connections share the same in-memory database.
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)
    return engine


@pytest.fixture()
def session(engine):
    # Use a connection-level transaction so that commits inside
    # the repository are captured in a SAVEPOINT and the outer
    # transaction can be rolled back, keeping tests isolated.
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(bind=connection)

    yield session

    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture()
def user_a():
    return "user-a"


@pytest.fixture()
def user_b():
    return "user-b"


def mock_jwt(user_id: str) -> str:
    """Generate a valid JWT for testing. Returns 'Bearer <token>' header value."""
    payload = {"sub": user_id}
    token = jwt.encode(payload, TEST_SECRET, algorithm="HS256")
    return f"Bearer {token}"


@pytest.fixture()
def client(engine):
    """FastAPI TestClient with test isolation via nested transactions.

    Each test gets its own transaction that is rolled back afterwards,
    so data created in one test does not leak into the next.
    """
    from fastapi.testclient import TestClient

    from app.database import get_session
    from app.main import app

    connection = engine.connect()
    transaction = connection.begin()

    def _test_session():
        session = Session(bind=connection)
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_session] = _test_session
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    transaction.rollback()
    connection.close()
