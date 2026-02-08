# AI Empathy Diary - Setup Guide

Complete setup instructions for running the AI Empathy Diary application.

## Prerequisites

- Python 3.11+ (for backend)
- Node.js 18+ and npm (for frontend)
- OpenRouter API key

## Quick Start

### 1. Environment Setup

Create a `.env` file in the project root with your OpenRouter API key:

```bash
OPENROUTER_API_KEY=your_api_key_here
TEXT_MODEL=upstage/solar-pro-3:free
```

### 2. Start Backend (Terminal 1)

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at:
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

### 3. Start Frontend (Terminal 2)

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at:
- App: http://localhost:3000

## Verify Installation

1. **Backend Health Check**:
   ```bash
   curl http://localhost:8000/health
   # Should return: {"status": "healthy"}
   ```

2. **Frontend**: Open http://localhost:3000 in your browser
   - You should see "AI 공감 다이어리 📔" header
   - Warm peach/cream color palette
   - Text input field ready to use

## First Use

1. Type a diary entry in Korean (e.g., "오늘 정말 힘든 하루였어요")
2. Click "보내기" or press Ctrl+Enter
3. AI will analyze your emotion and respond with empathy
4. Your entry will be saved and displayed below

## Project Structure

```
study-05/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── main.py      # API endpoints
│   │   ├── models.py    # Database models
│   │   └── services/    # AI integration
│   └── requirements.txt
├── frontend/             # React frontend
│   ├── src/
│   │   ├── App.jsx      # Main component
│   │   ├── components/  # UI components
│   │   └── services/    # API client
│   └── package.json
├── .env                  # API keys (git-ignored)
└── PRD_AI_Empathy_Diary.md
```

## Features

### Frontend Features
- Beautiful warm color palette (peach, lavender, cream)
- Real-time character counter (3-300 chars)
- Emotion detection with emoji display
- Empathetic AI responses in Korean
- Entry history with delete functionality
- Smooth animations and transitions
- Fully responsive (mobile, tablet, desktop)
- WCAG 2.1 AA accessible

### Backend Features
- OpenRouter AI integration
- 14 emotion categories detection
- Crisis keyword detection
- SQLite database storage
- RESTful API endpoints
- Error handling with Korean messages

## Troubleshooting

### Backend Issues

**Import errors or module not found**:
```bash
cd backend
python -m app.main  # Run from backend directory
```

**Database errors**:
- Database is auto-created on first run
- Check write permissions in `backend/` directory

**OpenRouter API errors**:
- Verify `.env` file exists in project root
- Check API key is valid
- Ensure internet connection

### Frontend Issues

**Port 3000 already in use**:
- Vite will automatically use next available port
- Or stop other services using port 3000

**Backend connection errors**:
- Ensure backend is running at http://localhost:8000
- Check console for CORS errors
- Verify API endpoints in `src/services/api.js`

**Styling not working**:
- Clear browser cache
- Restart dev server: `npm run dev`
- Check Tailwind config in `tailwind.config.js`

## Development

### Backend Development

```bash
cd backend

# Run with auto-reload
uvicorn app.main:app --reload

# View API docs
open http://localhost:8000/docs
```

### Frontend Development

```bash
cd frontend

# Start dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## API Endpoints

### Analysis
- `POST /api/analyze` - Analyze diary entry and get AI response

### Entries
- `POST /api/entries` - Create new entry
- `GET /api/entries` - Get all entries
- `GET /api/entries/{id}` - Get single entry
- `DELETE /api/entries/{id}` - Delete entry

### Health
- `GET /health` - Check API health

## Environment Variables

```bash
# .env file (in project root)
OPENROUTER_API_KEY=sk-or-v1-xxxxx
TEXT_MODEL=upstage/solar-pro-3:free
```

## Browser Support

- Chrome/Edge (last 2 versions)
- Firefox (last 2 versions)
- Safari (last 2 versions)
- Mobile browsers (iOS Safari, Chrome Android)

## Performance

- **Backend**: < 3 seconds response time (95th percentile)
- **Frontend**: < 2 seconds initial load
- **Smooth animations**: 60fps on modern devices

## Security

- API key stored in environment variables
- Input validation on backend
- CORS configured for development
- No sensitive data exposed to client

## Next Steps

1. Try creating your first diary entry
2. Explore different emotions by writing various entries
3. Check the API documentation at http://localhost:8000/docs
4. Customize colors in `frontend/tailwind.config.js`

## Support

- Backend README: `backend/README.md`
- Frontend README: `frontend/README.md`
- Product Requirements: `PRD_AI_Empathy_Diary.md`

## License

MIT License

---

Enjoy your emotional wellness journey! 💕
