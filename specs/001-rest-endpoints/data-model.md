# Data Model: REST API Endpoints (Phase II)

**Feature**: 001-rest-endpoints
**Date**: 2026-02-08
**Source**: specs/database/schema.md, specs/001-rest-endpoints/spec.md

## Entities

### Task

Represents a to-do item belonging to a user.

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | int | Primary Key, Auto-increment | Database-assigned |
| user_id | string (varchar) | NOT NULL, Indexed | From JWT "sub" claim |
| title | string (varchar) | NOT NULL, 1-200 chars | Required on create/update |
| description | string (varchar) | NULLABLE, max 1000 chars | Optional |
| completed | boolean | NOT NULL, DEFAULT false | Toggled via PATCH endpoint |
| created_at | datetime | NOT NULL | Set on creation, never modified |
| updated_at | datetime | NOT NULL | Set on creation, updated on every write |

**Validation rules**:
- title: Must be non-empty, 1-200 characters, stripped of leading/trailing whitespace
- description: If provided, max 1000 characters
- completed: Defaults to false on creation; only modified via toggle endpoint

**State transitions**:
- Created → completed=false (default)
- Toggle → completed flips (false↔true)
- No soft delete — DELETE is permanent removal

### User (External)

Users are not stored in this feature's database. User identity is derived from the JWT token "sub" claim. The user_id field in the Task table is the foreign reference.

## Relationships

- One User → Many Tasks (user_id is the link)
- Tasks have no relationships to other tasks
- No cascading deletes (user deletion is out of scope for Phase II)

## Indexes

| Table | Column(s) | Type | Rationale |
|-------|-----------|------|-----------|
| task | user_id | B-tree | All queries filter by user_id (FR-012) |
| task | completed | B-tree | Status filtering optimization (FR-011) |

## Schema Models (SQLModel)

### Table Model

```
Task (table=True)
├── id: Optional[int] = PK
├── user_id: str (indexed)
├── title: str (min=1, max=200)
├── description: Optional[str] (max=1000)
├── completed: bool (default=False)
├── created_at: datetime
└── updated_at: datetime
```

### Request/Response Models

```
TaskCreate (request body for POST)
├── title: str (required, 1-200 chars)
└── description: Optional[str] (max 1000 chars)

TaskUpdate (request body for PUT)
├── title: str (required, 1-200 chars)
└── description: Optional[str] (max 1000 chars)

TaskRead (response model for all endpoints)
├── id: int
├── user_id: str
├── title: str
├── description: Optional[str]
├── completed: bool
├── created_at: datetime (ISO 8601)
└── updated_at: datetime (ISO 8601)
```
