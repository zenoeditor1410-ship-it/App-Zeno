# Development Guide

## Project Structure

```
App-Zeno/
├── backend/              # Python FastAPI backend
├── frontend/             # React frontend
├── docs/                 # Documentation
└── docker-compose.yml    # Docker orchestration
```

## Backend Architecture

### Entry Point: `main.py`
- FastAPI application initialization
- CORS and middleware configuration
- Route registration

### Routes (`routes/`)
- **health.py** - Health checks and API status
- **summarize.py** - Text, document, website, and video summarization
- **transcribe.py** - Video transcription
- **translate.py** - Text translation

### Services (`services/`)
- **summarizer.py** - Core summarization logic with chunking support
- **text_processor.py** - PDF/DOCX extraction
- **web_scraper.py** - Website content extraction
- **transcriber.py** - Video transcription via OpenAI Whisper
- **translator.py** - Text translation with fallback options

## Frontend Architecture

### Main Component: `App.js`
- Multi-tab interface
- Tab management
- Health check integration

### Components (`components/`)
- **SummarizeText.js** - Free text summarization
- **SummarizeDocument.js** - File upload & processing
- **SummarizeWebsite.js** - URL input & scraping
- **SummarizeVideo.js** - Video URL input
- **TranscribeVideo.js** - Video transcription

### API Client: `api/client.js`
- Centralized API calls
- Error handling
- Request/response formatting

## Development Workflow

### Adding a New Feature

1. **Backend:**
   - Create route in `routes/`
   - Implement service logic in `services/`
   - Add API documentation in `docs/API.md`

2. **Frontend:**
   - Create component in `components/`
   - Add API call in `api/client.js`
   - Integrate in `App.js`

3. **Testing:**
   - Test API endpoint with curl or Postman
   - Test UI component in browser
   - Verify error handling

### Code Style

**Python:**
- PEP 8 compliance
- Type hints where possible
- Async/await for I/O operations

**JavaScript/React:**
- Functional components with hooks
- Material-UI components
- React Query for data fetching

## Key Technologies

### Backend
- **FastAPI** - Modern Python web framework
- **OpenAI API** - LLM for summarization
- **PyMuPDF** - PDF extraction
- **Trafilatura** - Web scraping
- **yt-dlp** - Video downloading
- **Whisper API** - Speech-to-text

### Frontend
- **React 18** - UI library
- **Material-UI 5** - Component library
- **Axios** - HTTP client
- **React Query** - Data fetching & caching

## Running Tests

### Backend
```bash
cd backend
pytest
```

### Frontend
```bash
cd frontend
npm test
```

## Performance Optimization

### Backend
1. **Chunking** - Large texts split into 7000-token chunks
2. **Token counting** - tiktoken for accurate estimates
3. **Async operations** - Non-blocking I/O
4. **Caching** - Cache frequently accessed data

### Frontend
1. **React Query** - Client-side caching
2. **Code splitting** - Lazy loading components
3. **Memoization** - Prevent unnecessary re-renders

## Deployment

### Production Build

**Frontend:**
```bash
cd frontend
npm run build
```

**Backend:**
```bash
docker build -t zeno-backend backend/
```

### Environment Variables (Production)
```
OPENAI_API_KEY=production_key
GOOGLE_TRANSLATE_API_KEY=production_key
DEBUG=False
CORS_ORIGINS=https://yourdomain.com
```

## Logging

Backend logs are printed to console. In production, consider:
- Structured logging (JSON)
- Log aggregation service
- Error tracking (Sentry)

## Common Tasks

### Add New Language Support
1. Update `getSupportedLanguages()` in `translator.py`
2. Update language list in `translate.py` route
3. Update frontend language select component

### Improve Summarization Quality
1. Adjust prompt in `get_summary_prompt()` in `summarizer.py`
2. Experiment with different temperature values
3. Test with different chunk sizes

### Add New Input Type
1. Create new route in `routes/`
2. Create service function in `services/`
3. Create React component
4. Add tab in `App.js`

## Useful Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Material-UI Documentation](https://mui.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [Docker Documentation](https://docs.docker.com/)

## Troubleshooting Development

### Backend won't start
- Check Python version: `python --version`
- Verify dependencies: `pip install -r requirements.txt`
- Check logs for detailed errors

### Frontend build errors
- Clear node_modules: `rm -rf node_modules && npm install`
- Check Node version: `node --version`
- Clear npm cache: `npm cache clean --force`

### API connection issues
- Verify backend is running: `curl http://localhost:8000/api/health`
- Check CORS settings in `main.py`
- Verify frontend API URL in environment
