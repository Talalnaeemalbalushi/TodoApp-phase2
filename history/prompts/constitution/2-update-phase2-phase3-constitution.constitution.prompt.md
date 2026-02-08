---
id: 2
title: "Update Phase2 Phase3 Constitution"
stage: constitution
date_iso: 2026-02-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: sp.constitution
labels: ["constitution", "spec-driven-development", "todo-app", "phase2", "phase3"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
---

# Prompt

```
update contstitution # Phase II + Phase III – Todo Application Constitution

## Core Principles

### I. Spec-First Development
All contracts and behaviors MUST be defined before code implementation. Database schemas, API contracts, authentication rules, and agent behaviors MUST be documented in specifications prior to writing any code.

### II. Stateless Backend Architecture
The backend MUST be stateless. No server-side session memory or in-memory application state is allowed between requests. Every request MUST be independently reconstructable using database state and request data only.

### III. Database as Single Source of Truth
The database is the single source of truth for all application state. Tasks, conversations, messages, and user associations MUST be persisted in the database. No in-memory cache may hold authoritative state.

### IV. Tool-Driven Intelligence
The AI agent MUST perform all task-related operations exclusively via MCP tools. The agent MUST NOT simulate task changes in text without calling tools. MCP tools MUST be stateless and persist all changes to the database.

### V. Reliability Over Cleverness
The system MUST prioritize predictable, debuggable, and testable behavior over complex or implicit logic. Simplicity is preferred unless additional complexity provides clear, measurable value.

### VI. Explainable Agent Decisions
All agent actions MUST be explainable and traceable via tool_calls. Every state-changing action taken by the AI MUST correspond to an explicit MCP tool invocation.

---

## Phase II (Web Application) Standards

- REST API endpoints MUST match the specified contract:
  - GET /api/{user_id}/tasks
  - POST /api/{user_id}/tasks
  - GET /api/{user_id}/tasks/{id}
  - PUT /api/{user_id}/tasks/{id}
  - DELETE /api/{user_id}/tasks/{id}
  - PATCH /api/{user_id}/tasks/{id}/complete
- All REST API requests MUST include a valid JWT in the `Authorization: Bearer <token>` header.
- FastAPI MUST verify JWTs using the shared `BETTER_AUTH_SECRET`.
- The authenticated user ID extracted from the JWT MUST match the `{user_id}` path parameter.
  - Missing or invalid token → 401 Unauthorized
  - Token user mismatch → 403 Forbidden
- All database queries MUST be scoped by the authenticated user_id.
- The frontend (Next.js) MUST attach the JWT to every backend API request.

---

## Phase III (AI Chatbot) Standards

- The chatbot MUST expose a single stateless endpoint:
  - POST /api/{user_id}/chat
- Conversation and message history MUST be persisted in the database.
- The server MUST reconstruct conversation context from the database on every request.
- The agent MAY chain multiple MCP tools in a single turn when required.
- If task identity is ambiguous, the agent MUST resolve ambiguity via list_tasks before acting.
- The agent MUST confirm every successful action with a friendly response.
- Errors (e.g., task not found, invalid input) MUST be handled gracefully and communicated clearly.

---

## Technology Constraints

- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT-based)
- AI Framework: OpenAI Agents SDK
- MCP Server: Official MCP SDK only
- Frontend (Phase II): Next.js (App Router)
- Frontend (Phase III): OpenAI ChatKit

---

## Development Workflow

All development MUST follow the Spec-Driven Development workflow:
1. Constitution
2. Specify
3. Clarify
4. Plan
5. Tasks
6. Implement

Specifications MUST be updated before changing behavior. Implementation MUST conform to approved specs. Tests and demos MUST validate compliance with this constitution.

---

## Governance

This constitution governs all Phase II and Phase III development activities.
Deviations from this constitution REQUIRE explicit documentation and approval (ADR).
All code reviews MUST verify:
- Statelessness compliance
- MCP tool usage for AI actions
- Database-first persistence
- Authentication and user isolation

**Version**: 1.1.0
**Ratified**: 2026-02-08
**Last Amended**: 2026-02-08
```

# Response

Updated the constitution file to cover both Phase II and Phase III requirements for the Todo Application. The updated constitution includes:

1. Core principles covering spec-first development, stateless architecture, database as single source of truth, tool-driven intelligence, reliability over cleverness, and explainable agent decisions.

2. Phase II standards specifying REST API contracts, JWT authentication requirements, and user ID validation.

3. Phase III standards for the AI chatbot, including stateless endpoint design and MCP tool usage.

4. Technology constraints for both phases.

5. Development workflow requirements following Spec-Driven Development.

6. Governance requirements for code reviews and compliance verification.

## Outcome

The constitution now comprehensively covers requirements for both Phase II (Web Application) and Phase III (AI Chatbot), ensuring all development activities follow consistent principles around authentication, statelessness, database persistence, and agent behavior.

## Evaluation

The updated constitution aligns with all specified requirements:
- ✅ Covers both Phase II and Phase III requirements
- ✅ Includes all specified REST API contracts
- ✅ Defines JWT authentication requirements
- ✅ Specifies MCP tool usage for AI actions
- ✅ Maintains stateless architecture principles
- ✅ Establishes database as single source of truth
- ✅ Defines technology stack constraints
- ✅ Includes governance and compliance requirements