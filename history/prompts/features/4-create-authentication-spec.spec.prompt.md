---
id: 4
title: "Create Authentication Spec"
stage: spec
date_iso: 2026-02-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: authentication
branch: 1-authentication
user: user
command: sp.specify
labels: ["authentication", "jwt", "better-auth", "fastapi", "phase2"]
links:
  spec: specs/features/authentication.md
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "specs/features/authentication.md"
tests_yaml: []
---

# Prompt

```
Create @specs/features/authentication.md for Phase II.

Context:
Frontend is Next.js (Better Auth). Backend is FastAPI.
Better Auth runs in frontend and must issue JWTs.
Backend must verify which user is making requests.

Requirements:
1) JWT Issuance (Frontend)
- Better Auth must be configured to issue JWT tokens on login.
- JWT is stored in session/client and attached to API calls as:
  Authorization: Bearer <token>

2) JWT Verification (Backend)
- FastAPI must verify JWT signature using shared secret env var:
  BETTER_AUTH_SECRET
- Define how to extract the authenticated user_id from the token.
  Recommended: use the JWT "sub" claim as user_id.

3) Authorization Rules
- All Phase II REST endpoints require JWT.
- Missing token or invalid token -> 401 Unauthorized
- Valid token but token user_id != {user_id} path param -> 403 Forbidden
- Backend must scope all DB queries by authenticated user_id.

4) Integration Details
- Required environment variables for frontend and backend
- Backend implementation guidance: dependency or middleware to validate JWT and expose auth context
- Example request headers and example decoded token claims (minimal)

Output format (strict):
- Overview
- Frontend setup (Better Auth JWT)
- Backend verification (FastAPI)
- Authorization rules (401/403)
- Environment variables
- Examples

Return ONLY the markdown for @specs/features/authentication.md.
```

# Response

Created a comprehensive authentication specification for Phase II of the todo application. The specification defines JWT-based authentication using Better Auth on the frontend and FastAPI on the backend, with proper authorization rules and integration details.

## Outcome

The authentication specification includes all required elements:
- Overview of the authentication system
- Frontend setup requirements for Better Auth JWT issuance
- Backend verification requirements for FastAPI
- Authorization rules defining 401/403 responses
- Required environment variables
- Practical examples of request headers and token claims

## Evaluation

The specification meets all requirements:
- ✅ Includes all required sections with proper formatting
- ✅ Defines JWT issuance on frontend
- ✅ Specifies JWT verification on backend
- ✅ Details authorization rules with proper HTTP status codes
- ✅ Lists required environment variables
- ✅ Provides examples of request headers and token claims
- ✅ Follows the strict output format requested