import time

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from jose import jwt

from app.auth import get_current_user
from app.config import settings

TEST_SECRET = settings.BETTER_AUTH_SECRET


# Minimal app just to test the auth dependency
@pytest.fixture()
def auth_app():
    app = FastAPI()

    @app.get("/api/{user_id}/test")
    def protected_route(user_id: str = None, current_user: str = None):
        # Manually invoke the dependency for direct testing
        pass

    # Use a real endpoint that exercises the dependency
    @app.get("/api/{user_id}/resource")
    def resource(verified: str = pytest.importorskip("fastapi").Depends(get_current_user)):
        return {"user_id": verified}

    return app


@pytest.fixture()
def auth_client():
    app = FastAPI()

    from fastapi import Depends as Dep

    @app.get("/api/{user_id}/resource")
    def resource(verified: str = Dep(get_current_user)):
        return {"user_id": verified}

    with TestClient(app) as c:
        yield c


def _make_token(user_id: str, secret: str = TEST_SECRET, **extra) -> str:
    payload = {"sub": user_id, **extra}
    return jwt.encode(payload, secret, algorithm="HS256")


def test_valid_token_returns_user_id(auth_client):
    token = _make_token("user-123")
    resp = auth_client.get(
        "/api/user-123/resource",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert resp.status_code == 200
    assert resp.json()["user_id"] == "user-123"


def test_missing_authorization_header_returns_401(auth_client):
    resp = auth_client.get("/api/user-123/resource")
    assert resp.status_code == 401


def test_malformed_token_returns_401(auth_client):
    resp = auth_client.get(
        "/api/user-123/resource",
        headers={"Authorization": "Bearer not-a-valid-jwt"},
    )
    assert resp.status_code == 401


def test_expired_token_returns_401(auth_client):
    token = _make_token("user-123", exp=int(time.time()) - 3600)
    resp = auth_client.get(
        "/api/user-123/resource",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert resp.status_code == 401


def test_wrong_secret_returns_401(auth_client):
    token = _make_token("user-123", secret="wrong-secret")
    resp = auth_client.get(
        "/api/user-123/resource",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert resp.status_code == 401


def test_user_id_mismatch_returns_403(auth_client):
    token = _make_token("user-a")
    resp = auth_client.get(
        "/api/user-b/resource",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert resp.status_code == 403


def test_token_without_sub_claim_returns_401(auth_client):
    # Token with no "sub" claim
    payload = {"name": "test"}
    token = jwt.encode(payload, TEST_SECRET, algorithm="HS256")
    resp = auth_client.get(
        "/api/user-123/resource",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert resp.status_code == 401
