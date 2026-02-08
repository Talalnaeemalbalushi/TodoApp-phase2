---
name: stateless-chat-endpoint
description: Implement stateless chat endpoint for Phase III with DB-persisted conversation history
version: 1.0.0
---

# Stateless Chat Endpoint Skill

## When to Use This Skill

Use this skill when implementing the POST /api/{user_id}/chat endpoint that must be completely stateless and rely on database persistence for conversation history and state management.

## Inputs Required

- Database schema for conversations and messages
- OpenAI Agents SDK configuration
- MCP tools server connection details
- User authentication system
- SQLModel repository implementations

## Stateless Algorithm (numbered, exact)

1. **Receive Request** - Accept POST request with user_id, optional conversation_id, and required message
2. **Validate Parameters** - Ensure user_id is valid and message is not empty
3. **Initialize Conversation** - Create new conversation in DB if conversation_id not provided
4. **Fetch History** - Retrieve existing conversation history from DB scoped by user_id and conversation_id
5. **Build Message Array** - Combine historical messages with new user message for agent context
6. **Store User Message** - Persist the incoming user message to DB with timestamp
7. **Run Agent** - Execute OpenAI agent with MCP tools, passing the complete message array
8. **Process Tool Calls** - Handle any tool calls returned by agent through MCP tools
9. **Store Assistant Response** - Save agent response to DB with timestamp
10. **Return Response** - Send back conversation_id, response string, and any tool_calls made

## Implementation Checklist (FastAPI + DB + agent runner)

- [ ] FastAPI route accepts user_id path param and JSON body with message/conversation_id
- [ ] Database session management with proper cleanup
- [ ] Conversation model with user_id foreign key and timestamps
- [ ] Message model linked to conversation with role and content
- [ ] Agent initialization with MCP tools configured
- [ ] Error handling for all failure modes
- [ ] Rate limiting and security measures
- [ ] Proper serialization of response objects
- [ ] Async/await patterns for database and agent calls

## Debug Checklist (common failure modes + fixes)

- **Conversation not resuming after restart** - Verify conversation_id is passed correctly and DB lookup works
- **Messages appearing out of order** - Check timestamp ordering in DB queries
- **Unauthorized access** - Validate user_id scoping in all queries
- **Tool calls not executing** - Confirm MCP tools server is running and accessible
- **Database connection timeouts** - Implement proper connection pooling and timeout handling
- **Memory leaks** - Ensure database sessions are properly closed after each request
- **Authentication bypass** - Verify user_id comes from authenticated context, not request body

## Definition of Done

- [ ] Endpoint handles new and existing conversations correctly
- [ ] All conversation state persisted to DB (no server memory usage)
- [ ] Works after server restart with valid conversation_id
- [ ] All queries properly scoped by user_id
- [ ] Tool calls returned and optionally persisted for debugging
- [ ] Graceful error handling for all failure modes
- [ ] Proper authentication and authorization implemented
- [ ] Tests cover success and error scenarios
- [ ] Performance acceptable under load

## Example

**Input:** POST to /api/123/chat with body `{"conversation_id": 456, "message": "Add a task to buy groceries"}`

**Output:**
```python
from fastapi import APIRouter, Depends
from sqlmodel import Session
from openai import AsyncOpenAI
from ..models import Conversation, Message
from ..repositories import ConversationRepository, MessageRepository
from ..auth import get_current_user

router = APIRouter()

@router.post("/api/{user_id}/chat")
async def chat_endpoint(
    user_id: int,
    request: ChatRequest,
    db_session: Session = Depends(get_db_session),
    current_user = Depends(get_current_user)
):
    # Verify user owns this conversation
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Unauthorized")

    conv_repo = ConversationRepository(db_session)
    msg_repo = MessageRepository(db_session)
    client = AsyncOpenAI()

    # Initialize or retrieve conversation
    if not request.conversation_id:
        conversation = await conv_repo.create_conversation(user_id)
    else:
        conversation = await conv_repo.get_conversation(request.conversation_id, user_id)
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")

    # Fetch history
    history = await msg_repo.get_messages(conversation.id)

    # Store user message
    user_message = await msg_repo.create_message(conversation.id, "user", request.message)

    # Build message array for agent
    messages = [{"role": msg.role, "content": msg.content} for msg in history]
    messages.append({"role": "user", "content": request.message})

    # Run agent with MCP tools
    response = await client.chat.completions.create(
        model="gpt-4",
        messages=messages,
        tools=mcp_tools  # Configured MCP tools
    )

    assistant_content = response.choices[0].message.content
    tool_calls = response.choices[0].message.tool_calls

    # Store assistant response
    assistant_message = await msg_repo.create_message(
        conversation.id,
        "assistant",
        assistant_content,
        tool_calls=tool_calls
    )

    return ChatResponse(
        conversation_id=conversation.id,
        response=assistant_content,
        tool_calls=tool_calls or []
    )
```