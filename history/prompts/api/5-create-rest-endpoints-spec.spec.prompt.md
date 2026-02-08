---
id: 5
title: "Create Rest Endpoints Spec"
stage: spec
date_iso: 2026-02-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: api
branch: 1-api
user: user
command: sp.specify
labels: ["api", "rest", "endpoints", "phase2", "todo", "authentication"]
links:
  spec: specs/api/rest-endpoints.md
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "specs/api/rest-endpoints.md"
tests_yaml: []
---

# Prompt

```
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
```

# Response

Created a comprehensive specification for the REST API endpoints for Phase II of the multi-user Todo web application. The specification includes all required endpoints with detailed information about authentication, parameters, request/response bodies, and error handling.

## Outcome

The REST API specification includes all required sections with detailed information about:
- API overview and purpose
- Authentication requirements using JWT
- Complete endpoint list with HTTP methods and paths
- Request parameters (path and query)
- Request body formats for POST and PUT endpoints
- Response shapes for all endpoints
- Error cases and corresponding HTTP status codes

## Evaluation

The specification meets all requirements:
- ✅ Includes all required sections with proper formatting
- ✅ Defines all 6 required endpoints with method and path
- ✅ Specifies authentication requirements with JWT
- ✅ Details request parameters including the status query parameter
- ✅ Defines request bodies for POST and PUT methods
- ✅ Provides response shapes for all endpoints
- ✅ Documents all relevant error cases with status codes
- ✅ Enforces user isolation and authorization rules