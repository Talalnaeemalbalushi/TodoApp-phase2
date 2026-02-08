# Deployment Guide - Todo Application Phase III

This guide covers deploying the Todo application to production using Vercel (frontend) and any Python hosting service (backend).

## Architecture Overview

```
Frontend (Vercel)     Backend (Railway/Render)     Database (Neon)
  Next.js    ─────▶    FastAPI          ─────▶   PostgreSQL
  (Port 443)          (Port 8000)               (Serverless)
```

## Prerequisites

- GitHub account
- Vercel account (free tier works)
- Neon PostgreSQL database (already configured)
- Railway/Render/Fly.io account (for backend)

## Part 1: Prepare Repository

### 1.1 Create .gitignore (if not exists)

Ensure these are in your root `.gitignore`:

```gitignore
# Environment files
.env
.env.local
*.env

# Dependencies
node_modules/
__pycache__/
*.pyc
venv/
.Python

# Next.js
.next/
out/
build/
dist/

# Database
*.db
*.sqlite

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Logs
*.log
npm-debug.log*
```

### 1.2 Add Production Environment Examples

**Create `frontend/.env.production.example`:**
```bash
# Backend API URL (your deployed FastAPI URL)
NEXT_PUBLIC_API_URL=https://your-backend.railway.app

# Better Auth Configuration
BETTER_AUTH_SECRET=your-production-secret-here
BETTER_AUTH_URL=https://your-app.vercel.app
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require

# Node Environment
NODE_ENV=production
```

**Create `backend/.env.production.example`:**
```bash
# Database
DATABASE_URL=postgresql://user:pass@host/db?sslmode=require

# Authentication
BETTER_AUTH_SECRET=your-production-secret-here

# Frontend URL (for CORS)
FRONTEND_URL=https://your-app.vercel.app

# Python Environment
PYTHONUNBUFFERED=1
```

### 1.3 Update Backend for Production

**Create `backend/Procfile` (for Railway/Render):**
```
web: uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

**Update `backend/app/main.py` for CORS:**

Add after imports:
```python
from fastapi.middleware.cors import CORSMiddleware

# Add after app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 1.4 Update Frontend Build Configuration

**Ensure `frontend/package.json` has:**
```json
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "eslint"
  }
}
```

## Part 2: Deploy to GitHub

### 2.1 Commit All Changes

```bash
cd /mnt/e/Todo-Evolution/Phase-03

# Stage all changes
git add .

# Create commit
git commit -m "feat(bff): implement backend-for-frontend architecture

- Add BFF layer with Next.js API routes
- Generate JWTs server-side for FastAPI
- Remove direct FastAPI calls from browser
- Fix 401 authentication errors
- Add comprehensive deployment guide

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>"

# Check status
git status
```

### 2.2 Create GitHub Repository

**Option A: Using GitHub CLI**
```bash
gh repo create todo-evolution-phase3 --public --source=. --remote=origin --push
```

**Option B: Manual Steps**
1. Go to https://github.com/new
2. Repository name: `todo-evolution-phase3`
3. Description: "Multi-user Todo app with JWT auth, FastAPI backend, Next.js frontend"
4. Public or Private (your choice)
5. Don't initialize with README (we have one)
6. Click "Create repository"

Then push:
```bash
git remote add origin https://github.com/YOUR_USERNAME/todo-evolution-phase3.git
git branch -M main
git push -u origin main
```

### 2.3 Verify Push

```bash
git log --oneline -3
git remote -v
```

## Part 3: Deploy Backend (Railway)

### 3.1 Sign Up for Railway

1. Go to https://railway.app
2. Sign up with GitHub
3. Authorize Railway

### 3.2 Deploy Backend

1. Click **"New Project"**
2. Select **"Deploy from GitHub repo"**
3. Choose `todo-evolution-phase3`
4. Railway will detect Python project
5. Set **Root Directory**: `backend`

### 3.3 Configure Environment Variables

In Railway project settings → Variables:

```
DATABASE_URL=your-neon-postgresql-url
BETTER_AUTH_SECRET=generate-a-secure-secret-here
FRONTEND_URL=https://your-app.vercel.app
PORT=8000
```

**Generate secret:**
```bash
openssl rand -hex 32
```

### 3.4 Get Backend URL

After deployment completes:
- Railway will provide a URL like: `https://your-backend.up.railway.app`
- Save this for frontend configuration

## Part 4: Deploy Frontend (Vercel)

### 4.1 Sign Up for Vercel

1. Go to https://vercel.com
2. Sign up with GitHub
3. Authorize Vercel

### 4.2 Import Project

1. Click **"Add New Project"**
2. Select `todo-evolution-phase3`
3. **Framework Preset**: Next.js (auto-detected)
4. **Root Directory**: `frontend`
5. Click **"Deploy"**

### 4.3 Configure Environment Variables

In Vercel Project Settings → Environment Variables:

```
NEXT_PUBLIC_API_URL=https://your-backend.up.railway.app
BETTER_AUTH_SECRET=same-secret-as-backend
BETTER_AUTH_URL=https://your-app.vercel.app
DATABASE_URL=your-neon-postgresql-url
NODE_ENV=production
```

