from datetime import datetime
from typing import Optional

from sqlmodel import Session, select

from app.models import Task, TaskCreate, TaskUpdate


class TaskRepository:
    """User-scoped CRUD operations for tasks.

    Every method requires a user_id parameter and all database queries
    filter by user_id to enforce strict data isolation (FR-012).
    """

    @staticmethod
    def list_tasks(
        session: Session, user_id: str, status_filter: str = "all"
    ) -> list[Task]:
        """List tasks for a user, optionally filtered by completion status."""
        statement = select(Task).where(Task.user_id == user_id)
        if status_filter == "pending":
            statement = statement.where(Task.completed == False)  # noqa: E712
        elif status_filter == "completed":
            statement = statement.where(Task.completed == True)  # noqa: E712
        return list(session.exec(statement).all())

    @staticmethod
    def get_task(
        session: Session, user_id: str, task_id: int
    ) -> Optional[Task]:
        """Get a single task by ID, scoped to user. Returns None if not found."""
        statement = select(Task).where(
            Task.id == task_id, Task.user_id == user_id
        )
        return session.exec(statement).first()

    @staticmethod
    def create_task(
        session: Session, user_id: str, data: TaskCreate
    ) -> Task:
        """Create a new task for the user. completed defaults to False."""
        now = datetime.utcnow()
        task = Task(
            user_id=user_id,
            title=data.title,
            description=data.description,
            completed=False,
            created_at=now,
            updated_at=now,
        )
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    def update_task(
        session: Session, user_id: str, task_id: int, data: TaskUpdate
    ) -> Optional[Task]:
        """Update a task's title and description. Returns None if not found."""
        task = TaskRepository.get_task(session, user_id, task_id)
        if task is None:
            return None
        task.title = data.title
        task.description = data.description
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    def delete_task(
        session: Session, user_id: str, task_id: int
    ) -> bool:
        """Delete a task. Returns True if deleted, False if not found."""
        task = TaskRepository.get_task(session, user_id, task_id)
        if task is None:
            return False
        session.delete(task)
        session.commit()
        return True

    @staticmethod
    def toggle_complete(
        session: Session, user_id: str, task_id: int
    ) -> Optional[Task]:
        """Flip the completed boolean. Returns None if not found."""
        task = TaskRepository.get_task(session, user_id, task_id)
        if task is None:
            return None
        task.completed = not task.completed
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        return task
