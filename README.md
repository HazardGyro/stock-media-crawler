# 🎬 Stock Media Crawler

An AI-powered web application that searches and aggregates stock videos and images from multiple free sources (Pexels, Pixabay, Unsplash) based on natural language queries.

## ⚡ Performance

**NEW**: Optimized for **10-20x faster searches** using official APIs instead of web scraping!
- Search time: **1-3 seconds** (down from 30-60 seconds)
- Higher quality results with better metadata
- More reliable and stable

📖 **See [PERFORMANCE_GUIDE.md](PERFORMANCE_GUIDE.md) for setup instructions**

## 🌐 Deploy & Share

Want to share your app with the world? Deploy it for **FREE**!

🚀 **[DEPLOY_NOW.md](DEPLOY_NOW.md)** - Quick deployment steps (15 minutes)  
📊 **[DEPLOYMENT_ARCHITECTURE.md](DEPLOYMENT_ARCHITECTURE.md)** - How it works  
📖 **[DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)** - Comprehensive guide with all options

## 🚀 Quick Start

### First Time Setup (Performance Mode)

1. **Run the setup script:**
   ```powershell
   .\setup-fast.ps1
   ```

2. **Get free API keys** (takes ~5 minutes):
   - [Pexels API](https://www.pexels.com/api/) - 200 requests/hour
   - [Pixabay API](https://pixabay.com/api/docs/) - 100 requests/minute
   - [Unsplash API](https://unsplash.com/developers) - 50 requests/hour

3. **Add API keys to `backend\.env`**

4. **Start the application:**
   ```powershell
   .\start.ps1
   ```

### Running the Application

Simply run:
```powershell
.\start.ps1
```

This will automatically:
- Start the backend server on port 8000
- Start the frontend server on port 5173
- Open the application in your browser

## 📋 Prerequisites

- **Python 3.8+** (for backend)
- **Node.js 16+** (for frontend)
- **API Keys** (free - see setup above)

## 🛠️ Manual Setup

### Backend Setup
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your API keys
```

### Frontend Setup
```powershell
cd frontend
npm install
```

### Manual Start

#### Backend (Terminal 1)
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend (Terminal 2)
```powershell
cd frontend
npm run dev
```

Then open http://localhost:5173 in your browser.

## 🌐 Application URLs

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 🎯 Features

- ⚡ **Blazing fast** concurrent API searches
- 🔍 Multi-source aggregation (Pexels, Pixabay, Unsplash)
- 🎨 Modern, responsive UI with glassmorphism design
- 🚀 Real-time search with progress tracking
- 📦 Automatic deduplication
- 🖼️ Support for both images and videos
- 💾 Download media directly
- 🎭 Image preview modal

## 📁 Project Structure

```
.
├── backend/                    # FastAPI backend
│   ├── models/                # Pydantic models
│   ├── services/              # Business logic
│   │   ├── crawler_service_fast.py  # Fast API-based crawler
│   │   └── crawler_service.py       # Legacy Selenium crawler
│   ├── .env.example          # Environment variables template
│   └── main.py               # API endpoints
├── frontend/                  # React + Vite frontend
│   └── src/                  # Source files
├── PERFORMANCE_GUIDE.md      # Detailed optimization guide
├── setup-fast.ps1           # Automated setup script
└── start.ps1                # Application startup script
```

## 🔧 Troubleshooting

### Backend won't start
- Make sure Python virtual environment is activated
- Check if port 8000 is already in use
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Ensure API keys are set in `backend\.env`

### Frontend won't start
- Make sure Node.js is installed
- Check if port 5173 is already in use
- Verify dependencies: `npm install`

### Slow searches or no results
- Check that API keys are correctly set in `backend\.env`
- Verify API keys are valid (check the backend console for errors)
- Check your internet connection
- Verify you haven't exceeded API rate limits

### Want to use without API keys?
- See [PERFORMANCE_GUIDE.md](PERFORMANCE_GUIDE.md) for Selenium fallback instructions
- Note: This will be 10-20x slower

## 📝 Notes

- **Free API tiers** are generous for personal use
- **Rate limits** are per hour/minute - the app respects these limits
- **Production use**: Consider upgrading to paid API tiers for higher limits
- All searches run **concurrently** for maximum speed

## 🎉 Enjoy!

Your Stock Media Crawler is now ready to use with blazing fast performance!
