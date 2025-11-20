# ✅ Deployment Checklist

Use this checklist to track your deployment progress!

---

## 🎯 Phase 1: Preparation (5 minutes)

- [ ] I have a GitHub account
- [ ] I have my API keys ready:
  - [ ] Pexels API key: `____________________`
  - [ ] Pixabay API key: `____________________`
  - [ ] Unsplash Access key: `____________________`
- [ ] I've tested the app locally and it works
- [ ] I've chosen a hosting platform:
  - [ ] Render (recommended for beginners)
  - [ ] Vercel + Render (best performance)
  - [ ] Railway (easiest)

---

## 🔄 Phase 2: Push to GitHub (5 minutes)

- [ ] Opened terminal/PowerShell in project directory
- [ ] Ran `git init` (if not already initialized)
- [ ] Ran `git add .`
- [ ] Ran `git commit -m "Ready for deployment"`
- [ ] Created GitHub repository at https://github.com/new
  - Repository name: `____________________`
  - Set to Public: ✅
- [ ] Ran `git remote add origin <your-repo-url>`
- [ ] Ran `git push -u origin main`
- [ ] Verified code is on GitHub ✅

**My GitHub Repo URL**: `https://github.com/____________/____________`

---

## 🖥️ Phase 3: Deploy Backend (5 minutes)

- [ ] Signed up at hosting platform
- [ ] Created new Web Service
- [ ] Connected GitHub repository
- [ ] Configured settings:
  - [ ] Name: `____________________`
  - [ ] Root Directory: `backend`
  - [ ] Runtime: `Python 3`
  - [ ] Build Command: `pip install -r requirements.txt`
  - [ ] Start Command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
  - [ ] Instance Type: `Free`
- [ ] Added Environment Variables:
  - [ ] `PEXELS_API_KEY` = (my key)
  - [ ] `PIXABAY_API_KEY` = (my key)
  - [ ] `UNSPLASH_ACCESS_KEY` = (my key)
- [ ] Clicked "Create Web Service" / "Deploy"
- [ ] Waited for deployment to complete ✅
- [ ] Tested backend health check: `https://______.onrender.com/`
  - [ ] Saw: `{"message": "AI Stock Media Search API is running"}`
- [ ] Saved API docs URL: `https://______.onrender.com/docs`

**My Backend URL**: `https://______________________.onrender.com`

---

## 🎨 Phase 4: Deploy Frontend (5 minutes)

### If using Render:
- [ ] Clicked "New +" → "Static Site"
- [ ] Selected same GitHub repository
- [ ] Configured settings:
  - [ ] Name: `____________________`
  - [ ] Root Directory: `frontend`
  - [ ] Build Command: `npm install && npm run build`
  - [ ] Publish Directory: `dist`
- [ ] Added Environment Variable:
  - [ ] `VITE_API_URL` = (my backend URL from Phase 3)
- [ ] Clicked "Create Static Site"
- [ ] Waited for deployment ✅

### If using Vercel:
- [ ] Went to vercel.com
- [ ] Clicked "Add New Project"
- [ ] Imported GitHub repository
- [ ] Configured:
  - [ ] Framework Preset: `Vite`
  - [ ] Root Directory: `frontend`
  - [ ] Build Command: `npm run build`
  - [ ] Output Directory: `dist`
- [ ] Added Environment Variable:
  - [ ] `VITE_API_URL` = (my backend URL from Phase 3)
- [ ] Clicked "Deploy"
- [ ] Waited for deployment ✅

**My Frontend URL**: `https://______________________.vercel.app`
(or `.onrender.com` if using Render)

---

## 🧪 Phase 5: Testing (2 minutes)

- [ ] Opened my frontend URL in browser
- [ ] Page loaded successfully ✅
- [ ] Waited 30 seconds (in case backend is sleeping)
- [ ] Searched for "nature"
- [ ] Got results! ✅
- [ ] Verified results from multiple sources:
  - [ ] Pexels results showing
  - [ ] Pixabay results showing
  - [ ] Unsplash results showing
- [ ] Clicked on an image to preview
- [ ] Preview modal works ✅
- [ ] Tried downloading an image
- [ ] Download works ✅
- [ ] Checked browser console (F12)
  - [ ] No red errors
- [ ] Tested on mobile (optional)
  - [ ] Responsive design works ✅

---

## 🎉 Phase 6: Share & Celebrate! (5 minutes)

- [ ] Bookmarked my live app URL
- [ ] Added to my portfolio website
- [ ] Shared on social media:
  - [ ] LinkedIn
  - [ ] Twitter/X
  - [ ] Instagram
  - [ ] Facebook
  - [ ] Other: `____________________`
- [ ] Sent to friends/family
- [ ] Updated my resume with this project
- [ ] Celebrated! 🎊🎉🥳

---

## 📝 My Deployment Info

**Quick Reference:**

| Item | URL/Value |
|------|-----------|
| GitHub Repo | `https://github.com/______/______` |
| Frontend (Live App) | `https://______________.____` |
| Backend (API) | `https://______________.onrender.com` |
| API Documentation | `https://______________.onrender.com/docs` |
| Deployed On | `____/____/2025` |
| Hosting Platform | `☐ Render  ☐ Vercel  ☐ Railway` |

---

## 🔧 If Something Went Wrong

- [ ] Checked `DEPLOYMENT_TROUBLESHOOTING.md`
- [ ] Reviewed deployment logs
- [ ] Verified all environment variables
- [ ] Waited 30 seconds for backend wake-up
- [ ] Tried searching again
- [ ] Issue resolved! ✅

**Common Issues I Hit:**
1. `____________________` - Fixed by: `____________________`
2. `____________________` - Fixed by: `____________________`

---

## 🚀 Future Enhancements

Things I want to add later:

- [ ] Custom domain
- [ ] User authentication
- [ ] Save favorite images
- [ ] Search history
- [ ] Dark mode toggle
- [ ] More API sources
- [ ] Advanced filters
- [ ] Analytics tracking
- [ ] Other: `____________________`

---

## 📊 Stats to Track

| Date | Visitors | Searches | Notes |
|------|----------|----------|-------|
| ____/____/2025 | ___ | ___ | Launch day! |
| ____/____/2025 | ___ | ___ | |
| ____/____/2025 | ___ | ___ | |

---

## ✅ Final Checklist

**My app is successfully deployed when:**

- [x] ✅ Frontend loads without errors
- [x] ✅ Search returns results
- [x] ✅ Results from all 3 sources appear
- [x] ✅ Images display correctly
- [x] ✅ Downloads work
- [x] ✅ No console errors
- [x] ✅ Works on mobile
- [x] ✅ Shared with at least 5 people
- [x] ✅ Added to my portfolio

---

**Deployment Status**: ☐ Not Started  ☐ In Progress  ☐ **COMPLETED!** 🎉

**Date Completed**: `____/____/2025`

**Total Time Taken**: `____` minutes

**Overall Experience**: ☐ 😫 Difficult  ☐ 😐 Okay  ☐ 😊 Good  ☐ 🎉 Amazing!

---

**Congratulations on deploying your Stock Media Crawler!** 🚀

*Save this file to track future updates and improvements!*
