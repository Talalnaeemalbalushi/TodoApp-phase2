# Feature Specification: REST API Endpoints

**Feature Branch**: `001-rest-endpoints`
**Created**: 2026-02-08
**Status**: Draft
**Input**: User description: "REST API endpoints for Phase II multi-user Todo application with JWT authentication, user isolation, and full CRUD operations on tasks."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create and Manage Tasks (Priority: P1)

As an authenticated user, I want to create, view, update, and delete my tasks through the API so that I can manage my to-do list programmatically.

**Why this priority**: Core CRUD operations are the foundation of the entire application. Without task management, no other functionality has value.

**Independent Test**: Can be fully tested by authenticating a user, creating a task, reading it back, updating it, and deleting it — validates the complete task lifecycle.

**Acceptance Scenarios**:

1. **Given** an authenticated user with a valid JWT, **When** they send a POST request with a title, **Then** a new task is created and returned with an assigned ID, the user's ID, default completed=false, and timestamps.
2. **Given** an authenticated user who owns tasks, **When** they send a GET request to the tasks list endpoint, **Then** all their tasks are returned as an array.
3. **Given** an authenticated user who owns a task, **When** they send a PUT request with an updated title, **Then** the task is updated and the new data is returned.
4. **Given** an authenticated user who owns a task, **When** they send a DELETE request for that task, **Then** the task is permanently removed and a success response is returned.

---

### User Story 2 - Toggle Task Completion (Priority: P2)

As an authenticated user, I want to mark tasks as completed or uncompleted so that I can track my progress.

**Why this priority**: Task completion tracking is the primary value proposition of a to-do application, second only to basic CRUD.

**Independent Test**: Can be fully tested by creating a task, toggling its completion status, and verifying the boolean flips each time.

**Acceptance Scenarios**:

1. **Given** an authenticated user with an incomplete task, **When** they send a PATCH request to the complete endpoint, **Then** the task's completed status is toggled to true and the updated task is returned.
2. **Given** an authenticated user with a completed task, **When** they send a PATCH request to the complete endpoint again, **Then** the task's completed status is toggled back to false.

---

### User Story 3 - Filter Tasks by Status (Priority: P3)

As an authenticated user, I want to filter my task list by completion status so that I can focus on pending or completed items.

**Why this priority**: Filtering improves usability but is not required for core task management. Users can still manage tasks without it.

**Independent Test**: Can be fully tested by creating tasks with different completion states and requesting filtered lists by status.

**Acceptance Scenarios**:

1. **Given** an authenticated user with both completed and pending tasks, **When** they request tasks with status=pending, **Then** only incomplete tasks are returned.
2. **Given** an authenticated user with both completed and pending tasks, **When** they request tasks with status=completed, **Then** only completed tasks are returned.
3. **Given** an authenticated user, **When** they request tasks with status=all or no status parameter, **Then** all tasks are returned regardless of completion state.

---

### User Story 4 - Secure User Isolation (Priority: P1)

As an authenticated user, I want my tasks to be completely isolated from other users so that no one else can view, modify, or delete my data.

**Why this priority**: Security and data isolation are foundational — equal priority to CRUD. Without user isolation, the application is not viable for multi-user use.

**Independent Test**: Can be fully tested by authenticating as User A, creating tasks, then authenticating as User B and attempting to access User A's tasks — all attempts must be rejected.

**Acceptance Scenarios**:

1. **Given** a request without a JWT token, **When** any API endpoint is called, **Then** a 401 Unauthorized response is returned.
2. **Given** a request with an expired or malformed JWT, **When** any API endpoint is called, **Then** a 401 Unauthorized response is returned.
3. **Given** User A is authenticated, **When** they attempt to access User B's tasks by using User B's user_id in the URL path, **Then** a 403 Forbidden response is returned.
4. **Given** an authenticated user, **When** they request a task ID that does not exist or belongs to another user, **Then** a 404 Not Found response is returned.

