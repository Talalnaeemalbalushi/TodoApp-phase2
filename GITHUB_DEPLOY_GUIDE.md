# Quick GitHub Deployment Guide

Follow these steps to deploy your app to GitHub and production.

## Step 1: Push to GitHub

### Option A: Using GitHub CLI (Recommended)

```bash
# Install GitHub CLI if not installed
# On WSL/Linux: sudo apt install gh
# On Mac: brew install gh

# Login to GitHub
gh auth login

# Create repository and push
gh repo create todo-evolution-phase3 --public --source=. --remote=origin --push
```

### Option B: Manual Method

1. **Create repository on GitHub:**
   - Go to https://github.com/new
   - Repository name: `todo-evolution-phase3`
   - Description: "Multi-user Todo app with JWT auth, FastAPI + Next.js"
   - Choose Public or Private
   - **Don't** initialize with README (you already have one)
   - Click "Create repository"

2. **Push your code:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/todo-evolution-phase3.git
   git branch -M main
   git push -u origin main
   ```

3. **Verify:**
   ```bash
   git log --oneline -3
   ```

## Step 2: Deploy Backend to Railway

1. **Sign up:**
   - Go to https://railway.app
   - Click "Login with GitHub"
   - Authorize Railway

2. **Create new project:**
   - Click "+ New Project"
   - Select "Deploy from GitHub repo"
   - Choose `todo-evolution-phase3`
   - Railway auto-detects Python

3. **Configure root directory:**
   - In project settings → "Service Settings"
   - Set "Root Directory": `backend`
   - Save changes

4. **Add environment variables:**
   - Go to "Variables" tab
   - Click "+ New Variable"
   - Add these one by one:

   ```
   DATABASE_URL=your-neon-postgresql-url-here
   BETTER_AUTH_SECRET=paste-secret-here
   FRONTEND_URL=https://your-app.vercel.app
   ```

   **Generate secret:**
   ```bash
   openssl rand -hex 32
   # Copy output and paste as BETTER_AUTH_SECRET
   ```

5. **Deploy:**
   - Railway will auto-deploy
   - Wait for deployment to complete
   - Copy the generated URL (e.g., `https://your-backend.up.railway.app`)
   - **Save this URL** - you'll need it for frontend!

## Step 3: Deploy Frontend to Vercel

1. **Sign up:**
   - Go to https://vercel.com
   - Click "Sign Up with GitHub"
   - Authorize Vercel

2. **Import project:**
   - Click "+ New Project"
   - Find and select `todo-evolution-phase3`
   - Click "Import"

3. **Configure project:**
   - **Framework Preset:** Next.js (auto-detected)
   - **Root Directory:** `frontend`
   - Click "Continue"

4. **Add environment variables:**
   Before deploying, add these:

   ```
   NEXT_PUBLIC_API_URL=https://your-backend.up.railway.app
   BETTER_AUTH_SECRET=same-secret-as-backend
   BETTER_AUTH_URL=https://your-app.vercel.app
   DATABASE_URL=your-neon-postgresql-url-here
   NODE_ENV=production
   ```

   **Important:**
   - Use the Railway backend URL you saved earlier
   - Use the SAME `BETTER_AUTH_SECRET` as backend!
   - For `BETTER_AUTH_URL`, use `https://your-app.vercel.app` for now

5. **Deploy:**
   - Click "Deploy"
   - Wait for build to complete
   - Vercel will provide a URL like `https://your-app.vercel.app`

6. **Update BETTER_AUTH_URL:**
   - Copy your Vercel app URL
   - Go to Project Settings → Environment Variables
   - Update `BETTER_AUTH_URL` with your actual URL
   - Go to Deployments tab → Click "..." on latest → Redeploy

## Step 4: Update Backend CORS

1. **Update Railway environment:**
   - Go to Railway project → Variables
   - Update `FRONTEND_URL` to your Vercel URL
   - Railway will auto-redeploy

## Step 5: Test Your Deployment

1. **Visit your app:**
   ```
   https://your-app.vercel.app
   ```

2. **Test the flow:**
   - ✅ Click "Sign up"
   - ✅ Create account: `test@prod.com` / `password123`
   - ✅ Should redirect to dashboard
   - ✅ Create a task
   - ✅ Toggle completion
   - ✅ Edit and delete
   - ✅ Sign out and sign back in

3. **Check for errors:**
   - Open browser DevTools → Console
   - Should see NO "401 Unauthorized" errors
   - Should see NO CORS errors

## Step 6: Verify Logs

**Vercel:**
- Go to your project
- Click "Deployments"
- Click latest deployment
- Check "Function Logs"

**Railway:**
- Go to your project
- Click "Deployments"
- Check logs for any errors

## Troubleshooting

### 401 Unauthorized Errors

**Fix:**
1. Verify `BETTER_AUTH_SECRET` is IDENTICAL in Vercel and Railway
2. In Vercel: Settings → Environment Variables → Check the value
3. In Railway: Variables → Check the value
4. If different, update and redeploy both

### CORS Errors

**Fix:**
1. Verify Railway `FRONTEND_URL` matches your Vercel URL exactly
2. Check backend logs for CORS messages
3. Redeploy Railway after updating

### Database Connection Failed

**Fix:**
1. Verify `DATABASE_URL` includes `?sslmode=require`
2. Test connection string in Neon console
3. Ensure Neon database is not paused (free tier)

### Build Failed

**Frontend (Vercel):**
1. Check build logs in deployment details
2. Verify all environment variables are set
3. Try deploying from a different branch

**Backend (Railway):**
1. Check Railway logs
2. Verify `requirements.txt` is complete
3. Ensure `Procfile` exists in backend folder

## Quick Reference

### Your URLs (fill in after deployment):

```
Frontend (Vercel):  https://_____________________.vercel.app
Backend (Railway):  https://_____________________.up.railway.app
Database (Neon):    See your Neon dashboard
GitHub Repo:        https://github.com/YOUR_USERNAME/todo-evolution-phase3
```

### Environment Variables Checklist:

**Vercel (Frontend):**
- [ ] NEXT_PUBLIC_API_URL
- [ ] BETTER_AUTH_SECRET
- [ ] BETTER_AUTH_URL
- [ ] DATABASE_URL
- [ ] NODE_ENV

**Railway (Backend):**
- [ ] DATABASE_URL
- [ ] BETTER_AUTH_SECRET
- [ ] FRONTEND_URL

## Next Steps

After successful deployment:

1. **Custom domain** (optional):
   - Vercel: Settings → Domains
   - Railway: Settings → Domains

2. **Monitoring:**
   - Set up Vercel Analytics
   - Add error tracking (Sentry)

3. **Security:**
   - Rotate `BETTER_AUTH_SECRET` periodically
   - Set up HTTPS redirects (automatic on Vercel/Railway)

4. **Backup:**
   - Set up Neon automatic backups
   - Export data regularly

## Support

- **Vercel Docs:** https://vercel.com/docs
- **Railway Docs:** https://docs.railway.app
- **Issues:** https://github.com/YOUR_USERNAME/todo-evolution-phase3/issues

---

**Estimated Time:** 15-20 minutes
**Cost:** Free tier on all platforms
**Difficulty:** Beginner-friendly

Good luck with your deployment! 🚀
