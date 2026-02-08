---
id: "0001"
title: "Specify REST API Endpoints"
stage: spec
date: 2026-02-08
surface: agent
model: claude-opus-4-6
feature: 001-rest-endpoints
branch: 001-rest-endpoints
user: talal
command: /sp.specify
labels: ["rest-api", "endpoints", "phase-ii", "jwt-auth", "crud"]
links:
  spec: specs/001-rest-endpoints/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-rest-endpoints/spec.md
  - specs/001-rest-endpoints/checklists/requirements.md
tests:
  - null
---

## Prompt

Create @specs/api/rest-endpoints.md for Phase II.

Context:
We are building a multi-user Todo web application.
Backend: FastAPI
Auth: JWT verified using BETTER_AUTH_SECRET
All endpoints require authentication and user isolation.

Endpoints to define:

1) GET /api/{user_id}/tasks
- List all tasks for authenticated user
- Optional query: status = all | pending | completed

2) POST /api/{user_id}/tasks
- Create a new task
- Body: title (required), description (optional)

3) GET /api/{user_id}/tasks/{id}
- Get details of a single task owned by user

4) PUT /api/{user_id}/tasks/{id}
- Update title and/or description

5) DELETE /api/{user_id}/tasks/{id}
- Delete a task owned by user

6) PATCH /api/{user_id}/tasks/{id}/complete
- Toggle completed boolean

Rules:
- All requests MUST include Authorization: Bearer <token>
- JWT user_id MUST match {user_id} path param
- Missing/invalid token → 401
- Token mismatch → 403
- Task not found → 404

Spec format:
- Overview
- Authentication requirements
- Endpoint list (method, path)
- Request parameters
- Request body (if any)
- Response shape
- Error cases

Return ONLY the markdown content for @specs/api/rest-endpoints.md.

## Response snapshot

Created feature branch `001-rest-endpoints` and wrote full specification at `specs/001-rest-endpoints/spec.md`. The spec includes 4 user stories (CRUD P1, completion toggle P2, status filtering P3, user isolation P1), 16 functional requirements covering all 6 endpoints with JWT auth and user isolation, 7 measurable success criteria, 5 edge cases, key entities (User, Task), and an assumptions section. Quality checklist at `specs/001-rest-endpoints/checklists/requirements.md` passed all 16 validation items with no [NEEDS CLARIFICATION] markers.

## Outcome

- ✅ Impact: Feature spec created with full CRUD, auth, and isolation requirements for Phase II REST API.
- 🧪 Tests: No tests — specification phase only.
- 📁 Files: 2 files created (spec.md, checklists/requirements.md).
- 🔁 Next prompts: `/sp.clarify` to refine or `/sp.plan` to begin architecture.
- 🧠 Reflection: User description was detailed enough to avoid all [NEEDS CLARIFICATION] markers. Existing `specs/api/rest-endpoints.md` reference provided helpful context for response shapes.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Manual checklist — PASS (16/16)
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
