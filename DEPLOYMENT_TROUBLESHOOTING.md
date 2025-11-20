# 🔧 Deployment Troubleshooting Guide

Quick fixes for common deployment issues.

## 🚫 Common Issues & Solutions

### 1. "Backend is not responding" / Timeout errors

**Symptoms:**
- Frontend loads but searches fail
- Network error in browser console
- Timeout after 30+ seconds

**Solutions:**

✅ **Check API URL in frontend environment variable**
```bash
# In Render/Vercel dashboard, verify:
VITE_API_URL=https://your-actual-backend-url.onrender.com
```

✅ **Wake up sleeping backend (Free tier)**
- First request takes ~30 seconds on Render free tier
- Visit `https://your-backend.onrender.com/` directly
- Wait 30 seconds, then try search again
- Consider upgrading to paid tier ($7/mo) to avoid sleep

✅ **Check backend logs in Render**
1. Go to Render dashboard
2. Click on your backend service
3. View "Logs" tab
4. Look for errors

---

### 2. CORS Errors

**Symptoms:**
```
Access to fetch at 'https://backend.com/search' from origin 'https://frontend.com' 
has been blocked by CORS policy
```

**Solutions:**

✅ **Verify CORS is enabled in backend**
```python
# backend/main.py should have:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

✅ **Wait for backend deployment to complete**
- CORS errors during deployment are normal
- Wait 2-3 minutes after deploy
- Try again

✅ **Check the URL is correct**
- Frontend should call backend with HTTPS (not HTTP)
- No trailing slashes
- Correct domain

---

### 3. "API Keys not working" / "No results found"

**Symptoms:**
- Search completes but returns 0 results
- Backend logs show API errors
- "Invalid API key" messages

**Solutions:**

✅ **Verify API keys in Render dashboard**
1. Go to your backend service
2. Click "Environment" tab
3. Check all three keys are set:
   ```
   PEXELS_API_KEY=your_key
   PIXABAY_API_KEY=your_key
   UNSPLASH_ACCESS_KEY=your_key
   ```

✅ **No quotes around keys**
```
# ✅ Correct
PEXELS_API_KEY=abc123xyz

# ❌ Wrong
PEXELS_API_KEY="abc123xyz"
```

✅ **Restart backend after adding env vars**
- Click "Manual Deploy" → "Deploy latest commit"
- Or push a small change to GitHub

✅ **Test API keys locally first**
```powershell
cd backend
python test_full_search.py
```

---

### 4. Build Failed - Frontend

**Symptoms:**
- Deployment fails during "Build" step
- Error: "npm run build failed"

**Solutions:**

✅ **Check build command**
```bash
# Should be:
npm install && npm run build
```

✅ **Check publish directory**
```bash
# Should be:
dist
```

✅ **Check for package.json errors**
- Make sure `package.json` is valid JSON
- All dependencies listed

✅ **View build logs**
- Look for specific error messages
- Missing dependencies?
- Syntax errors in code?

---

### 5. Build Failed - Backend

**Symptoms:**
- Backend deployment fails
- "pip install failed" error

**Solutions:**

✅ **Check Python version**
```bash
# runtime.txt should contain:
python-3.11.0
```

✅ **Check requirements.txt**
```bash
# Should contain:
fastapi
uvicorn
pydantic
python-dotenv
httpx
```

✅ **Check start command**
```bash
# Should be:
uvicorn main:app --host 0.0.0.0 --port $PORT
```

✅ **Check root directory**
```bash
# Should be set to:
backend
```

---

### 6. "Module not found" errors

**Symptoms:**
- Backend starts but crashes
- Import errors in logs

**Solutions:**

✅ **Check directory structure**
```
backend/
  ├── main.py
  ├── requirements.txt
  ├── models/
  │   └── media.py
  └── services/
      ├── ai_service.py
      ├── crawler_service_fast.py
      └── dedup_service.py
```

✅ **Ensure all files are committed**
```powershell
git status
git add .
git commit -m "Add missing files"
git push
```

---

### 7. Environment Variables Not Loading

**Symptoms:**
- Backend starts but can't access API keys
- `None` values for environment variables

**Solutions:**

✅ **In Render dashboard**
1. Go to backend service
2. Click "Environment"
3. Add variables one by one
4. Save
5. Redeploy

✅ **Check variable names match**
```python
# In code:
os.getenv("PEXELS_API_KEY")

