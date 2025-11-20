# 🚀 Deployment Guide - Stock Media Crawler

Deploy your Stock Media Crawler for FREE and share it with your audience!

## 📋 Table of Contents
1. [Quick Recommendation](#-quick-recommendation)
2. [Option 1: Render (Recommended - All-in-One)](#option-1-render-recommended)
3. [Option 2: Vercel + Render (Best Performance)](#option-2-vercel--render)
4. [Option 3: Railway (Simple Deploy)](#option-3-railway)
5. [Preparation Steps](#-preparation-steps)

---

## 🌟 Quick Recommendation

**Best Free Option**: **Render** (hosts both frontend + backend)
- ✅ Completely free
- ✅ Easy setup
- ✅ Auto-deploys from GitHub
- ✅ Custom domains supported
- ⚠️ Backend sleeps after 15 min inactivity (free tier)

**Best Performance**: **Vercel (frontend) + Render (backend)**
- ✅ Blazing fast frontend on Vercel CDN
- ✅ Separate services = better scaling
- ✅ Both free tiers

---

## 🛠️ Preparation Steps

### 1. Create a GitHub Repository

First, let's prepare your code for deployment:

```powershell
# Initialize git (if not already done)
cd "c:\Users\tower\Desktop\New folder (3)"
git init

# Create a .gitignore if you don't have one
# (Already exists in your project)

# Add all files
git add .

# Commit
git commit -m "Initial commit - Stock Media Crawler"

# Create a new GitHub repository at https://github.com/new
# Then link it:
git remote add origin https://github.com/YOUR_USERNAME/stock-media-crawler.git
git branch -M main
git push -u origin main
```

### 2. Prepare Environment Variables

You'll need these API keys ready:
- `PEXELS_API_KEY` - [Get it here](https://www.pexels.com/api/)
- `PIXABAY_API_KEY` - [Get it here](https://pixabay.com/api/docs/)
- `UNSPLASH_ACCESS_KEY` - [Get it here](https://unsplash.com/developers)

---

## Option 1: Render (Recommended)

**Total Time**: ~15 minutes | **Cost**: FREE Forever

### Step 1: Create Backend Service

1. Go to [Render.com](https://render.com/) and sign up
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub repository
4. Configure:
   - **Name**: `stock-media-crawler-backend`
   - **Region**: Choose closest to your audience
   - **Root Directory**: `backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

5. **Environment Variables** (click "Advanced"):
   ```
   PEXELS_API_KEY=your_pexels_key_here
   PIXABAY_API_KEY=your_pixabay_key_here
   UNSPLASH_ACCESS_KEY=your_unsplash_key_here
   ```

6. **Instance Type**: Free
7. Click **"Create Web Service"**

### Step 2: Create Frontend Service

1. Click **"New +"** → **"Static Site"**
2. Select your GitHub repository
3. Configure:
   - **Name**: `stock-media-crawler-frontend`
   - **Root Directory**: `frontend`
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `dist`

4. **Environment Variables**:
   ```
   VITE_API_URL=https://stock-media-crawler-backend.onrender.com
   ```
   (Replace with your actual backend URL from Step 1)

5. Click **"Create Static Site"**

### Step 3: Update Frontend Configuration

Update your frontend to use the environment variable:

```javascript
// frontend/src/App.jsx or wherever you make API calls
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
```

### Step 4: Done! 🎉

Your app will be live at:
- Frontend: `https://stock-media-crawler-frontend.onrender.com`
- Backend: `https://stock-media-crawler-backend.onrender.com`

**Note**: Free tier backend sleeps after 15 min inactivity. First request after sleep takes ~30 seconds to wake up.

---

## Option 2: Vercel + Render

**Frontend**: Vercel (Best Performance) | **Backend**: Render

### Step 1: Deploy Backend to Render

Follow **Option 1, Step 1** above to deploy backend to Render.

### Step 2: Deploy Frontend to Vercel

1. Go to [Vercel.com](https://vercel.com/) and sign up
2. Click **"Add New Project"**
3. Import your GitHub repository
4. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`

5. **Environment Variables**:
   ```
   VITE_API_URL=https://your-backend-url.onrender.com
   ```

6. Click **"Deploy"**

### Step 3: Done! 🎉

Your app will be live at:
- Frontend: `https://your-project.vercel.app`
- Backend: `https://your-backend.onrender.com`

---

## Option 3: Railway

**Total Time**: ~10 minutes | **Cost**: FREE ($5 credit/month)

### Step 1: Deploy to Railway

1. Go to [Railway.app](https://railway.app/) and sign up
2. Click **"New Project"** → **"Deploy from GitHub repo"**
3. Select your repository

### Step 2: Deploy Backend

1. Railway will detect your backend
2. Click on the backend service
3. **Settings**:
   - **Root Directory**: `backend`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

4. **Variables** tab - Add:
   ```
   PEXELS_API_KEY=your_key
   PIXABAY_API_KEY=your_key
   UNSPLASH_ACCESS_KEY=your_key
   ```

5. Generate a domain under **Settings** → **Public Networking**

### Step 3: Deploy Frontend

1. Click **"New"** in your project → **"GitHub Repo"** (same repo)
2. Configure:
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Start Command**: `npm run preview`

3. **Variables**:
   ```
   VITE_API_URL=https://your-backend.railway.app
   ```

4. Generate a public domain

### Step 4: Done! 🎉

Both services will be live on Railway domains!

---

## 📊 Comparison Table

| Feature | Render | Vercel + Render | Railway |
|---------|--------|----------------|----------|
| **Setup Time** | ⭐⭐⭐ Medium | ⭐⭐ Medium | ⭐⭐⭐⭐ Easy |
| **Free Tier** | Forever | Forever | $5/month credit |
| **Performance** | ⭐⭐⭐ Good | ⭐⭐⭐⭐⭐ Excellent | ⭐⭐⭐⭐ Great |
| **Cold Starts** | ~30s | Frontend: None<br>Backend: ~30s | ~10s |
| **Custom Domain** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Auto Deploy** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Best For** | All-in-one simplicity | Maximum performance | Quick prototypes |

---

## 🔧 Post-Deployment Configuration

### Update CORS Settings

Make sure your backend allows the frontend domain:

```python
# backend/main.py
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:5173",
    "https://your-frontend-domain.vercel.app",  # Add your frontend URL
    "https://your-frontend-domain.onrender.com",
    # Add any other domains
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Or for development, allow all origins (not recommended for production):
```python
allow_origins=["*"]
```

### Monitor Your App

- **Render**: Dashboard shows logs and metrics
- **Vercel**: Analytics available in dashboard
- **Railway**: Real-time logs and metrics

---

## 🎯 Share Your App

Once deployed, share these links:

1. **Your live app URL** (frontend)
2. **API documentation**: `your-backend-url.com/docs` (FastAPI auto-generates this!)

### Example Share Message:

> 🎬 Check out my Stock Media Crawler!  
> Search millions of free stock images & videos from Pexels, Pixabay & Unsplash  
> 🔗 https://your-app.vercel.app  
> 
> Built with React + FastAPI + AI-powered search 🚀

---

## ⚠️ Important Notes

### Free Tier Limitations

1. **Render Free Tier**:
   - Backend sleeps after 15 min inactivity
   - First request after sleep: ~30 seconds
   - 750 hours/month (enough for 24/7 for 1 service)

2. **Vercel Free Tier**:
   - 100GB bandwidth/month
   - Excellent for static sites (no cold starts)

3. **Railway Free Tier**:
   - $5 credit/month
   - Good for ~500 hours uptime
   - Faster wake-up than Render

### API Rate Limits

Remember your API keys have rate limits:
- **Pexels**: 200 requests/hour
- **Pixabay**: 100 requests/minute  
- **Unsplash**: 50 requests/hour

For production with more users, consider:
- Implementing caching
- Upgrading to paid API tiers
- Adding request queuing

---

## 🐛 Troubleshooting

### "CORS Error"
- Check your backend CORS settings
- Make sure frontend URL is in `origins` list
- Verify API_URL environment variable is correct

### "Backend not responding"
- Free tier backend might be sleeping
- Wait 30 seconds for wake-up
- Check Render/Railway logs

### "Build Failed"
- Check build logs in dashboard
- Verify `requirements.txt` and `package.json` are correct
- Make sure you set the correct root directory

### "API Keys not working"
- Double-check environment variables
- No quotes around values in Render/Railway
- Restart the service after adding env vars

---

## 🎉 You're Done!

Your Stock Media Crawler is now live and ready to share with the world! 

**Need help?** Check your hosting platform's documentation:
- [Render Docs](https://render.com/docs)
- [Vercel Docs](https://vercel.com/docs)
- [Railway Docs](https://docs.railway.app/)
