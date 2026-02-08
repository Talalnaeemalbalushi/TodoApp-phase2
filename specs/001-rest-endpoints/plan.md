# Implementation Plan: REST API Endpoints (Phase II)

**Branch**: `001-rest-endpoints` | **Date**: 2026-02-08 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-rest-endpoints/spec.md`

## Summary

Implement the Phase II REST API for a multi-user Todo application. The backend (FastAPI + SQLModel + Neon PostgreSQL) exposes six JWT-protected endpoints for task CRUD, completion toggling, and status filtering. The frontend (Next.js + Better Auth) attaches JWTs and renders a task management UI. All database queries are user-scoped to enforce strict data isolation.

## Technical Context

**Language/Version**: Python 3.11+, TypeScript/Node 20+
**Primary Dependencies**: FastAPI, SQLModel, python-jose (JWT), uvicorn, Next.js (App Router), Better Auth
**Storage**: Neon Serverless PostgreSQL via DATABASE_URL
**Testing**: pytest (backend), manual verification (frontend)
**Target Platform**: Linux server (backend), Web browser (frontend)
**Project Type**: Web application (backend + frontend)
**Performance Goals**: Standard web app — sub-second response times for all endpoints
**Constraints**: Stateless backend (per constitution), no in-memory session state, JWT verification on every request
**Scale/Scope**: Single-user-at-a-time usage in Phase II; no pagination required

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Status | Evidence |
|-----------|--------|----------|
| I. Spec-First Development | PASS | All contracts defined in spec.md, schema.md, authentication.md before code |
| II. Stateless Backend | PASS | No server-side sessions; JWT verification per request; no in-memory state |
| III. Database as Single Source of Truth | PASS | All task state persisted in Neon PostgreSQL; no cache layer |
| IV. Tool-Driven Intelligence | N/A | Phase II only — no AI agent involved |
| V. Reliability Over Cleverness | PASS | Simple repository pattern; direct SQLModel queries; no complex abstractions |
| VI. Explainable Agent Decisions | N/A | Phase II only — no AI agent involved |

**Gate result**: PASS — all applicable principles satisfied.

## Project Structure

### Documentation (this feature)

```text
specs/001-rest-endpoints/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
│   └── openapi.yaml     # REST API contract
└── tasks.md             # Phase 2 output (/sp.tasks)
```

### Source Code (repository root)

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app, CORS, lifespan
│   ├── config.py            # Settings (DATABASE_URL, BETTER_AUTH_SECRET)
│   ├── database.py          # Engine, session factory
│   ├── models.py            # SQLModel: Task, TaskCreate, TaskUpdate, TaskRead
│   ├── repository.py        # TaskRepository (user-scoped CRUD)
│   ├── auth.py              # JWT verification dependency
│   └── routes/
│       ├── __init__.py
│       └── tasks.py         # All 6 task endpoints
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Fixtures (test DB, test client, mock JWT)
│   ├── test_auth.py         # JWT verification tests
│   ├── test_repository.py   # Repository unit tests
│   └── test_routes.py       # Endpoint integration tests
├── requirements.txt
├── .env.example
└── alembic/                 # Database migrations (optional for Phase II)
    ├── alembic.ini
    └── versions/

frontend/
├── src/
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx             # Landing/redirect
│   │   ├── (auth)/
│   │   │   ├── login/page.tsx
│   │   │   └── signup/page.tsx
│   │   └── dashboard/
│   │       └── page.tsx         # Task management UI
│   ├── components/
│   │   ├── TaskList.tsx
│   │   ├── TaskItem.tsx
│   │   ├── TaskForm.tsx
│   │   └── StatusFilter.tsx
│   ├── lib/
│   │   ├── auth.ts              # Better Auth client config
│   │   ├── auth-client.ts       # Better Auth client instance
│   │   └── api.ts               # Backend API client (fetch + JWT)
│   └── types/
│       └── task.ts              # Task TypeScript interfaces
├── package.json
├── next.config.ts
├── .env.local.example
└── tsconfig.json
```

