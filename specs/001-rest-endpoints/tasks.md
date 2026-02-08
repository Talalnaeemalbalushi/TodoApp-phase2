# Tasks: REST API Endpoints (Phase II)

**Input**: Design documents from `/specs/001-rest-endpoints/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/openapi.yaml

**Tests**: Included — repository tests already exist; route and auth tests are part of plan checkpoints.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4)
- Exact file paths included in all descriptions

## User Story Mapping

| Story | Title | Priority | Spec Reference |
|-------|-------|----------|----------------|
| US1 | Create and Manage Tasks (CRUD) | P1 | spec.md User Story 1 |
| US2 | Toggle Task Completion | P2 | spec.md User Story 2 |
| US3 | Filter Tasks by Status | P3 | spec.md User Story 3 |
| US4 | Secure User Isolation | P1 | spec.md User Story 4 |

## Existing Work

Phases 1-2 (Setup + Foundation) are **already implemented and tested**:
- `backend/app/config.py` — Settings class loading DATABASE_URL, BETTER_AUTH_SECRET, FRONTEND_URL
- `backend/app/database.py` — SQLModel engine, get_session dependency, create_tables()
- `backend/app/models.py` — Task, TaskCreate, TaskUpdate, TaskRead (matches data-model.md)
- `backend/app/repository.py` — TaskRepository with all 6 user-scoped methods (FR-012)
- `backend/requirements.txt` — All Python dependencies pinned
- `backend/.env.example` — Template with all required env vars
- `backend/tests/conftest.py` — In-memory SQLite, session fixture, mock_jwt helper, TestClient fixture
- `backend/tests/test_repository.py` — Unit tests for all 6 repository methods including user isolation

---

## Phase 1: Setup (Shared Infrastructure) — COMPLETE

**Purpose**: Project initialization — backend skeleton, dependencies, environment config.

- [x] T001 Create backend directory structure with `__init__.py` files in `backend/app/`, `backend/app/routes/`, `backend/tests/`
- [x] T002 Create `backend/requirements.txt` with pinned dependencies: fastapi, uvicorn, sqlmodel, python-jose, python-dotenv, psycopg2-binary, pytest, httpx
- [x] T003 [P] Create `backend/.env.example` with DATABASE_URL, BETTER_AUTH_SECRET, FRONTEND_URL placeholders

---

## Phase 2: Backend Foundation (Blocking Prerequisites) — COMPLETE

**Purpose**: Database connectivity, Task model, repository layer, and test infrastructure.

**CRITICAL**: No user story work can begin until this phase is complete.

- [x] T004 Create environment configuration with Settings class in `backend/app/config.py`
- [x] T005 Create SQLModel engine and session factory in `backend/app/database.py`
- [x] T006 Create Task table model and request/response schemas in `backend/app/models.py`
- [x] T007 Create TaskRepository with all 6 user-scoped CRUD methods in `backend/app/repository.py`
- [x] T008 Create test fixtures with in-memory SQLite, mock JWT helper, and TestClient in `backend/tests/conftest.py`
- [x] T009 Create unit tests for all 6 repository methods with user isolation verification in `backend/tests/test_repository.py`

**Checkpoint**: Repository layer fully tested. Database connectivity confirmed. Task model matches data-model.md.

---

## Phase 3: Authentication (US4 — Secure User Isolation, Priority: P1)

**Goal**: JWT verification dependency that enforces authentication and user isolation on every request.

**Independent Test**: Send requests with missing/invalid/expired JWTs — all get 401. Send request as User A to User B's path — 403.

- [x] T010 [US4] Implement JWT verification dependency `get_current_user` in `backend/app/auth.py` — extract Bearer token from Authorization header, decode with python-jose HS256 using BETTER_AUTH_SECRET, extract user_id from "sub" claim, raise 401 for missing/invalid/expired tokens, raise 403 when token user_id mismatches path `{user_id}` (FR-001 through FR-004)
- [x] T011 [P] [US4] Write auth dependency tests in `backend/tests/test_auth.py` — valid JWT returns user_id, missing header returns 401, malformed token returns 401, expired token returns 401, wrong secret returns 401, user_id mismatch returns 403

**Checkpoint**: Auth dependency fully tested. All 401/403 scenarios validated.

---

## Phase 4: REST Endpoints — CRUD (US1 — Create and Manage Tasks, Priority: P1) MVP

**Goal**: All CRUD endpoints (POST, GET list, GET single, PUT, DELETE) wired with auth and repository.

**Independent Test**: Authenticate user, create task, list tasks, get single task, update task, delete task — full lifecycle works.

- [x] T012 [US1] Create APIRouter and implement POST endpoint (create task, return 201 with TaskRead) in `backend/app/routes/tasks.py` — use Depends(get_current_user) and Depends(get_session), accept TaskCreate body, call repository.create_task (FR-006, FR-013, FR-016)
- [x] T013 [US1] Add GET list endpoint (return all user's tasks as list[TaskRead]) in `backend/app/routes/tasks.py` — call repository.list_tasks with default status="all" (FR-005)
- [x] T014 [US1] Add GET single task endpoint (return TaskRead or 404) and PUT update endpoint (accept TaskUpdate, return updated TaskRead or 404) in `backend/app/routes/tasks.py` (FR-007, FR-008, FR-013)
- [x] T015 [US1] Add DELETE endpoint (return `{"detail": "Task deleted successfully"}` or 404) in `backend/app/routes/tasks.py` (FR-009)
- [x] T016 [US1] Create FastAPI app with CORS middleware, lifespan startup calling create_tables(), global 500 error handler, and include tasks router in `backend/app/main.py` (FR-014)
- [x] T017 [US1] Write CRUD integration tests in `backend/tests/test_routes.py` — POST 201 with defaults, GET list 200, GET single 200/404, PUT 200/404/422, DELETE 200/404, POST with empty title 422, auth errors 401/403 on all endpoints

**Checkpoint**: Full CRUD lifecycle works. This is the MVP.

---

## Phase 5: REST Endpoints — Completion Toggle (US2, Priority: P2)

**Goal**: PATCH endpoint to toggle task's completed status between true and false.

**Independent Test**: Create task (completed=false), PATCH complete (completed=true), PATCH again (completed=false).

- [x] T018 [US2] Add PATCH toggle complete endpoint at `/{id}/complete` in `backend/app/routes/tasks.py` — call repository.toggle_complete, return updated TaskRead or 404 (FR-010)
- [x] T019 [US2] Write toggle completion integration tests in `backend/tests/test_routes.py` — toggle false→true, toggle true→false, non-existent task 404, auth errors 401/403

**Checkpoint**: Completion toggle works. Tasks can be marked done/undone.

---

## Phase 6: REST Endpoints — Status Filtering (US3, Priority: P3)

**Goal**: Status query parameter on GET list endpoint to filter by pending/completed/all.

**Independent Test**: Create mix of completed/pending tasks, filter by each status, verify correct results.

- [x] T020 [US3] Add `status` query parameter (enum: all/pending/completed, default: all) to GET list endpoint in `backend/app/routes/tasks.py` — pass to repository.list_tasks (FR-011)
- [x] T021 [US3] Write status filtering integration tests in `backend/tests/test_routes.py` — status=pending returns only incomplete, status=completed returns only completed, status=all returns all, no param defaults to all

**Checkpoint**: All 6 backend endpoints fully functional and tested. Backend is complete.

---

## Phase 7: Frontend — Next.js + Better Auth + Tasks UI

**Goal**: Build frontend with authentication (signup/login) and task management dashboard.

**Independent Test**: Manual — sign up, log in, create task, view tasks, update task, toggle completion, filter by status, delete task.

- [x] T022 Initialize Next.js project with TypeScript and App Router in `frontend/`, install Better Auth, create `frontend/.env.local.example` with NEXT_PUBLIC_API_URL, BETTER_AUTH_SECRET, BETTER_AUTH_URL
- [x] T023 [P] Create Task TypeScript interfaces (Task, TaskCreate, TaskUpdate) matching openapi.yaml schemas in `frontend/app/types/task.ts`
- [x] T024 [P] Configure Better Auth server instance with database adapter in `frontend/app/lib/auth.ts`
- [x] T025 Create Better Auth client instance for browser-side usage in `frontend/app/lib/auth-client.ts`
- [x] T026 Implement API client with JWT attachment and typed methods for all 6 endpoints in `frontend/app/lib/api.ts`
- [x] T027 Create root layout with metadata in `frontend/app/layout.tsx`
- [x] T028 [P] Create login page with email/password form and redirect to dashboard in `frontend/app/(auth)/login/page.tsx`
- [x] T029 [P] Create signup page with name/email/password form and redirect to dashboard in `frontend/app/(auth)/signup/page.tsx`
- [x] T030 [P] Create TaskForm component with title (required) and description (optional) inputs in `frontend/app/components/TaskForm.tsx`
- [x] T031 [P] Create StatusFilter component with all/pending/completed options in `frontend/app/components/StatusFilter.tsx`
- [x] T032 [P] Create TaskItem component with toggle/edit/delete actions in `frontend/app/components/TaskItem.tsx`
- [x] T033 Create TaskList component rendering TaskItem array with empty state in `frontend/app/components/TaskList.tsx`
- [x] T034 Create protected dashboard page with task CRUD, filtering, and refetch-on-mutation in `frontend/app/dashboard/page.tsx`
- [x] T035 Create landing page with auth-based redirect in `frontend/app/page.tsx`

**Checkpoint**: Full frontend works end-to-end with auth and task management.

---

## Phase 8: Final QA & Verification

**Purpose**: End-to-end verification against spec requirements and contracts.

- [x] T036 Run full backend test suite (`pytest backend/tests/ -v`) and verify 100% pass rate — 42/42 passed
- [x] T037 [P] Verify all API response shapes match `specs/001-rest-endpoints/contracts/openapi.yaml` contract — all fields, types, and status codes (validated via integration tests)
- [x] T038 [P] Verify user isolation across all endpoints — cross-user access blocked (403), missing auth (401), non-existent tasks (404) (validated via TestAuthErrors and TestUserIsolation test classes)
- [ ] T039 Verify end-to-end frontend flow matches all 4 user stories from spec.md acceptance scenarios (requires running servers with database — manual verification)
- [ ] T040 Run quickstart.md validation — follow setup instructions from scratch, verify both servers start and curl examples work (requires running servers with database — manual verification)

---

## Dependencies & Execution Order

### Phase Dependencies

```
Phase 1 (Setup) ✓ → Phase 2 (Foundation) ✓ → Phase 3 (Auth/US4) → Phase 4 (CRUD/US1 MVP)
                                                                   → Phase 5 (Toggle/US2)
                                                                   → Phase 6 (Filter/US3)
