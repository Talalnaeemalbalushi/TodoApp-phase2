---
name: mcp-tools-builder
description: Build stateless MCP tools for Phase III Todo chatbot with proper DB persistence
version: 1.0.0
---

# MCP Tools Builder Skill

## When to Use This Skill

Use this skill when implementing MCP server tools for the Phase III Todo chatbot that must be stateless and persist all state to the Neon Postgres database via SQLModel repository layer.

## Inputs Required

- Database schema for tasks and users
- SQLModel repository implementations
- MCP SDK configuration
- Error handling requirements

## Tool Contract Template

```python
# MCP Tool Template
async def tool_name(
    user_id: int,
    # ... other required params
    # ... optional params with defaults
) -> dict:
    """
    Tool description

    Args:
        user_id: Required user identifier for scoping
        # ... other params

    Returns:
        dict: Response matching spec exactly

    Raises:
        ValueError: For validation errors
        NotFoundError: When resource not found
        UnauthorizedError: When access denied
        DatabaseError: For DB connection issues
    """
    # Implementation
    pass
```

## Implementation Steps

1. **Define Tool Signatures** - Create function signatures matching exact param requirements with proper types and validation
2. **Implement Repository Layer** - Create SQLModel repository methods for all CRUD operations
3. **Build Stateful Logic** - Implement business logic that reads from/writes to DB (no server state)
4. **Add Error Handling** - Standardize exceptions with consistent error codes (not_found, validation_error, unauthorized, db_error)
5. **Validate Output Shapes** - Ensure all return values match specification examples exactly
6. **Test Tool Chaining** - Verify tools work in sequence (list → delete/update/complete)
7. **Add Logging** - Include proper logging for debugging and monitoring
8. **Write Unit Tests** - Create tests covering all success and error paths

## Output Shape Checklist (per tool)

- **add_task**: `{task_id: int, status: str, title: str}`
- **list_tasks**: `[{task_id: int, status: str, title: str, description?: str}]` (array)
- **complete_task**: `{task_id: int, status: str, title: str}`
- **delete_task**: `{task_id: int, status: str, title: str}`
- **update_task**: `{task_id: int, status: str, title: str}`

## Error Normalization Rules

- **not_found**: Resource doesn't exist (404 equivalent)
- **validation_error**: Invalid input parameters (400 equivalent)
- **unauthorized**: Access denied to resource (403 equivalent)
- **db_error**: Database connection or constraint violation (500 equivalent)
- All errors should include descriptive message and relevant error code
- Never expose internal DB errors to client

## Example

**Input:** Create MCP tools for managing todo tasks with user scoping and proper error handling

**Output:**
```python
from mcp import server
from sqlmodel import Session
from ..repositories import TaskRepository

@server.tool("add_task")
async def add_task(user_id: int, title: str, description: str = "") -> dict:
    """Add a new task for the user."""
    async with get_db_session() as session:
        task_repo = TaskRepository(session)
        task = await task_repo.create_task(user_id, title, description)
        return {"task_id": task.id, "status": task.status, "title": task.title}

@server.tool("list_tasks")
async def list_tasks(user_id: int, status: str = "all") -> list[dict]:
    """List tasks for the user with optional status filter."""
    async with get_db_session() as session:
        task_repo = TaskRepository(session)
        tasks = await task_repo.get_tasks_by_user(user_id, status)
        return [
            {"task_id": t.id, "status": t.status, "title": t.title, "description": t.description}
            for t in tasks
        ]
```