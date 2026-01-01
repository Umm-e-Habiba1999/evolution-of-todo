# Deployment Guide - Phase II REST API

This guide will help you deploy the Phase II FastAPI REST API to Vercel.

## Prerequisites

- Vercel account (free tier works)
- Git repository (GitHub, GitLab, or Bitbucket)
- Node.js installed (for Vercel CLI)

## Quick Deployment (Vercel CLI)

### Step 1: Install Vercel CLI

```bash
npm install -g vercel
```

### Step 2: Login to Vercel

```bash
vercel login
```

### Step 3: Deploy

From the project root:

```bash
vercel
```

Follow the prompts:
- **Set up and deploy?** → `Y`
- **Which scope?** → Select your account
- **Link to existing project?** → `N` (or `Y` if you have one)
- **Project name?** → `evolution-of-todo-api` (or your choice)
- **In which directory is your code located?** → `./` (default)
- **Want to override settings?** → `N` (we have vercel.json configured)

### Step 4: Production Deploy

```bash
vercel --prod
```

## Deployment Files

Your project includes all necessary deployment files:

### 1. `requirements.txt`
Python dependencies for FastAPI:
```
fastapi>=0.109.0
uvicorn[standard]>=0.24.0
pydantic>=2.5.0
```

### 2. `vercel.json`
Vercel configuration:
```json
{
  "version": 2,
  "builds": [
    {
      "src": "api/index.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/api/index.py"
    }
  ]
}
```

### 3. `api/index.py`
Serverless function entry point that imports and exposes the FastAPI app.

## Alternative: GitHub Integration

### Step 1: Push to GitHub

```bash
git add .
git commit -m "Phase II: FastAPI REST API ready for deployment"
git push origin 001-fastapi-rest-api
```

### Step 2: Import to Vercel

1. Go to [vercel.com/new](https://vercel.com/new)
2. Import your GitHub repository
3. Select the `001-fastapi-rest-api` branch
4. Click **Deploy**

### Step 3: Configure Environment (if needed)

No environment variables required for Phase II.

## Post-Deployment Verification

### 1. Test Your Deployed API

Replace `your-app.vercel.app` with your actual domain:

```bash
# Create a todo
curl -X POST https://your-app.vercel.app/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Deployment","description":"Verify Vercel deployment"}'

# List todos
curl https://your-app.vercel.app/api/todos

# Get single todo
curl https://your-app.vercel.app/api/todos/1

# Update status
curl -X PATCH https://your-app.vercel.app/api/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"status":"complete"}'

# Delete todo
curl -X DELETE https://your-app.vercel.app/api/todos/1
```

### 2. Access Interactive Docs

- **Swagger UI**: `https://your-app.vercel.app/docs`
- **ReDoc**: `https://your-app.vercel.app/redoc`
- **OpenAPI JSON**: `https://your-app.vercel.app/openapi.json`

### 3. Check Deployment Logs

```bash
vercel logs
```

## Troubleshooting

### Issue: "Module not found: phase2"

**Solution**: Ensure `api/index.py` has the correct path setup:
```python
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
```

### Issue: Server doesn't start

**Solution**: Check Vercel logs:
```bash
vercel logs --follow
```

### Issue: CORS errors

**Solution**: CORS is configured in `src/phase2/main.py` with permissive settings. If you need to restrict origins:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Issue: Deployment fails

**Solution**: Check `requirements.txt` has correct versions:
```bash
pip freeze > requirements.txt
```

### Issue: Timeout on large requests

**Solution**: Add timeout configuration to `vercel.json`:
```json
{
  "version": 2,
  "functions": {
    "api/index.py": {
      "maxDuration": 30
    }
  }
}
```

## Custom Domain (Optional)

### Set Custom Domain

```bash
vercel domains add todo-api.yourdomain.com
```

Or via Vercel dashboard:
1. Go to project settings
2. Domains → Add Domain
3. Follow DNS instructions

## Monitoring

### View Deployment Metrics

- Go to [vercel.com/dashboard](https://vercel.com/dashboard)
- Select your project
- View Analytics, Logs, and Deployments

### Set Up Alerts

In Vercel dashboard:
- Settings → Notifications
- Configure email/slack alerts for:
  - Failed deployments
  - Error rate increases
  - Performance issues

## Environment Variables (Future)

When you need environment variables (Phase III+):

### Via Vercel CLI

```bash
vercel env add DATABASE_URL production
# Paste your value when prompted
vercel env add API_KEY production
```

### Via Dashboard

1. Go to project settings
2. Environment Variables
3. Add key-value pairs
4. Redeploy to apply

## Rollback

### To Previous Deployment

```bash
vercel rollback
```

### To Specific Deployment

```bash
vercel rollback --to <deployment-url>
```

## Scaling

Vercel automatically scales your API. No manual configuration needed for:

- Horizontal scaling (multiple instances)
- Auto-scaling based on traffic
- Edge caching (automatic)

## Pricing

- **Free Tier**: 100GB bandwidth/month, unlimited deployments
- **Pro**: $20/month (advanced features, more bandwidth)
- **Enterprise**: Custom pricing

Phase II should work fine on free tier.

## Checklist

Before deployment, ensure:

- [ ] `requirements.txt` exists with correct dependencies
- [ ] `vercel.json` is properly configured
- [ ] `api/index.py` imports FastAPI app correctly
- [ ] All endpoints work locally (`uvicorn phase2.main:app`)
- [ ] Git repository is up to date
- [ ] README.md and API.md are complete
- [ ] No hardcoded secrets in code

## Support

- **Vercel Docs**: https://vercel.com/docs
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Issue Tracker**: Your repository issues

## Next Steps

After successful deployment:

1. Share your deployed URL
2. Test all endpoints with the deployed API
3. Share interactive docs URL with others
4. Monitor logs for any issues

---

**Happy Deploying! 🚀**