**Important:** Use the SAME `BETTER_AUTH_SECRET` as backend!

### 4.4 Redeploy

After adding environment variables:
1. Go to Deployments tab
2. Click "Redeploy" on latest deployment
3. Check "Use existing Build Cache" → Uncheck
4. Click "Redeploy"

## Part 5: Database Setup

### 5.1 Run Migrations

Better Auth tables should already exist (you ran migration earlier).

If starting fresh:
```bash
# From local machine with DATABASE_URL set
cd frontend
DATABASE_URL="your-production-db-url" node scripts/migrate.js
```

### 5.2 Verify Database

```sql
-- Connect to Neon console and verify tables exist:
SELECT table_name FROM information_schema.tables
WHERE table_schema = 'public';

-- Should see: user, session, account, verification, task
```

## Part 6: Final Configuration

### 6.1 Update CORS in Backend

Ensure `backend/app/main.py` has your production frontend URL:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-app.vercel.app",
        "http://localhost:3000"  # Keep for local dev
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Commit and push:
```bash
git add backend/app/main.py
git commit -m "chore: add production CORS configuration"
git push origin main
```

Railway will auto-redeploy.

### 6.2 Update Frontend URLs

If your Vercel deployment has a custom domain:

1. Update `BETTER_AUTH_URL` in Vercel env vars
2. Update `FRONTEND_URL` in Railway env vars
3. Redeploy both services

## Part 7: Testing Production

### 7.1 Test Frontend

1. Visit `https://your-app.vercel.app`
2. Click "Sign up"
3. Create test account: `test@production.com` / `password123`
4. Verify redirect to dashboard
5. Create a task
6. Toggle completion
7. Sign out and sign back in

### 7.2 Test API Directly

```bash
# Get backend health (if you add a health endpoint)
curl https://your-backend.up.railway.app/health

# Test with Swagger docs
open https://your-backend.up.railway.app/docs
```

### 7.3 Check Logs

**Vercel:**
- Go to your project → Deployments → Click latest → View Function Logs

**Railway:**
- Go to your project → Deployments → View Logs

## Part 8: Custom Domain (Optional)

### 8.1 Frontend Custom Domain

In Vercel:
1. Go to Project Settings → Domains
2. Add your domain: `todo.yourdomain.com`
3. Follow DNS configuration instructions
4. Update `BETTER_AUTH_URL` after domain is active

### 8.2 Backend Custom Domain

In Railway:
1. Go to Project Settings → Domains
2. Add custom domain or use Railway's provided domain
3. Update `NEXT_PUBLIC_API_URL` in Vercel

## Troubleshooting

### Issue: 401 Unauthorized

**Cause:** JWT secret mismatch
**Fix:** Ensure `BETTER_AUTH_SECRET` is IDENTICAL in both frontend and backend

### Issue: CORS Error

**Cause:** Frontend URL not in backend CORS whitelist
**Fix:** Update `FRONTEND_URL` in Railway and redeploy

### Issue: Database Connection Failed

**Cause:** Wrong DATABASE_URL or SSL mode
**Fix:** Ensure `?sslmode=require` is in connection string

### Issue: Environment Variables Not Applied

**Cause:** Vercel/Railway needs redeploy after env var changes
**Fix:** Trigger redeploy after updating env vars

### Issue: Build Failed

**Frontend:**
- Check build logs in Vercel
- Ensure all dependencies in `package.json`
- Try `npm run build` locally first

**Backend:**
- Check Railway logs
- Ensure `requirements.txt` is complete
- Try `uvicorn app.main:app` locally first

## Monitoring

### Set Up Alerts

**Vercel:**
- Enable email notifications for failed deployments
- Monitor analytics for errors

**Railway:**
- Set up Sentry or similar error tracking
- Monitor resource usage

### Health Checks

Add a health endpoint to backend:

```python
@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}
```

## Security Checklist

- [ ] Different `BETTER_AUTH_SECRET` for production vs development
- [ ] HTTPS enforced (automatic on Vercel/Railway)
- [ ] Database uses SSL connections
- [ ] Environment variables never committed to git
- [ ] CORS restricted to production frontend domain
- [ ] Rate limiting configured (consider adding)
- [ ] SQL injection protected (SQLModel handles this)
- [ ] XSS protected (Next.js handles this)

## Rollback Plan

If deployment fails:

1. **Revert GitHub commit:**
   ```bash
   git revert HEAD
   git push origin main
   ```

2. **Vercel:** Will auto-deploy previous commit

3. **Railway:** Click "Rollback" in deployments tab

## Cost Estimates (Free Tiers)

- **Vercel**: Free (100GB bandwidth/month)
- **Railway**: $5/month credit (enough for small apps)
- **Neon**: Free tier (0.5GB storage, 1 database)

**Total: ~$0-5/month for personal projects**

## Next Steps After Deployment

1. Set up custom domain
2. Add analytics (Vercel Analytics)
3. Set up error monitoring (Sentry)
4. Add CI/CD tests
5. Configure staging environment
6. Add automated backups for database

---

**Deployment Date:** 2026-02-08
**Version:** Phase III - BFF Implementation
**Status:** Production Ready
