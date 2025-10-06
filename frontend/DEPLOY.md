# 🚀 Deploying RoadSense to Vercel

This guide will help you deploy your RoadSense frontend to https://roadsense-ai-demo.vercel.app/

## Prerequisites

- GitHub account (to connect with Vercel)
- Vercel account (free tier works great)
- Your backend API deployed and accessible

## Method 1: Deploy via Vercel Dashboard (Recommended)

### Step 1: Push to GitHub

```bash
cd frontend

# Initialize git if not already done
git init
git add .
git commit -m "Initial frontend setup for Vercel deployment"

# Create GitHub repo and push
git remote add origin https://github.com/kbhavake29/RoadSense.git
git push origin main
```

### Step 2: Import to Vercel

1. Go to [vercel.com](https://vercel.com) and sign in
2. Click **"Add New Project"**
3. Import your `RoadSense` repository
4. Configure the project:
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`

### Step 3: Set Environment Variables

In Vercel project settings, add these environment variables:

```
VITE_API_URL=https://your-backend-url.com
VITE_WS_URL=wss://your-backend-url.com
```

### Step 4: Deploy

Click **"Deploy"** and wait for the build to complete!

---

## Method 2: Deploy via Vercel CLI

### Step 1: Install Vercel CLI

```bash
npm i -g vercel
```

### Step 2: Login to Vercel

```bash
vercel login
```

### Step 3: Deploy

```bash
cd frontend

# First deployment (will ask configuration questions)
vercel

# Or deploy to production directly
vercel --prod
```

### Step 4: Set Custom Domain (Optional)

```bash
vercel domains add roadsense-ai-demo.vercel.app
```

---

## Configuration for Production

### 1. Update Environment Variables

Create `.env.production` with your production backend URLs:

```env
VITE_API_URL=https://your-backend-api.com
VITE_WS_URL=wss://your-backend-api.com
```

### 2. Backend CORS Configuration

Make sure your backend allows requests from Vercel:

```python
# In your FastAPI backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://roadsense-ai-demo.vercel.app",
        "http://localhost:5173",  # For local dev
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 3. WebSocket Configuration

If using AWS API Gateway or similar for WebSockets, update the URL:

```env
VITE_WS_URL=wss://your-websocket-endpoint.com
```

---

## Continuous Deployment

Once connected to GitHub, Vercel will automatically:
- ✅ Deploy on every push to `main` branch
- ✅ Create preview deployments for pull requests
- ✅ Run build checks before deploying

---

## Troubleshooting

### Build Fails

```bash
# Check build locally first
npm run build

# If successful, the issue might be with environment variables
```

### API Connection Issues

1. Check browser console for CORS errors
2. Verify backend allows Vercel domain
3. Ensure environment variables are set correctly

### WebSocket Not Connecting

1. Make sure backend supports WebSocket connections
2. Use `wss://` (not `ws://`) for production
3. Check firewall/security group settings

---

## Post-Deployment Checklist

- [ ] Frontend loads at https://roadsense-ai-demo.vercel.app
- [ ] API calls work (check Network tab)
- [ ] WebSocket connects (check Console for errors)
- [ ] All environment variables are set
- [ ] Custom domain configured (if needed)
- [ ] SSL certificate active (automatic with Vercel)

---

## Useful Vercel Commands

```bash
# View deployment logs
vercel logs

# List all deployments
vercel ls

# Remove a deployment
vercel rm [deployment-url]

# View project info
vercel inspect

# Set environment variable
vercel env add VITE_API_URL production
```

---

## Need Help?

- Vercel Docs: https://vercel.com/docs
- Vite Deployment: https://vitejs.dev/guide/static-deploy.html
- RoadSense Issues: https://github.com/kbhavake29/RoadSense/issues