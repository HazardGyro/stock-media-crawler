# 🚀 Quick Start Guide - Performance Mode

## TL;DR - Get Started in 3 Steps

### Step 1: Get Free API Keys (5 minutes)

Open these links and sign up for free API keys:

1. **Pexels** → https://www.pexels.com/api/
   - Sign up → Go to "Your API Key" → Copy key
   
2. **Pixabay** → https://pixabay.com/api/docs/
   - Sign up → Go to "API" section → Copy key
   
3. **Unsplash** → https://unsplash.com/developers
   - Create new app → Copy "Access Key"

### Step 2: Add Keys to .env File

1. Open `backend\.env` (or create it from `backend\.env.example`)
2. Paste your keys:

```env
PEXELS_API_KEY=paste_your_pexels_key_here
PIXABAY_API_KEY=paste_your_pixabay_key_here
UNSPLASH_ACCESS_KEY=paste_your_unsplash_key_here
```

3. Save the file

### Step 3: Restart the Backend

If the backend is already running, stop it (Ctrl+C) and restart:

```powershell
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## ✅ Done!

Your searches will now be **10-20x faster** (1-3 seconds instead of 30-60 seconds)!

## Test It Out

1. Open http://localhost:5173
2. Search for "sunset" or "construction"
3. Watch the results load in **1-3 seconds** instead of 30-60 seconds!

## Troubleshooting

### "No results found"
- Check that your API keys are correct in `backend\.env`
- Look at the backend console for error messages
- Make sure there are no extra spaces in your `.env` file

### "Still slow"
- Make sure you restarted the backend after adding API keys
- Check that `crawler_service_fast.py` is being used (check backend console)

### "API errors"
- Verify your API keys are active
- Check you haven't exceeded rate limits (unlikely for normal use)

## Need Help?

See the detailed guides:
- `PERFORMANCE_GUIDE.md` - Full setup instructions
- `OPTIMIZATION_SUMMARY.md` - What changed and why
- `README.md` - Complete documentation
