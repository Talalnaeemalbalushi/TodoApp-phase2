"""Integration tests for all 6 task endpoints.

Covers CRUD (US1), completion toggle (US2), status filtering (US3),
and user isolation / auth errors (US4).
"""

from tests.conftest import mock_jwt

USER_A = "user-a"
USER_B = "user-b"
BASE = "/api/{user_id}/tasks"


def url(user_id: str = USER_A, task_id: int | None = None, suffix: str = "") -> str:
    path = BASE.format(user_id=user_id)
    if task_id is not None:
        path += f"/{task_id}"
    return path + suffix


def auth(user_id: str = USER_A) -> dict:
    return {"Authorization": mock_jwt(user_id)}


# ── US1: CRUD ────────────────────────────────────────────────────────────


class TestCreateTask:
    def test_create_returns_201_with_defaults(self, client):
        resp = client.post(
            url(), json={"title": "Buy milk"}, headers=auth()
        )
        assert resp.status_code == 201
        body = resp.json()
        assert body["title"] == "Buy milk"
        assert body["description"] is None
        assert body["completed"] is False
        assert body["user_id"] == USER_A
        assert "id" in body
        assert "created_at" in body
        assert "updated_at" in body

    def test_create_with_description(self, client):
        resp = client.post(
            url(),
            json={"title": "Read book", "description": "Chapter 5"},
            headers=auth(),
        )
        assert resp.status_code == 201
        assert resp.json()["description"] == "Chapter 5"

    def test_create_empty_title_returns_422(self, client):
        resp = client.post(url(), json={"title": ""}, headers=auth())
        assert resp.status_code == 422

    def test_create_missing_title_returns_422(self, client):
        resp = client.post(url(), json={}, headers=auth())
        assert resp.status_code == 422


class TestListTasks:
    def test_list_returns_empty_array(self, client):
        resp = client.get(url(), headers=auth())
        assert resp.status_code == 200
        assert resp.json() == []

    def test_list_returns_user_tasks(self, client):
        client.post(url(), json={"title": "t1"}, headers=auth())
        client.post(url(), json={"title": "t2"}, headers=auth())
        resp = client.get(url(), headers=auth())
        assert resp.status_code == 200
        assert len(resp.json()) == 2


class TestGetSingleTask:
    def test_get_existing_task(self, client):
        create = client.post(url(), json={"title": "my task"}, headers=auth())
        task_id = create.json()["id"]
        resp = client.get(url(task_id=task_id), headers=auth())
        assert resp.status_code == 200
        assert resp.json()["title"] == "my task"

    def test_get_nonexistent_returns_404(self, client):
        resp = client.get(url(task_id=99999), headers=auth())
        assert resp.status_code == 404


class TestUpdateTask:
    def test_update_title_and_description(self, client):
        create = client.post(url(), json={"title": "old"}, headers=auth())
        task_id = create.json()["id"]
        resp = client.put(
            url(task_id=task_id),
            json={"title": "new", "description": "added"},
            headers=auth(),
        )
        assert resp.status_code == 200
        assert resp.json()["title"] == "new"
        assert resp.json()["description"] == "added"

    def test_update_nonexistent_returns_404(self, client):
        resp = client.put(
            url(task_id=99999), json={"title": "nope"}, headers=auth()
        )
        assert resp.status_code == 404

    def test_update_empty_title_returns_422(self, client):
        create = client.post(url(), json={"title": "valid"}, headers=auth())
        task_id = create.json()["id"]
        resp = client.put(
            url(task_id=task_id), json={"title": ""}, headers=auth()
        )
        assert resp.status_code == 422


class TestDeleteTask:
    def test_delete_existing_task(self, client):
        create = client.post(url(), json={"title": "delete me"}, headers=auth())
        task_id = create.json()["id"]
        resp = client.delete(url(task_id=task_id), headers=auth())
        assert resp.status_code == 200
        assert resp.json()["detail"] == "Task deleted successfully"
        # Confirm it's gone
        get_resp = client.get(url(task_id=task_id), headers=auth())
        assert get_resp.status_code == 404

    def test_delete_nonexistent_returns_404(self, client):
        resp = client.delete(url(task_id=99999), headers=auth())
        assert resp.status_code == 404


# ── US4: Auth & User Isolation ───────────────────────────────────────────


class TestAuthErrors:
    def test_no_token_returns_401(self, client):
        resp = client.get(url())
        assert resp.status_code == 401

    def test_wrong_user_path_returns_403(self, client):
        # Token for USER_A, but accessing USER_B's path
        resp = client.get(url(user_id=USER_B), headers=auth(USER_A))
        assert resp.status_code == 403


