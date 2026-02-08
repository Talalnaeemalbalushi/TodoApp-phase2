# Todo Evolution - Phase III

A production-ready, multi-user todo application with JWT authentication, built with FastAPI backend and Next.js frontend using the Backend-for-Frontend (BFF) pattern.

## Features

✅ **Authentication & Security**
- Email/password authentication via Better Auth
- JWT-based authorization with HS256 signing
- httpOnly session cookies
- Server-side JWT generation (BFF pattern)
- User data isolation

✅ **Task Management**
- Create, read, update, delete tasks
- Toggle completion status
- Filter by status (all/pending/completed)
- Real-time updates

✅ **Architecture**
- Backend-for-Frontend (BFF) layer
- Stateless FastAPI backend
- Server-rendered Next.js frontend
- PostgreSQL database (Neon serverless)

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLModel** - SQL database with Pydantic models
- **python-jose** - JWT token handling
- **Uvicorn** - ASGI server
- **PostgreSQL** - Database (Neon serverless)

### Frontend
- **Next.js 16** - React framework with App Router
- **Better Auth** - Authentication library
- **TypeScript** - Type-safe JavaScript
- **Tailwind CSS** - Utility-first CSS framework
- **jose** - JWT signing/verification

## Project Structure

```
Phase-03/
├── backend/                  # FastAPI backend
│   ├── app/
│   │   ├── auth.py          # JWT verification
│   │   ├── config.py        # Environment configuration
│   │   ├── database.py      # Database setup
│   │   ├── main.py          # FastAPI app
│   │   ├── models.py        # SQLModel models
│   │   ├── repository.py    # Database operations
│   │   └── routes/
│   │       └── tasks.py     # Task endpoints
│   ├── tests/               # Pytest test suite
│   ├── requirements.txt     # Python dependencies
│   ├── Procfile            # Railway/Render deployment
│   └── .env.example        # Environment template
│
├── frontend/                # Next.js frontend
│   ├── app/
│   │   ├── api/            # BFF API routes
│   │   │   └── tasks/      # Task proxy endpoints
│   │   ├── (auth)/         # Auth pages (login/signup)
│   │   ├── components/     # React components
│   │   ├── dashboard/      # Dashboard page
│   │   ├── lib/
│   │   │   ├── api.ts      # API client (calls BFF)
│   │   │   ├── auth.ts     # Better Auth config
│   │   │   ├── auth-client.ts  # Client hooks
│   │   │   └── bff-auth.ts # BFF JWT generation
│   │   └── types/          # TypeScript types
│   ├── middleware.ts       # Route protection
│   ├── package.json        # Node dependencies
│   └── .env.local.example  # Environment template
│
├── specs/                   # Feature specifications
├── history/                 # Prompt history records
├── BFF_IMPLEMENTATION.md   # BFF architecture docs
├── DEPLOYMENT.md           # Deployment guide
└── README.md               # This file
```

## Quick Start

### Prerequisites

- Node.js 20+
- Python 3.11+
- PostgreSQL database (or Neon account)
- npm or pnpm

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/todo-evolution-phase3.git
cd todo-evolution-phase3
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your DATABASE_URL and BETTER_AUTH_SECRET

# Run migrations (if needed)
# Tables are auto-created on first run

# Start backend
uvicorn app.main:app --reload
```

Backend will run on http://localhost:8000

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.local.example .env
# Edit .env with your DATABASE_URL and BETTER_AUTH_SECRET

# Run Better Auth migration (first time only)
npm run migrate  # or: node scripts/migrate.js

# Start frontend
npm run dev
```

Frontend will run on http://localhost:3000

### 4. Test the App

1. Open http://localhost:3000
2. Click "Sign up" and create an account
3. Create some tasks
4. Toggle completion, edit, delete
5. Test filtering by status
6. Sign out and sign back in

## Environment Variables

### Backend (.env)

```bash
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require
BETTER_AUTH_SECRET=your-secret-key-here
FRONTEND_URL=http://localhost:3000
```

