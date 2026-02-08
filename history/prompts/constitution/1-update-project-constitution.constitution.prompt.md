---
id: 1
title: "Update Project Constitution"
stage: constitution
date_iso: 2026-02-08
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: sp.constitution
labels: ["constitution", "spec-driven-development", "todo-chatbot"]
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
Project: Phase III – Todo AI Chatbot (Basic Level) using Spec-Driven Development

Core principles:
- Spec-first development (contracts and behavior defined before code)
- Stateless backend architecture (no server-side session memory)
- Database as the single source of truth
- Tool-driven intelligence (agent must act only via MCP tools)
- Reliability over cleverness (predictable, debuggable behavior)

Key standards:
- All task operations (add, list, update, complete, delete) MUST be performed via MCP tools
- MCP tools MUST be stateless and persist state only in the database
- Chat endpoint MUST be stateless and reconstruct context from the database on every request
- Agent decisions MUST be explainable through tool_calls
- All database queries MUST be scoped by user_id
- Tool schemas MUST enforce strict types and enums (e.g., status ∈ {all, pending, completed})
- Errors MUST be handled gracefully and returned in user-friendly language

Constraints:
- Backend: Python FastAPI
- AI Framework: OpenAI Agents SDK
- MCP Server: Official MCP SDK only
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Frontend: OpenAI ChatKit
- Authentication: Better Auth
- Single chat endpoint: POST /api/{user_id}/chat
- Server holds NO in-memory state between requests

Behavioral rules:
- The agent MUST infer intent from natural language and select appropriate MCP tool(s)
- The agent MAY chain multiple MCP tools in one turn when required
- If task identity is ambiguous, the agent MUST resolve via list_tasks before acting
- The agent MUST confirm every successful action with a friendly response
- The agent MUST NOT simulate task changes in text without calling tools
- The agent MUST NOT invent tasks or task IDs

Conversation handling:
- Conversation and message history MUST be persisted in the database
- conversation_id MUST allow resuming context after server restart
- History provided to the agent MUST come exclusively from the database
- The server MUST be ready to handle any request independently

Success criteria:
- Users can manage todos entirely via natural language
- All basic task flows work end-to-end (add, list, update, complete, delete)
- Conversations resume correctly after backend restart
- MCP tool usage is visible and traceable via tool_calls
- System passes judge testing without crashes, hallucinations, or state leaks
```

# Response

Created a comprehensive constitution file for the Phase III Todo AI Chatbot project that enforces spec-driven development, stateless architecture, and tool-driven intelligence principles. The constitution includes core principles, additional constraints, development workflow guidelines, and governance rules.

## Outcome

The project constitution has been successfully updated with all the required principles and constraints from the user input. The constitution document now serves as the authoritative guide for the development of the Phase III Todo AI Chatbot, ensuring all team members follow consistent principles around spec-first development, stateless architecture, and tool-driven intelligence.

## Evaluation

The updated constitution aligns with all specified requirements:
- ✅ Enforces spec-first development principles
- ✅ Mandates stateless backend architecture
- ✅ Establishes database as single source of truth
- ✅ Requires tool-driven intelligence via MCP tools
- ✅ Specifies all technical constraints and standards
- ✅ Defines behavioral rules for the AI agent
- ✅ Addresses conversation handling requirements
- ✅ Sets clear success criteria