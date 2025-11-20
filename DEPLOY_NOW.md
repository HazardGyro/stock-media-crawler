# 🚀 Quick Deployment Steps

Follow these steps to deploy your Stock Media Crawler to the web for FREE!

## Step 1: Push to GitHub

```powershell
# Navigate to your project directory
cd "c:\Users\tower\Desktop\New folder (3)"

# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit your changes
git commit -m "Initial commit - Ready for deployment"
```

Now create a GitHub repository:
1. Go to https://github.com/new
2. Name it: `stock-media-crawler` (or any name you like)
3. Make it **Public** (required for free hosting)
4. Don't initialize with README (you already have one)
5. Click "Create repository"

Then push your code:
```powershell
# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR_USERNAME/stock-media-crawler.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 2: Deploy Backend to Render

1. Go to https://render.com/ and sign up (free)
2. Click **"New +"** → **"Web Service"**
3. Click **"Connect GitHub"** and authorize Render
4. Select your `stock-media-crawler` repository
5. Configure:
   - **Name**: `stock-media-crawler-api`
   - **Region**: Choose closest to your target audience
   - **Root Directory**: `backend`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Instance Type**: `Free`

6. Click **"Advanced"** and add these **Environment Variables**:
   ```
   PEXELS_API_KEY=your_actual_key_here
   PIXABAY_API_KEY=your_actual_key_here
   UNSPLASH_ACCESS_KEY=your_actual_key_here
   ```

7. Click **"Create Web Service"**
8. Wait 3-5 minutes for deployment
9. Copy your backend URL (e.g., `https://stock-media-crawler-api.onrender.com`)

## Step 3: Deploy Frontend to Render

1. In Render, click **"New +"** → **"Static Site"**
2. Select your `stock-media-crawler` repository
3. Configure:
   - **Name**: `stock-media-crawler`
   - **Root Directory**: `frontend`
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `dist`

4. Add **Environment Variable**:
   ```
   VITE_API_URL=https://stock-media-crawler-api.onrender.com
   ```
   (Use the URL from Step 2!)

5. Click **"Create Static Site"**
6. Wait 2-3 minutes

## Step 4: Test Your Live App! 🎉

1. Click the URL Render gives you (e.g., `https://stock-media-crawler.onrender.com`)
2. Try searching for "nature" or "sunset"
3. If it works - congratulations! 🎊

### Troubleshooting:
- **If frontend shows but search doesn't work**: Check that `VITE_API_URL` is set correctly
- **If you get CORS errors**: Wait a few minutes for backend to fully deploy
- **If backend is slow**: First request after 15 min sleeps on free tier (wait 30 seconds)

## Alternative: Deploy to Vercel (Frontend Only)

For even better frontend performance, deploy frontend to Vercel:

1. Go to https://vercel.com/ and sign up
2. Click **"Add New Project"**
3. Import your GitHub repository
4. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`

5. Add Environment Variable:
   ```
   VITE_API_URL=https://stock-media-crawler-api.onrender.com
   ```

6. Click **"Deploy"**
7. Your app will be live in ~2 minutes at `https://your-app.vercel.app`

## Your App is Live! 🌍

Share it with:
- Friends and family
- Social media
- Your portfolio
- Job applications

### Tips:
- ⭐ **Custom Domain**: Both Render and Vercel support free custom domains
- 📊 **Analytics**: Vercel has built-in analytics
- 🔄 **Auto-Deploy**: Every time you push to GitHub, your app auto-updates!
- 🚀 **Updates**: Just `git push` and your changes go live automatically

## What's Next?

1. **Share your app URL** on social media
2. **Add to your portfolio/resume** - you built and deployed a full-stack app!
3. **Get feedback** from users
4. **Iterate and improve** - new features, better UI, etc.

Enjoy your live app! 🎉