**Structure Decision**: Web application with separate `backend/` and `frontend/` directories. FastAPI serves the API; Next.js (App Router) serves the frontend. They communicate via REST over HTTP with JWT bearer tokens.

## Implementation Order

The implementation follows a bottom-up, low-risk order. Each layer is tested before building the next.

### Layer 1: Database Setup (SQLModel + Neon)

**Goal**: Establish database connectivity and Task model.

**Files to create**:
- `backend/app/config.py` — Load DATABASE_URL and BETTER_AUTH_SECRET from environment
- `backend/app/database.py` — SQLModel engine, async session factory
- `backend/app/models.py` — Task table model, TaskCreate/TaskUpdate/TaskRead schemas
- `backend/requirements.txt` — All Python dependencies
- `backend/.env.example` — Template for required environment variables

**Key decisions**:
- Use SQLModel (not raw SQLAlchemy) per constitution Technology Constraints
- Task model matches `specs/database/schema.md` exactly: id (int PK), user_id (str), title (str 1-200), description (str nullable max 1000), completed (bool default false), created_at (datetime), updated_at (datetime)
- Use `datetime.utcnow` as default factory; update `updated_at` in application logic on every write

**Checkpoint 1**: Run `python -c "from app.models import Task; print(Task.__tablename__)"` to verify model loads. Connect to Neon and create tables with `SQLModel.metadata.create_all(engine)`.

---

### Layer 2: Repository Layer (User-Scoped CRUD)

**Goal**: Encapsulate all database operations with mandatory user_id scoping.

**Files to create**:
- `backend/app/repository.py` — TaskRepository class with methods:
  - `list_tasks(user_id, status_filter)` → list of tasks (FR-005, FR-011, FR-012)
  - `get_task(user_id, task_id)` → single task or None (FR-007, FR-012)
  - `create_task(user_id, data)` → new task (FR-006, FR-012, FR-016)
  - `update_task(user_id, task_id, data)` → updated task or None (FR-008, FR-012)
  - `delete_task(user_id, task_id)` → bool success (FR-009, FR-012)
  - `toggle_complete(user_id, task_id)` → updated task or None (FR-010, FR-012)

**Key decisions**:
- Every method takes `user_id` as first parameter — no query ever runs without WHERE user_id = :user_id
- Repository returns None for not-found; routes translate to 404
- `toggle_complete` reads current value and flips it in a single transaction
- `updated_at` is set explicitly on create_task, update_task, and toggle_complete

**Checkpoint 2**: Write and run `tests/test_repository.py` — test all 6 methods against a test database. Verify user isolation by creating tasks for User A and confirming User B cannot retrieve them.

---

### Layer 3: JWT Verification (Auth Dependency)

**Goal**: Create a FastAPI dependency that extracts and validates JWT tokens.

**Files to create**:
- `backend/app/auth.py` — `get_current_user(authorization: str)` dependency:
  - Extract Bearer token from Authorization header (FR-001)
  - Decode and verify JWT using BETTER_AUTH_SECRET (FR-002)
  - Extract user_id from "sub" claim (per authentication.md)
  - Raise 401 for missing/invalid/expired tokens (FR-004)
  - Compare extracted user_id against {user_id} path parameter; raise 403 on mismatch (FR-003)

**Key decisions**:
- Use python-jose library for JWT decoding (HS256 algorithm, matching Better Auth default)
- The dependency returns the verified user_id string
- Token expiration is checked automatically by python-jose
- No database lookup for user existence in Phase II (JWT is the source of truth for identity)

**Checkpoint 3**: Write and run `tests/test_auth.py` — test valid token extraction, missing token → 401, expired token → 401, malformed token → 401, user_id mismatch → 403.

---

### Layer 4: REST API Endpoints

**Goal**: Wire up all 6 endpoints using the repository and auth dependency.

**Files to create**:
- `backend/app/routes/tasks.py` — APIRouter with all endpoints:
  - `GET /api/{user_id}/tasks` — list tasks with optional status filter (FR-005, FR-011)
  - `POST /api/{user_id}/tasks` — create task, return 201 (FR-006, FR-013)
  - `GET /api/{user_id}/tasks/{id}` — get single task, 404 if not found (FR-007)
  - `PUT /api/{user_id}/tasks/{id}` — update task, 404 if not found (FR-008, FR-013)
  - `DELETE /api/{user_id}/tasks/{id}` — delete task, 404 if not found (FR-009)
  - `PATCH /api/{user_id}/tasks/{id}/complete` — toggle completed (FR-010)