### Frontend (.env)

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
BETTER_AUTH_SECRET=same-as-backend-secret
BETTER_AUTH_URL=http://localhost:3000
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require
```

**Important:** `BETTER_AUTH_SECRET` must be identical in both frontend and backend!

Generate a secure secret:
```bash
openssl rand -hex 32
```

## Testing

### Backend Tests

```bash
cd backend
pytest                    # Run all tests
pytest -v                # Verbose output
pytest --cov=app         # With coverage
```

Test coverage:
- ✅ 7 authentication tests
- ✅ 6 repository tests
- ✅ 29 route tests
- **Total: 42 tests**

### Frontend Tests

```bash
cd frontend
npm run lint             # ESLint
npx tsc --noEmit        # Type checking
```

## API Documentation

Once backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Endpoints

**Authentication:**
- `POST /api/auth/signup` - Create account (via Better Auth)
- `POST /api/auth/login` - Login (via Better Auth)

**Tasks (requires authentication):**
- `GET /api/tasks` - List all tasks
- `POST /api/tasks` - Create task
- `GET /api/tasks/{id}` - Get task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task
- `PATCH /api/tasks/{id}/complete` - Toggle completion

**Note:** Frontend calls Next.js BFF routes (e.g., `/api/tasks`), which proxy to FastAPI.

## Architecture

### BFF Pattern

```
┌─────────┐        ┌──────────────┐        ┌─────────┐
│ Browser │ ────▶  │  Next.js BFF │ ────▶  │ FastAPI │
│         │  HTTP  │  API Routes  │  JWT   │ Backend │
│         │ Cookie │              │        │         │
└─────────┘        └──────────────┘        └─────────┘
```

1. Browser sends Better Auth session cookie
2. BFF validates session & generates JWT
3. BFF forwards request to FastAPI with JWT
4. FastAPI verifies JWT & processes request
5. BFF returns response (JWT never exposed to browser)

**Benefits:**
- ✅ No JWT exposure in browser
- ✅ Server-side session validation
- ✅ Simplified frontend code
- ✅ Stateless backend
- ✅ Enhanced security

See `BFF_IMPLEMENTATION.md` for detailed architecture.

## Deployment

See `DEPLOYMENT.md` for complete deployment guide covering:
- GitHub setup
- Vercel deployment (frontend)
- Railway/Render deployment (backend)
- Environment configuration
- Custom domains
- Monitoring & troubleshooting

**Quick Deploy:**

1. Push to GitHub
2. Connect Vercel to repository (frontend folder)
3. Connect Railway to repository (backend folder)
4. Configure environment variables
5. Deploy!

## Security

- ✅ JWT tokens signed with HS256
- ✅ httpOnly session cookies
- ✅ CORS restricted to frontend domain
- ✅ SQL injection protected (SQLModel)
- ✅ XSS protected (Next.js auto-escaping)
- ✅ User data isolation enforced
- ✅ Environment secrets not committed

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## Troubleshooting

### "Invalid or expired token" (401)

- Ensure `BETTER_AUTH_SECRET` matches in frontend and backend
- Check JWT expiration (24 hours default)
- Verify session cookie exists in browser

### CORS errors

- Update `FRONTEND_URL` in backend `.env`
- Ensure CORS middleware is configured in `backend/app/main.py`

### Database connection failed

- Verify `DATABASE_URL` format includes `?sslmode=require`
- Test connection with psql or database client
- Check firewall/network settings

### Build errors

**Frontend:**
```bash
rm -rf .next node_modules
npm install
npm run build
```

**Backend:**
```bash
rm -rf venv
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## License

MIT License - see LICENSE file for details

## Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- Frontend powered by [Next.js](https://nextjs.org/)
- Authentication via [Better Auth](https://www.better-auth.com/)
- Database hosted on [Neon](https://neon.tech/)

## Support

- Issues: https://github.com/YOUR_USERNAME/todo-evolution-phase3/issues
- Documentation: See `/specs` directory for detailed specifications

---

**Version:** Phase III - BFF Implementation
**Status:** Production Ready
**Last Updated:** 2026-02-08
#   T o d o A p p - p h a s e 2  
 #   T o d o A p p - p h a s e 2  
 