Phase 1 ✓ → Phase 7 (Frontend) [T022-T026 can overlap with backend Phases 3-6]
All phases → Phase 8 (Final QA)
```

### Within-Phase Dependencies

- **Phase 3**: T010 → T011
- **Phase 4**: T012 → T013 → T014 → T015 → T016 → T017
- **Phase 5**: T018 → T019
- **Phase 6**: T020 → T021
- **Phase 7**: T022 → T023 + T024 (parallel) → T025 → T026 → T027 → T028 + T029 (parallel) → T030 + T031 + T032 (parallel) → T033 → T034 → T035

### Parallel Opportunities

- T011 can run in parallel with T010 (different files — auth.py vs test_auth.py)
- T023 + T024 (frontend: types and auth config — different files)
- T028 + T029 (frontend: login and signup pages — independent)
- T030 + T031 + T032 (frontend: TaskForm, StatusFilter, TaskItem — independent components)
- T037 + T038 (verification: contract check and isolation check — independent)

---

## Implementation Strategy

### MVP First (Backend Only: Phases 1-4)

1. ~~Phase 1: Setup~~ (DONE)
2. ~~Phase 2: Foundation~~ (DONE)
3. Complete Phase 3: Authentication (T010-T011)
4. Complete Phase 4: CRUD Endpoints (T012-T017)
5. **STOP and VALIDATE**: Full CRUD lifecycle works with JWT auth

### Incremental Delivery

1. ~~Setup + Foundation~~ → Infrastructure ready (DONE)
2. Add Auth (US4) → Security layer active
3. Add CRUD (US1) → **MVP ready — test independently**
4. Add Toggle (US2) → Enhanced task management
5. Add Filter (US3) → Feature-complete backend
6. Add Frontend → End-to-end application
7. Final QA → Release ready

---

## Summary

| Metric | Value |
|--------|-------|
| Total tasks | 40 |
| Completed (Phases 1-2) | 9 tasks |
| Remaining | 31 tasks |
| Phase 3 (Auth/US4) | 2 tasks |
| Phase 4 (CRUD/US1 MVP) | 6 tasks |
| Phase 5 (Toggle/US2) | 2 tasks |
| Phase 6 (Filter/US3) | 2 tasks |
| Phase 7 (Frontend) | 14 tasks |
| Phase 8 (Final QA) | 5 tasks |
| Parallel opportunities | 5 groups |
| MVP scope | Phases 3-4 (8 tasks, since 1-2 done) |

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Phases 1-2 already implemented — existing code verified against plan.md
- Repository tests passing in `backend/tests/test_repository.py`
- Test fixtures and mock JWT helper ready in `backend/tests/conftest.py`
- The `client` fixture in conftest.py references `app.main` — will work once T016 creates `main.py`
- Commit after each task or logical group
- Stop at any checkpoint to validate independently
