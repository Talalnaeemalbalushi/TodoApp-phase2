# Research: REST API Endpoints (Phase II)

**Feature**: 001-rest-endpoints
**Date**: 2026-02-08

## Research Tasks

### R1: JWT Library for FastAPI

**Decision**: python-jose with cryptography backend
**Rationale**: python-jose is the standard JWT library for FastAPI projects. It supports HS256 (the algorithm Better Auth uses by default), handles expiration checking automatically, and is well-documented in FastAPI's official security guide.
**Alternatives considered**:
- PyJWT: Simpler API but python-jose is more commonly used in FastAPI ecosystems and supports more algorithms if needed later.
- authlib: Full OAuth2 library — overkill for simple JWT verification.

### R2: Better Auth JWT Token Structure

**Decision**: Extract user ID from the "sub" (subject) claim per JWT standard (RFC 7519)
**Rationale**: Better Auth follows the JWT standard and places the user identifier in the "sub" claim. The authentication.md spec explicitly states: "use the JWT 'sub' claim as the user_id."
**Alternatives considered**:
- Custom claim name: Would require non-standard configuration. The "sub" claim is the JWT standard for subject identification.

### R3: SQLModel Sync vs Async

**Decision**: Use synchronous SQLModel with standard Engine (not async)
**Rationale**: SQLModel's async support is less mature. For Phase II's scale (single-user-at-a-time), synchronous operations are simpler, more debuggable, and fully sufficient. This aligns with constitution principle V (Reliability Over Cleverness).
**Alternatives considered**:
- Async SQLModel with AsyncSession: More concurrent throughput but adds complexity (async context managers, async generators for dependencies). Not needed at Phase II scale.

### R4: Database Migration Strategy

**Decision**: Use SQLModel.metadata.create_all() for Phase II; defer Alembic migrations to production readiness
**Rationale**: Phase II is development/prototyping. create_all() is simpler and sufficient. Alembic adds operational overhead that isn't justified until the schema is stable.
**Alternatives considered**:
- Alembic from day one: More production-ready but unnecessary overhead for a schema that may still evolve during Phase II development.

### R5: CORS Configuration

**Decision**: Allow frontend origin explicitly (e.g., http://localhost:3000 for development)
**Rationale**: FastAPI's CORSMiddleware needs explicit origin configuration. Wildcard (*) is not compatible with credentials (Authorization headers). The frontend URL must be explicitly listed.
**Alternatives considered**:
- Wildcard CORS: Does not work with Authorization headers. Not viable.
- Proxy through Next.js: Adds complexity; direct CORS is simpler and standard.

### R6: Error Response Format

**Decision**: Use FastAPI's default error response format: `{"detail": "Error message"}`
**Rationale**: Consistent with FastAPI conventions. HTTPException automatically produces this format. Pydantic validation errors produce `{"detail": [{...}]}` with field-level details. Both are standard and well-understood by frontend developers.
**Alternatives considered**:
- Custom error envelope: Adds complexity without clear benefit for Phase II. Can be standardized later if needed.

## Unresolved Items

None — all technical decisions are resolved.
