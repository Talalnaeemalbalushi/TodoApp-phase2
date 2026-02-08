---
id: 3
title: "Create Database Schema Spec"
stage: spec
date_iso: 2026-02-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: database
branch: 1-database
user: user
command: sp.specify
labels: ["database", "schema", "sqlmodel", "phase2", "phase3"]
links:
  spec: specs/database/schema.md
  ticket: null
  adr: null
  pr: null
files_yaml:
  - "specs/database/schema.md"
tests_yaml: []
---

# Prompt

```
Create @specs/database/schema.md for Phase II + Phase III.

Context:
We are building a multi-user todo web app (Phase II) and then adding an AI chatbot layer (Phase III).
Stack: FastAPI + SQLModel + Neon Postgres + Better Auth (JWT).
Phase III adds conversation persistence for a stateless chat endpoint.

Requirements:
1) Define database tables and SQLModel models for:
A) Task: id (int PK), user_id (string), title (1–200), description (optional, validate max 1000), completed (bool default false), created_at, updated_at
B) Conversation: id (int PK), user_id (string), created_at, updated_at
C) Message: id (int PK), user_id (string), conversation_id (FK -> conversation.id), role ("user"|"assistant"), content (text), created_at

2) Relationships:
- Conversation has many Messages
- Message belongs to Conversation
- Enforce ownership via user_id scoping in all queries

3) Indexes:
- tasks.user_id
- tasks.completed (recommended)
- conversations.user_id
- messages.conversation_id
- messages.user_id (recommended)

4) Document:
- nullable vs non-nullable clearly
- how updated_at is set (recommend app-level)
- migration approach (Alembic recommended)
- env var: DATABASE_URL

Strict formatting:
- Use markdown headings: Tables Overview, Relationships, Indexes, SQLModel Model Sketches, Migration Notes
- No unrelated fields (no due_date, no priority)

Return ONLY the markdown content for @specs/database/schema.md.
```

# Response

Created a comprehensive database schema specification for the Phase II + Phase III todo application. The specification defines the required tables (Task, Conversation, Message) with proper field definitions, relationships, indexes, and SQLModel sketches.

## Outcome

The database schema specification includes all required elements:
- Complete table definitions with proper field types and constraints
- Clear indication of nullable vs non-nullable fields
- Defined relationships between entities
- Recommended indexes for optimal performance
- SQLModel code sketches for implementation
- Migration notes with Alembic recommendation

## Evaluation

The specification meets all requirements:
- ✅ Defines all required tables with specified fields
- ✅ Identifies nullable vs non-nullable fields clearly
- ✅ Documents relationships between entities
- ✅ Specifies required indexes
- ✅ Includes SQLModel model sketches
- ✅ Contains migration notes with Alembic recommendation
- ✅ Follows the required markdown headings structure
- ✅ Omits unrelated fields as specified