# Stock Media AI Search Engine

A modern, AI-powered stock media search application that aggregates images and videos from multiple free sources (Pexels, Pixabay, Unsplash) with intelligent query expansion and autocomplete suggestions powered by Google Gemini.

## 🎯 Project Overview

This is a full-stack web application that provides:
- **Multi-source search**: Searches across Pexels, Pixabay, and Unsplash simultaneously
- **AI-powered query expansion**: Uses Google Gemini to expand user queries into multiple visually descriptive search terms
- **Smart autocomplete**: Google Suggest-style autocomplete with AI-generated suggestions
- **Intelligent deduplication**: Removes duplicate results across sources
- **Quality scoring**: Ranks results based on likes, downloads, and views
- **Modern UI**: Beautiful, responsive interface with smooth animations

## 🏗️ Architecture

### Backend (FastAPI)
- **Framework**: FastAPI (Python)
- **APIs Used**: 
  - Pexels API (images & videos)
  - Pixabay API (images & videos)
  - Unsplash API (images only)
  - Google Gemini API (AI query expansion & suggestions)
- **Key Features**:
  - Concurrent API calls for fast results
  - Smart deduplication algorithm
  - Quality-based result ranking
  - AI-powered query expansion with fallback logic
  - Real-time autocomplete suggestions

### Frontend (React + Vite)
- **Framework**: React 19 with Vite
- **Styling**: Tailwind CSS with custom glassmorphism effects
- **Key Features**:
  - Responsive masonry grid layout
  - Smooth fade-in/fade-out transitions
  - Debounced autocomplete (500ms)
  - Modal preview for images/videos
  - Download functionality
  - Loading states with skeleton screens

## 📁 Project Structure

```
stock-media-crawler/
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── requirements.txt        # Python dependencies
│   ├── runtime.txt            # Python version for deployment
│   ├── Procfile               # Render deployment config
│   ├── .env.example           # Environment variables template
│   ├── models/
│   │   └── media.py           # Pydantic models (MediaItem, SearchRequest)
│   └── services/
│       ├── ai_service.py      # Gemini AI integration
│       ├── crawler_service_fast.py  # Multi-source API crawler
│       └── dedup_service.py   # Deduplication logic
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Main application component
│   │   ├── index.css          # Global styles + Tailwind
│   │   └── components/
│   │       ├── SearchBar.jsx  # Search input with autocomplete
│   │       ├── MediaCard.jsx  # Individual media item card
│   │       ├── MediaModal.jsx # Full-screen preview modal
│   │       ├── VideoPlayer.jsx # Video playback component
│   │       ├── LoadingSkeleton.jsx # Loading state UI
│   │       └── ProgressBar.jsx # Search progress indicator
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 🚀 Local Development Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- API Keys for:
  - [Pexels](https://www.pexels.com/api/)
  - [Pixabay](https://pixabay.com/api/docs/)
  - [Unsplash](https://unsplash.com/developers)
  - [Google Gemini](https://ai.google.dev/)

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # Mac/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` and add your API keys:
   ```
   PEXELS_API_KEY=your_actual_key
   PIXABAY_API_KEY=your_actual_key
   UNSPLASH_ACCESS_KEY=your_actual_key
   GEMINI_API_KEY=your_actual_key
   ```

5. **Run the backend**:
   ```bash
   python main.py
   ```
   Backend will run on `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Run the development server**:
   ```bash
   npm run dev
   ```
   Frontend will run on `http://localhost:5173`

## 🌐 Deployment

### Backend Deployment (Render)

