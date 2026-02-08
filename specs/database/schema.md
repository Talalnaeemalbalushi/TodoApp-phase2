# Database Schema: Phase II + Phase III

## Tables Overview

### Task Table
- **id**: int, Primary Key, Auto-increment
- **user_id**: string (varchar), NOT NULL, indexed
- **title**: string (varchar 1-200 characters), NOT NULL
- **description**: string (varchar max 1000 characters), NULLABLE
- **completed**: boolean, DEFAULT false, indexed (recommended)
- **created_at**: timestamp, NOT NULL
- **updated_at**: timestamp, NOT NULL

### Conversation Table
- **id**: int, Primary Key, Auto-increment
- **user_id**: string (varchar), NOT NULL, indexed
- **created_at**: timestamp, NOT NULL
- **updated_at**: timestamp, NOT NULL

### Message Table
- **id**: int, Primary Key, Auto-increment
- **user_id**: string (varchar), NOT NULL, indexed (recommended)
- **conversation_id**: int, Foreign Key -> conversation.id, NOT NULL, indexed
- **role**: string enum ("user"|"assistant"), NOT NULL
- **content**: text, NOT NULL
- **created_at**: timestamp, NOT NULL

## Relationships

- Conversation has many Messages (one-to-many relationship)
- Message belongs to Conversation (many-to-one relationship)
- All tables are associated with a user via user_id
- Enforce ownership via user_id scoping in all queries to ensure data isolation between users

## Indexes

- **tasks.user_id**: Required for efficient user-based queries
- **tasks.completed**: Recommended for filtering completed/incomplete tasks
- **conversations.user_id**: Required for efficient user-based queries
- **messages.conversation_id**: Required for retrieving messages within a conversation
- **messages.user_id**: Recommended for efficient user-based queries across messages

## SQLModel Model Sketches

```python
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime

class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    user_id: str

class Task(TaskBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Add updated_at trigger in application logic

class ConversationBase(SQLModel):
    user_id: str

class Conversation(ConversationBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship
    messages: list["Message"] = Relationship(back_populates="conversation")

    # Add updated_at trigger in application logic

class MessageBase(SQLModel):
    user_id: str
    conversation_id: int = Field(foreign_key="conversation.id")
    role: str = Field(regex=r"^(user|assistant)$")
    content: str

class Message(MessageBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship
    conversation: Conversation = Relationship(back_populates="messages")
```

## Migration Notes

- Use Alembic for database migrations
- Environment variable: DATABASE_URL contains connection string for Neon Postgres
- The updated_at field should be set at the application level on each update (consider using triggers if needed)
- Ensure proper foreign key constraints are established between Conversation and Message tables
- Indexes should be created for optimal query performance as specified in the indexes section
- For user isolation, ensure all queries include WHERE user_id = [authenticated_user_id] clause
- When creating new records, populate created_at and updated_at with current timestamp