# Quickstart: REST API Endpoints (Phase II)

**Feature**: 001-rest-endpoints
**Date**: 2026-02-08

## Prerequisites

- Python 3.11+
- Node.js 20+
- Neon PostgreSQL database (with DATABASE_URL connection string)
- BETTER_AUTH_SECRET (shared secret for JWT verification)

## Backend Setup

```bash
# 1. Navigate to backend
cd backend

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate   # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env with your DATABASE_URL and BETTER_AUTH_SECRET

# 5. Create database tables
python -c "from app.database import create_tables; create_tables()"

# 6. Start the server
uvicorn app.main:app --reload --port 8000
```

## Frontend Setup

```bash
# 1. Navigate to frontend
cd frontend

# 2. Install dependencies
npm install

# 3. Configure environment
cp .env.local.example .env.local
# Edit .env.local with Better Auth config and backend URL

# 4. Start the dev server
npm run dev
```

## Environment Variables

### Backend (.env)

```
DATABASE_URL=postgresql://user:password@host/dbname?sslmode=require
BETTER_AUTH_SECRET=your-shared-secret-here
FRONTEND_URL=http://localhost:3000
```

### Frontend (.env.local)

```
NEXT_PUBLIC_API_URL=http://localhost:8000
BETTER_AUTH_SECRET=your-shared-secret-here
BETTER_AUTH_URL=http://localhost:3000
```

## Quick Verification

Once both servers are running:

1. Open http://localhost:3000 in your browser
2. Sign up for an account
3. Log in
4. Create a task from the dashboard
5. Verify the task appears in the list

### API Test (curl)

```bash
# Replace TOKEN with a valid JWT from Better Auth
TOKEN="your-jwt-token"
USER_ID="your-user-id"

# Create a task
curl -X POST http://localhost:8000/api/$USER_ID/tasks \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title": "Test task", "description": "Testing the API"}'

# List tasks
curl http://localhost:8000/api/$USER_ID/tasks \
  -H "Authorization: Bearer $TOKEN"
```

## Running Tests

```bash
cd backend
pytest tests/ -v
```