# In Render:
PEXELS_API_KEY=your_key  # ✅ Names must match exactly
```

---

### 8. Slow Performance

**Symptoms:**
- Every first search is very slow (30+ seconds)
- Subsequent searches are faster

**Explanation:**
- This is **normal** on Render free tier
- Backend sleeps after 15 minutes of inactivity
- First request "wakes it up" (~30 seconds)

**Solutions:**

✅ **Option 1: Accept it** (it's free!)
- Good for portfolios and demos
- Warn users: "First search may take 30 seconds"

✅ **Option 2: Keep it warm** (free workaround)
- Use a service like [UptimeRobot](https://uptimerobot.com/) (free)
- Ping your backend every 10 minutes
- Prevents sleep
- ⚠️ Will use more of your 750 monthly hours

✅ **Option 3: Upgrade** ($7/month)
- Render Starter plan
- No sleep
- Instant response
- Worth it for production use

---

### 9. "Payment method required" on Render

**Symptoms:**
- Render asks for credit card
- Can't deploy on free tier

**Solutions:**

✅ **Render changed free tier (2024)**
- Free tier still exists
- May require credit card on file
- Won't be charged if you stay in free limits
- Alternative: Use Railway or Fly.io

✅ **Try Railway instead**
1. Go to https://railway.app/
2. Sign up with GitHub
3. Get $5 monthly credit (free)
4. Deploy same way as Render

---

### 10. Custom Domain Not Working

**Symptoms:**
- Custom domain shows error
- HTTPS not working

**Solutions:**

✅ **Wait for DNS propagation**
- Can take up to 48 hours
- Usually works in 1-2 hours

✅ **Check DNS settings**
```
# For Render:
CNAME record: yourapp.onrender.com

# For Vercel:
CNAME record: cname.vercel-dns.com
```

✅ **Enable SSL/HTTPS**
- Render: Automatic after DNS propagates
- Vercel: Automatic

---

## 📊 Debugging Checklist

Use this checklist when something goes wrong:

### Backend Issues:
- [ ] Backend URL is correct in frontend env var
- [ ] All 3 API keys are set in Render
- [ ] Backend service is running (check Render dashboard)
- [ ] Backend logs show no errors
- [ ] Can access `https://your-backend.onrender.com/` directly
- [ ] Can access `https://your-backend.onrender.com/docs` (API docs)

### Frontend Issues:
- [ ] Frontend build succeeded
- [ ] `dist` folder is being deployed
- [ ] `VITE_API_URL` environment variable is set
- [ ] No console errors in browser
- [ ] Frontend can reach backend (check Network tab)

### API Issues:
- [ ] API keys are valid (test locally first)
- [ ] Not hitting rate limits
- [ ] Internet connection working
- [ ] APIs are not down (check status pages)

---

## 🆘 Still Having Issues?

### Check Service Status:
- [Render Status](https://status.render.com/)
- [Vercel Status](https://www.vercel-status.com/)
- [Pexels Status](https://status.pexels.com/)
- [Pixabay Status](https://pixabay.com/)
- [Unsplash Status](https://status.unsplash.com/)

### Get Help:
1. **Check logs** in your hosting dashboard
2. **Search GitHub Issues** for similar problems
3. **Read platform docs**:
   - [Render Docs](https://render.com/docs)
   - [Vercel Docs](https://vercel.com/docs)
4. **Ask in communities**:
   - Render Community Forum
   - Vercel Discord
   - Stack Overflow

### Include in your help request:
- Exact error message
- Platform you're using (Render/Vercel)
- Link to deployment logs
- What you've already tried

---

## ✅ Prevention Tips

**Before deploying:**
- [ ] Test everything locally first
- [ ] Ensure all files are committed to Git
- [ ] Double-check API keys work
- [ ] Review `.gitignore` (don't commit `.env`)
- [ ] Test build locally: `npm run build`

**After deploying:**
- [ ] Test immediately after deployment
- [ ] Check all environment variables
- [ ] Monitor logs for first few searches
- [ ] Keep deployment URLs handy

**Ongoing:**
- [ ] Monitor API usage (free tier limits)
- [ ] Check logs periodically
- [ ] Update dependencies when needed
- [ ] Redeploy after any code changes

---

## 🎉 Success Indicators

Your deployment is successful when:
✅ Frontend loads without errors
✅ Search returns results
✅ Results show from all 3 sources (Pexels, Pixabay, Unsplash)
✅ Images/videos display correctly
✅ Downloads work
✅ No console errors
✅ Works on mobile and desktop

---

**Happy deploying!** 🚀

If you fixed an issue not listed here, consider contributing to this guide!
