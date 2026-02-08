# REST API Endpoints: Phase II

## Overview

This specification defines the REST API endpoints for the multi-user Todo web application in Phase II. The API provides comprehensive CRUD operations for managing user-owned tasks, with robust authentication and user isolation mechanisms. All endpoints require JWT authentication and enforce strict user access controls.

## Authentication requirements

All API endpoints require a valid JWT to be included in the request header as `Authorization: Bearer <token>`. The JWT must be verified using the BETTER_AUTH_SECRET, and the authenticated user ID must match the {user_id} path parameter. Requests without proper authentication will receive 401 Unauthorized responses. Requests attempting to access resources belonging to other users will receive 403 Forbidden responses.

## Endpoint list (method, path)

1. `GET /api/{user_id}/tasks` - List all tasks for authenticated user
2. `POST /api/{user_id}/tasks` - Create a new task for the user
3. `GET /api/{user_id}/tasks/{id}` - Get details of a single task owned by user
4. `PUT /api/{user_id}/tasks/{id}` - Update title and/or description of a task
5. `DELETE /api/{user_id}/tasks/{id}` - Delete a task owned by user
6. `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completed boolean of a task

## Request parameters

Path Parameters:
- `{user_id}` (required): The ID of the user whose tasks are being accessed. Must match the authenticated user's ID.
- `{id}` (required for single-task endpoints): The ID of the specific task being accessed.

Query Parameters (for GET /api/{user_id}/tasks):
- `status` (optional): Filter tasks by completion status. Valid values are "all", "pending", or "completed". Default is "all".

## Request body (if any)

POST /api/{user_id}/tasks:
```json
{
  "title": "Task title (required)",
  "description": "Task description (optional)"
}
```

PUT /api/{user_id}/tasks/{id}:
```json
{
  "title": "Task title (required)",
  "description": "Task description (optional)"
}
```

## Response shape

GET /api/{user_id}/tasks (Success 200):
```json
[
  {
    "id": 1,
    "user_id": "user123",
    "title": "Sample task",
    "description": "Description of the task",
    "completed": false,
    "created_at": "2023-01-01T00:00:00Z",
    "updated_at": "2023-01-01T00:00:00Z"
  }
]
```

POST /api/{user_id}/tasks (Success 201):
```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Sample task",
  "description": "Description of the task",
  "completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

GET /api/{user_id}/tasks/{id} (Success 200):
```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Sample task",
  "description": "Description of the task",
  "completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

PUT /api/{user_id}/tasks/{id} (Success 200):
```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Updated task title",
  "description": "Updated description of the task",
  "completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-02T00:00:00Z"
}
```

PATCH /api/{user_id}/tasks/{id}/complete (Success 200):
```json
{
  "id": 1,
  "user_id": "user123",
  "title": "Sample task",
  "description": "Description of the task",
  "completed": true,
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-02T00:00:00Z"
}
```

## Error cases

401 Unauthorized: Returned when no JWT is provided in the request header or when the JWT is invalid/expired.

403 Forbidden: Returned when the authenticated user ID does not match the {user_id} path parameter, indicating an attempt to access another user's resources.

404 Not Found: Returned when the requested task ID does not exist or does not belong to the authenticated user.

422 Unprocessable Entity: Returned when the request body contains invalid data that fails validation (e.g., missing required fields).

500 Internal Server Error: Returned when an unexpected server error occurs during request processing.