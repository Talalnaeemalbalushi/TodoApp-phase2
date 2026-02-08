# Authentication Feature: Phase II

## Overview

This specification defines the authentication system for Phase II of the todo application. The system implements JWT-based authentication using Better Auth on the frontend and FastAPI on the backend. The authentication mechanism ensures secure user identification and proper authorization across all REST endpoints.

## Frontend Setup (Better Auth JWT)

Better Auth must be configured on the frontend to issue JWT tokens upon successful user login. The JWT tokens are stored in the client session and attached to all API requests as an Authorization header with the format: `Authorization: Bearer <token>`. The frontend application must ensure that all requests to the backend include this authentication token.

## Backend Verification (FastAPI)

FastAPI must verify the JWT signature using the shared secret environment variable `BETTER_AUTH_SECRET`. The backend implementation should include a dependency or middleware that validates the JWT and extracts the authenticated user ID from the token. The recommended approach is to use the JWT "sub" claim as the user_id to identify the authenticated user.

## Authorization Rules (401/403)

All Phase II REST endpoints require a valid JWT for access. The system must implement the following authorization rules:

- Missing token or invalid token should result in a 401 Unauthorized response
- Valid token but mismatch between token user_id and the {user_id} path parameter should result in a 403 Forbidden response
- When a valid token is present, the backend must scope all database queries by the authenticated user_id to ensure data isolation between users

## Environment Variables

Required environment variables for the authentication system:

- `BETTER_AUTH_SECRET`: Shared secret used by FastAPI to verify JWT signatures
- [Additional environment variables as needed by Better Auth for frontend configuration]

## Examples

Example request header:
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c
```

Example decoded token claims:
```
{
  "sub": "user-123",
  "name": "John Doe",
  "iat": 1516239022
}
```

In this example, the user_id would be extracted from the "sub" claim as "user-123".