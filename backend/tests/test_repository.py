from app.repository import TaskRepository
from app.models import TaskCreate, TaskUpdate


def test_create_and_list_user_scoped(session, user_a, user_b):
    t1 = TaskRepository.create_task(session, user_a, TaskCreate(title="t1"))
    t2 = TaskRepository.create_task(session, user_a, TaskCreate(title="t2", description="With desc"))

    tasks_a = TaskRepository.list_tasks(session, user_a, status_filter="all")
    tasks_b = TaskRepository.list_tasks(session, user_b, status_filter="all")

    assert len(tasks_a) == 2
    assert len(tasks_b) == 0


def test_get_task_user_scoped(session, user_a, user_b):
    t = TaskRepository.create_task(session, user_a, TaskCreate(title="mine"))

    assert TaskRepository.get_task(session, user_a, t.id) is not None
    assert TaskRepository.get_task(session, user_b, t.id) is None


def test_update_task_blocks_other_user(session, user_a, user_b):
    t = TaskRepository.create_task(session, user_a, TaskCreate(title="old"))

    updated = TaskRepository.update_task(
        session,
        user_a,
        t.id,
        TaskUpdate(title="new"),
    )
    assert updated.title == "new"

    blocked = TaskRepository.update_task(
        session,
        user_b,
        t.id,
        TaskUpdate(title="hack"),
    )
    assert blocked is None


def test_toggle_complete(session, user_a, user_b):
    t = TaskRepository.create_task(session, user_a, TaskCreate(title="toggle"))

    t1 = TaskRepository.toggle_complete(session, user_a, t.id)
    assert t1.completed is True

    t2 = TaskRepository.toggle_complete(session, user_a, t.id)
    assert t2.completed is False

    assert TaskRepository.toggle_complete(session, user_b, t.id) is None


def test_delete_task(session, user_a, user_b):
    t = TaskRepository.create_task(session, user_a, TaskCreate(title="delete"))

    assert TaskRepository.delete_task(session, user_b, t.id) is False
    assert TaskRepository.delete_task(session, user_a, t.id) is True
    assert TaskRepository.get_task(session, user_a, t.id) is None


def test_status_filters(session, user_a):
    t1 = TaskRepository.create_task(session, user_a, TaskCreate(title="pending"))
    t2 = TaskRepository.create_task(session, user_a, TaskCreate(title="done"))

    TaskRepository.toggle_complete(session, user_a, t2.id)

    assert len(TaskRepository.list_tasks(session, user_a, "all")) == 2
    assert len(TaskRepository.list_tasks(session, user_a, "pending")) == 1
    assert len(TaskRepository.list_tasks(session, user_a, "completed")) == 1
