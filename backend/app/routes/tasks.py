from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session

from app.auth import get_current_user
from app.database import get_session
from app.models import TaskCreate, TaskRead, TaskUpdate
from app.repository import TaskRepository

router = APIRouter(prefix="/api/{user_id}/tasks", tags=["Tasks"])


@router.post(
    "",
    response_model=TaskRead,
    status_code=status.HTTP_201_CREATED,
)
def create_task(
    data: TaskCreate,
    verified_user: str = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """Create a new task (FR-006, FR-013, FR-016)."""
    task = TaskRepository.create_task(session, verified_user, data)
    return task


@router.get("", response_model=list[TaskRead])
def list_tasks(
    status_filter: str = Query(default="all", alias="status"),
    verified_user: str = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """List all tasks for the authenticated user (FR-005, FR-011)."""
    return TaskRepository.list_tasks(session, verified_user, status_filter)


@router.get("/{id}", response_model=TaskRead)
def get_task(
    id: int,
    verified_user: str = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """Get a single task by ID (FR-007)."""
    task = TaskRepository.get_task(session, verified_user, id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/{id}", response_model=TaskRead)
def update_task(
    id: int,
    data: TaskUpdate,
    verified_user: str = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """Update a task's title and description (FR-008, FR-013)."""
    task = TaskRepository.update_task(session, verified_user, id, data)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{id}")
def delete_task(
    id: int,
    verified_user: str = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """Delete a task permanently (FR-009)."""
    deleted = TaskRepository.delete_task(session, verified_user, id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"detail": "Task deleted successfully"}


@router.patch("/{id}/complete", response_model=TaskRead)
def toggle_complete(
    id: int,
    verified_user: str = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """Toggle task completion status (FR-010)."""
    task = TaskRepository.toggle_complete(session, verified_user, id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task
