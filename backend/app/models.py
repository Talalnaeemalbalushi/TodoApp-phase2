from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class TaskCreate(SQLModel):
    """Request body for POST /api/{user_id}/tasks."""

    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)


class TaskUpdate(SQLModel):
    """Request body for PUT /api/{user_id}/tasks/{id}."""

    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)


class Task(SQLModel, table=True):
    """Task table — matches specs/database/schema.md."""

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    # updated_at is set here on creation; the repository layer
    # must explicitly update this field on every write operation.
    updated_at: datetime = Field(default_factory=datetime.utcnow)


class TaskRead(SQLModel):
    """Response model for all task endpoints."""

    id: int
    user_id: str
    title: str
    description: Optional[str]
    completed: bool
    created_at: datetime
    updated_at: datetime