---

### Edge Cases

- What happens when a user creates a task with an empty or whitespace-only title? The system must reject it with a validation error.
- What happens when a user sends a PUT request with no body or missing required fields? The system must return a 422 validation error.
- What happens when a user attempts to access a task ID that is not a valid number? The system must return a 422 or 404 error.
- What happens when a user sends a request with a valid JWT but the user account no longer exists in the database? The system must return 401.
- What happens when the database is unreachable? The system must return 500 with no sensitive information leaked.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST require a valid JWT in the `Authorization: Bearer <token>` header for all API endpoints.
- **FR-002**: System MUST verify JWTs using the shared secret (BETTER_AUTH_SECRET) and extract the authenticated user ID from the token payload.
- **FR-003**: System MUST reject requests where the authenticated user ID does not match the `{user_id}` path parameter with a 403 Forbidden response.
- **FR-004**: System MUST reject requests with missing, expired, or malformed JWTs with a 401 Unauthorized response.
- **FR-005**: System MUST support listing all tasks for an authenticated user via `GET /api/{user_id}/tasks`.
- **FR-006**: System MUST support creating a new task via `POST /api/{user_id}/tasks` with a required title and optional description.
- **FR-007**: System MUST support retrieving a single task via `GET /api/{user_id}/tasks/{id}`, returning 404 if the task does not exist or does not belong to the user.
- **FR-008**: System MUST support updating a task's title and description via `PUT /api/{user_id}/tasks/{id}`.
- **FR-009**: System MUST support deleting a task via `DELETE /api/{user_id}/tasks/{id}`.
- **FR-010**: System MUST support toggling a task's completed status via `PATCH /api/{user_id}/tasks/{id}/complete`.
- **FR-011**: System MUST support filtering the task list by completion status using the `status` query parameter with values "all", "pending", or "completed" (default: "all").
- **FR-012**: System MUST scope all database queries by the authenticated user ID to enforce strict data isolation between users.
- **FR-013**: System MUST validate request bodies and return 422 Unprocessable Entity for invalid input (e.g., missing required title field).
- **FR-014**: System MUST return 500 Internal Server Error for unexpected failures without leaking sensitive internal details.
- **FR-015**: Each task MUST have an ID, user ID, title, description, completed flag, created timestamp, and updated timestamp.
- **FR-016**: New tasks MUST default to completed=false when created.

### Key Entities

- **User**: Represents an authenticated person using the application. Identified by a unique user ID extracted from their JWT. Each user owns zero or more tasks.
- **Task**: Represents a to-do item belonging to a user. Has a title (required), description (optional), completed status (boolean), and automatic timestamps for creation and last update. A task always belongs to exactly one user.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Authenticated users can perform all CRUD operations (create, read, update, delete) on their tasks successfully within a single session.
- **SC-002**: Users can toggle task completion status and the change persists across subsequent requests.
- **SC-003**: Users can filter their task list by pending, completed, or all statuses and receive correctly filtered results.
- **SC-004**: 100% of requests without valid authentication are rejected before any data access occurs.
- **SC-005**: 100% of requests attempting to access another user's data are rejected with no data leakage.
- **SC-006**: All validation errors return clear, actionable error responses indicating what input was invalid.
- **SC-007**: All API responses include consistent task representation with all defined fields (ID, user ID, title, description, completed, timestamps).

## Assumptions

- JWT tokens are issued by an external authentication system (Better Auth) and contain a user ID claim in their payload.
- The BETTER_AUTH_SECRET environment variable is available to the backend at runtime for JWT verification.
- Task IDs are auto-generated integers assigned by the database.
- Timestamps are stored and returned in ISO 8601 UTC format.
- The DELETE endpoint performs a hard delete (permanent removal), not a soft delete.
- Task titles have a reasonable maximum length enforced at the application level.
- The API does not support pagination for the task list in this phase (assumed manageable list sizes per user).