1. **Create a new Web Service** on [Render](https://render.com)
2. **Connect your GitHub repository**
3. **Configure the service**:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Root Directory**: `backend`
4. **Add environment variables** in Render dashboard:
   - `PEXELS_API_KEY`
   - `PIXABAY_API_KEY`
   - `UNSPLASH_ACCESS_KEY`
   - `GEMINI_API_KEY`
5. **Deploy** - Render will automatically deploy on git push

### Frontend Deployment (Render)

1. **Create a new Static Site** on Render
2. **Connect your GitHub repository**
3. **Configure the service**:
   - **Build Command**: `npm install && npm run build`
   - **Publish Directory**: `dist`
   - **Root Directory**: `frontend`
4. **Add environment variable**:
   - `VITE_API_URL`: Your backend URL (e.g., `https://your-backend.onrender.com`)
5. **Deploy**

## 🔑 API Keys & Environment Variables

### Required Environment Variables

**Backend** (`backend/.env`):
- `PEXELS_API_KEY`: Get from [Pexels API](https://www.pexels.com/api/)
- `PIXABAY_API_KEY`: Get from [Pixabay API](https://pixabay.com/api/docs/)
- `UNSPLASH_ACCESS_KEY`: Get from [Unsplash Developers](https://unsplash.com/developers)
- `GEMINI_API_KEY`: Get from [Google AI Studio](https://ai.google.dev/)

**Frontend** (Render environment variable):
- `VITE_API_URL`: Your deployed backend URL

### Security Notes
- ⚠️ **NEVER commit `.env` files to git**
- ✅ `.env` is already in `.gitignore`
- ✅ Use `.env.example` as a template
- ✅ Add real keys only in Render dashboard for production

## 🧠 AI Features

### 1. Query Expansion
When a user searches for "sunset", the AI expands it to:
- "sunset city skyline"
- "golden hour sunset"
- "sunset ocean waves"

This increases result diversity and relevance.

### 2. Autocomplete Suggestions
As users type, the AI generates contextual suggestions:
- User types: "sun"
- AI suggests: "sunset beach", "sunrise mountains", "sunny day park", etc.

### 3. Fallback Logic
If Gemini API fails or is slow, the system falls back to heuristic-based expansion to ensure the app never breaks.

## 🎨 Key Features Explained

### Multi-Source Search
- Searches **3 platforms simultaneously** using `asyncio.gather()`
- Results are interleaved for diversity
- Typical response time: 2-3 seconds for 100+ results

### Deduplication
- Compares image URLs and titles
- Removes exact duplicates
- Keeps highest-quality version when duplicates found

### Quality Scoring
Formula: `(likes × 0.3) + (downloads × 0.1) + (views × 0.001)`
- Results sorted by quality score (highest first)
- Ensures best content appears at the top

### Autocomplete
- **Debounced**: Waits 500ms after user stops typing
- **Minimum length**: Triggers after 2 characters
- **Smooth transitions**: 200ms fade-in/fade-out
- **Click-outside to close**: Dismisses on blur

## 🛠️ Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Uvicorn**: ASGI server
- **httpx**: Async HTTP client for API calls
- **python-dotenv**: Environment variable management
- **google-generativeai**: Gemini AI SDK

### Frontend
- **React 19**: Latest React with hooks
- **Vite**: Fast build tool and dev server
- **Tailwind CSS**: Utility-first CSS framework
- **ESLint**: Code linting

## 📊 Performance

- **Search Speed**: ~2-3 seconds for 100 results
- **Concurrent Requests**: All 3 APIs called simultaneously
- **Caching**: Browser caches images automatically
- **Lazy Loading**: Images load as user scrolls

## 🐛 Troubleshooting

### Backend won't start
- Check if port 8000 is available
- Verify all API keys are set in `.env`
- Check Python version: `python --version` (should be 3.11+)

### Frontend can't connect to backend
- Verify backend is running on `http://localhost:8000`
- Check `VITE_API_URL` in frontend (defaults to localhost:8000)
- Check browser console for CORS errors

### No search results
- Verify API keys are valid
- Check backend logs for API errors
- Test individual APIs: `curl http://localhost:8000/`

### Autocomplete not working
- Check browser console for errors
- Verify Gemini API key is valid
- Fallback suggestions should still work even if Gemini fails

## 📝 Development Notes

### Code Organization
- **Models** (`models/media.py`): Pydantic models for type safety
- **Services** (`services/`): Business logic separated from routes
- **Components** (`frontend/src/components/`): Reusable React components

### Design Decisions
1. **Why FastAPI?**: Async support for concurrent API calls
2. **Why Vite?**: Faster than Create React App, better dev experience
3. **Why Gemini?**: Free tier, good quality, fast response times
4. **Why no database?**: Stateless design, all data from external APIs

### Future Enhancements
- [ ] User accounts and saved searches
- [ ] Collections/favorites
- [ ] Advanced filters (color, orientation, size)
- [ ] Pagination for large result sets
- [ ] Image similarity search

## 📄 License

This project uses free APIs and is intended for educational/personal use. Respect the terms of service for:
- Pexels API
- Pixabay API
- Unsplash API
- Google Gemini API

## 🤝 Contributing

This is a personal project, but suggestions are welcome! Key areas for improvement:
- Additional media sources
- Better AI prompts for query expansion
- UI/UX enhancements
- Performance optimizations

## 📞 Support

For issues or questions:
1. Check the troubleshooting section above
2. Review API documentation for the specific service
3. Check browser/server console logs

---

**Built with ❤️ using AI-powered development**
