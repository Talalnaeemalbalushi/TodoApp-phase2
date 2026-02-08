---
name: phase3-orchestrator
description: End-to-end playbook for building Phase III Todo AI Chatbot with Spec-Kit Plus workflow
version: 1.0.0
---

# Phase III Orchestrator Skill

## When to Use This Skill

Use this skill when building the Phase III "Todo AI Chatbot (Basic Level)" from scratch using the complete tech stack (ChatKit frontend, FastAPI backend, OpenAI Agents SDK, MCP tools, SQLModel ORM, Neon Postgres, Better Auth).

## Inputs Required

- Feature specifications for the todo chatbot
- Database schema requirements
- MCP tool specifications
- Chat endpoint requirements
- Authentication requirements

## Process Steps

1. **Write Specifications First** - Create comprehensive spec.md defining all features, user flows, and acceptance criteria
2. **Design Database Schema** - Define SQLModel models for users, conversations, messages, and tasks with proper relationships
3. **Build MCP Tools Layer** - Implement stateless MCP tools that persist data to DB (add_task, list_tasks, complete_task, delete_task, update_task)
4. **Wire Up Agent System** - Connect OpenAI Agents SDK to MCP tools with proper error handling and tool chaining support
5. **Implement Stateless Chat Endpoint** - Create POST /api/{user_id}/chat that fetches history, stores messages, and runs agent
6. **Develop Frontend Integration** - Connect ChatKit frontend to backend API with proper authentication flow
7. **Write Comprehensive Tests** - Create unit, integration, and end-to-end tests covering all components
8. **Document with README** - Provide setup instructions, API documentation, and usage examples
9. **Create Demo Script** - Write automated demo showcasing all major features
10. **Perform Quality Assurance** - Run security scans, performance tests, and user acceptance validation

## Quality Gates / Definition of Done

- [ ] All specifications are written and validated
- [ ] Database migrations work correctly
- [ ] MCP tools are stateless and persist to DB
- [ ] Chat endpoint is truly stateless and resumes properly after restart
- [ ] Authentication works end-to-end
- [ ] All tests pass (unit, integration, e2e)
- [ ] README includes complete setup guide
- [ ] Demo script showcases all features
- [ ] No server-side state is maintained between requests

## Output Format

When using this skill, the assistant should output:
- Progress status for each process step
- Created files and their purposes
- Configuration requirements
- Environment variables needed
- Test results and coverage metrics
- Final validation checklist

## Example

**Input:** Build a todo chatbot that allows users to manage tasks through natural language conversations

**Output:** Complete Phase III application with:
- Spec-first development approach
- Stateless architecture with DB as source of truth
- MCP tools for all todo operations
- Working chat interface
- Proper authentication and authorization
- Full test coverage and documentation