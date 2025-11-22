# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability within this project, please do not report it publicly. Instead, please contact the project owner directly.

## Deployment Security Checklist

Before deploying this application, please ensure the following:

### 1. Environment Variables
- **NEVER** commit your `.env` file to version control.
- Use the provided `.env.example` as a template.
- Set your API keys (PEXELS_API_KEY, PIXABAY_API_KEY, UNSPLASH_ACCESS_KEY, GEMINI_API_KEY) as environment variables in your deployment platform (e.g., Render, Vercel, Heroku, AWS).

### 2. API Keys
- Ensure your API keys are restricted to the domains you are deploying to, if the provider supports it.
- Monitor your API usage to detect any unauthorized access.
- Rotate your keys periodically.

### 3. Dependencies
- Regularly update your dependencies to patch known vulnerabilities.
- Run `pip list --outdated` (backend) and `npm outdated` (frontend) to check for updates.

### 4. Logging
- In production, avoid logging sensitive information.
- The current configuration logs search queries to `backend/search_debug.txt`. Ensure this file is not accessible publicly if you deploy the backend to a server where the filesystem is exposed.

### 5. CORS
- The current backend is configured to allow all origins (`allow_origins=["*"]`).
- **Action Required**: For production, update `backend/main.py` to only allow your frontend's domain.
  ```python
  app.add_middleware(
      CORSMiddleware,
      allow_origins=["https://your-frontend-domain.com"],
      ...
  )
  ```