class TestUserIsolation:
    def test_user_b_cannot_get_user_a_task(self, client):
        create = client.post(url(), json={"title": "private"}, headers=auth())
        task_id = create.json()["id"]
        # User B tries to access via their own path — task doesn't exist for them
        resp = client.get(url(user_id=USER_B, task_id=task_id), headers=auth(USER_B))
        assert resp.status_code == 404

    def test_user_b_cannot_update_user_a_task(self, client):
        create = client.post(url(), json={"title": "mine"}, headers=auth())
        task_id = create.json()["id"]
        resp = client.put(
            url(user_id=USER_B, task_id=task_id),
            json={"title": "hacked"},
            headers=auth(USER_B),
        )
        assert resp.status_code == 404

    def test_user_b_cannot_delete_user_a_task(self, client):
        create = client.post(url(), json={"title": "mine"}, headers=auth())
        task_id = create.json()["id"]
        resp = client.delete(
            url(user_id=USER_B, task_id=task_id), headers=auth(USER_B)
        )
        assert resp.status_code == 404

    def test_user_b_cannot_toggle_user_a_task(self, client):
        create = client.post(url(), json={"title": "mine"}, headers=auth())
        task_id = create.json()["id"]
        resp = client.patch(
            url(user_id=USER_B, task_id=task_id, suffix="/complete"),
            headers=auth(USER_B),
        )
        assert resp.status_code == 404

    def test_user_b_list_does_not_include_user_a_tasks(self, client):
        client.post(url(), json={"title": "a-task"}, headers=auth())
        resp = client.get(url(user_id=USER_B), headers=auth(USER_B))
        assert resp.status_code == 200
        assert len(resp.json()) == 0


# ── US2: Toggle Completion ───────────────────────────────────────────────


class TestToggleCompletion:
    def test_toggle_false_to_true(self, client):
        create = client.post(url(), json={"title": "toggle"}, headers=auth())
        task_id = create.json()["id"]
        resp = client.patch(
            url(task_id=task_id, suffix="/complete"), headers=auth()
        )
        assert resp.status_code == 200
        assert resp.json()["completed"] is True

    def test_toggle_true_to_false(self, client):
        create = client.post(url(), json={"title": "toggle"}, headers=auth())
        task_id = create.json()["id"]
        # First toggle: false → true
        client.patch(url(task_id=task_id, suffix="/complete"), headers=auth())
        # Second toggle: true → false
        resp = client.patch(
            url(task_id=task_id, suffix="/complete"), headers=auth()
        )
        assert resp.status_code == 200
        assert resp.json()["completed"] is False

    def test_toggle_nonexistent_returns_404(self, client):
        resp = client.patch(
            url(task_id=99999, suffix="/complete"), headers=auth()
        )
        assert resp.status_code == 404

    def test_toggle_without_auth_returns_401(self, client):
        resp = client.patch(url(task_id=1, suffix="/complete"))
        assert resp.status_code == 401


# ── US3: Status Filtering ────────────────────────────────────────────────


class TestStatusFiltering:
    def _setup_mixed_tasks(self, client):
        """Create 3 tasks: 2 pending, 1 completed."""
        t1 = client.post(url(), json={"title": "pending1"}, headers=auth())
        t2 = client.post(url(), json={"title": "pending2"}, headers=auth())
        t3 = client.post(url(), json={"title": "done"}, headers=auth())
        # Toggle t3 to completed
        client.patch(
            url(task_id=t3.json()["id"], suffix="/complete"), headers=auth()
        )
        return t1.json(), t2.json(), t3.json()

    def test_filter_pending(self, client):
        self._setup_mixed_tasks(client)
        resp = client.get(url() + "?status=pending", headers=auth())
        assert resp.status_code == 200
        tasks = resp.json()
        assert len(tasks) == 2
        assert all(not t["completed"] for t in tasks)

    def test_filter_completed(self, client):
        self._setup_mixed_tasks(client)
        resp = client.get(url() + "?status=completed", headers=auth())
        assert resp.status_code == 200
        tasks = resp.json()
        assert len(tasks) == 1
        assert all(t["completed"] for t in tasks)

    def test_filter_all(self, client):
        self._setup_mixed_tasks(client)
        resp = client.get(url() + "?status=all", headers=auth())
        assert resp.status_code == 200
        assert len(resp.json()) == 3

    def test_no_status_param_returns_all(self, client):
        self._setup_mixed_tasks(client)
        resp = client.get(url(), headers=auth())
        assert resp.status_code == 200
        assert len(resp.json()) == 3

    def test_filter_empty_result(self, client):
        # No tasks created, filter should return empty
        resp = client.get(url() + "?status=completed", headers=auth())
        assert resp.status_code == 200
        assert resp.json() == []