- `backend/app/main.py` — FastAPI app with CORS, router inclusion, lifespan for DB setup

**Key decisions**:
- All endpoints use `Depends(get_current_user)` for auth (FR-001 through FR-004)
- Response models use TaskRead schema for consistent output (FR-015, SC-007)
- POST returns 201 status code; DELETE returns 200 with confirmation message
- Validation errors (missing title, etc.) handled by Pydantic/SQLModel → 422 (FR-013)
- Global exception handler for 500 errors that strips internal details (FR-014)

**Checkpoint 4**: Write and run `tests/test_routes.py` — test all 6 endpoints with mock JWT. Verify all response shapes match `specs/api/rest-endpoints.md`. Test error cases: 401, 403, 404, 422.

---

### Layer 5: Next.js Frontend (Better Auth + Tasks UI)

**Goal**: Build the frontend with authentication and task management.

**Files to create**:
- `frontend/src/lib/auth.ts` — Better Auth server configuration
- `frontend/src/lib/auth-client.ts` — Better Auth client instance
- `frontend/src/lib/api.ts` — API client that attaches JWT to all backend requests
- `frontend/src/types/task.ts` — Task TypeScript interface matching TaskRead
- `frontend/src/app/layout.tsx` — Root layout with auth provider
- `frontend/src/app/(auth)/login/page.tsx` — Login page
- `frontend/src/app/(auth)/signup/page.tsx` — Signup page
- `frontend/src/app/dashboard/page.tsx` — Main task management page
- `frontend/src/components/TaskList.tsx` — Renders list of tasks
- `frontend/src/components/TaskItem.tsx` — Single task with edit/delete/toggle actions
- `frontend/src/components/TaskForm.tsx` — Create/edit task form
- `frontend/src/components/StatusFilter.tsx` — Filter dropdown (all/pending/completed)

**Key decisions**:
- Better Auth handles user registration, login, session management
- The API client reads the JWT from Better Auth session and includes it in Authorization header
- All API calls go through the centralized api.ts client
- Dashboard page fetches tasks on mount and re-fetches after mutations
- Optimistic UI updates are out of scope for Phase II (simple refetch pattern)

**Checkpoint 5**: Manual test — sign up, log in, create task, view tasks, update task, toggle completion, filter by status, delete task. Verify all operations reflect in the database.

---

### Layer 6: Manual Testing & Verification

**Goal**: End-to-end verification against spec requirements.

**Verification checklist**:
- [ ] Backend starts without errors (`uvicorn app.main:app`)
- [ ] Frontend starts without errors (`npm run dev`)
- [ ] User can sign up via Better Auth
- [ ] User can log in and receive JWT
- [ ] POST creates task with correct defaults (completed=false, timestamps)
- [ ] GET list returns all user's tasks
- [ ] GET list with status=pending filters correctly
- [ ] GET list with status=completed filters correctly
- [ ] GET single task returns correct data
- [ ] PUT updates title and description
- [ ] PATCH toggles completed true/false
- [ ] DELETE removes task permanently
- [ ] Request without JWT → 401
- [ ] Request with expired JWT → 401
- [ ] Request with User A's JWT for User B's path → 403
- [ ] Request for non-existent task → 404
- [ ] POST with empty title → 422
- [ ] All responses match shapes in specs/api/rest-endpoints.md

## Complexity Tracking

No violations — all decisions align with constitution principles. No complexity justifications needed.

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Better Auth JWT format doesn't use "sub" claim | Auth fails for all users | Verify token structure in Checkpoint 3; adjust claim extraction if needed |
| Neon cold start latency on first request | Slow initial response | Accept for Phase II; connection pooling is a Phase III concern |
| CORS misconfiguration blocks frontend | Frontend cannot reach backend | Configure CORS in Layer 4 with explicit frontend origin |
