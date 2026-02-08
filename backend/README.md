# AI Empathy Diary - Backend API

FastAPI backend for the AI Empathy Diary application, providing emotion analysis and empathetic AI responses for emotional journaling.

## Features

- **Emotion Detection**: Analyzes diary entries to detect primary emotions using AI
- **Empathetic Responses**: Generates warm, supportive AI responses in Korean
- **Diary Management**: Store, retrieve, and delete diary entries
- **Crisis Detection**: Identifies crisis keywords and provides support resources
- **OpenRouter Integration**: Uses free AI models via OpenRouter API

## Technology Stack

- **FastAPI**: Modern, fast web framework
- **SQLAlchemy**: SQL toolkit and ORM
- **SQLite**: Lightweight database
- **Pydantic**: Data validation
- **OpenRouter API**: AI model integration
- **HTTPX**: Async HTTP client

## Setup

### Prerequisites

- Python 3.11+
- OpenRouter API key (in parent `.env` file)

### Installation

1. Create a virtual environment:
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Ensure `.env` file exists in parent directory with:
```
OPENROUTER_API_KEY=your_api_key_here
TEXT_MODEL=upstage/solar-pro-3:free
```

### Run the Server

```bash
# Development mode with auto-reload
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or using Python
python -m app.main
```

The API will be available at:
- API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Alternative Docs: http://localhost:8000/redoc

## API Endpoints

### Health Check

```
GET /
GET /health
```

### Analysis

```
POST /api/analyze
```

Analyze diary entry and return emotion + empathetic response.

**Request Body:**
```json
{
  "text": "오늘 정말 힘든 하루였어요"
}
```

**Response:**
```json
{
  "emotion": "슬픔",
  "ai_response": "힘든 하루를 보내셨네요. 그런 날이 있는 것은 당연한 일이에요. 당신의 감정을 나눠주셔서 감사합니다."
}
```

### Diary Entries

```
POST   /api/entries        # Create entry
GET    /api/entries        # Get all entries
GET    /api/entries/{id}   # Get single entry
DELETE /api/entries/{id}   # Delete entry
```

**Create Entry:**
```json
{
  "text": "오늘 정말 힘든 하루였어요",
  "emotion": "슬픔",
  "ai_response": "힘든 하루를 보내셨네요..."
}
```

**Get Entries Response:**
```json
{
  "entries": [
    {
      "id": 1,
      "text": "오늘 정말 힘든 하루였어요",
      "emotion": "슬픔",
      "ai_response": "힘든 하루를 보내셨네요...",
      "created_at": "2026-02-08T12:00:00"
    }
  ],
  "total": 1
}
```

## Project Structure

```
backend/
├── app/
│   ├── __init__.py           # App initialization
│   ├── main.py               # FastAPI app and endpoints
│   ├── models.py             # SQLAlchemy models
│   ├── schemas.py            # Pydantic schemas
│   ├── database.py           # Database configuration
│   └── services/
│       ├── __init__.py
│       └── ai_service.py     # OpenRouter AI integration
├── requirements.txt
├── .gitignore
└── README.md
```

## Emotion Categories

The system detects 14 emotion categories (in Korean):

- 행복 (Happy)
- 슬픔 (Sad)
- 불안 (Anxious)
- 분노 (Angry)
- 좌절 (Frustrated)
- 외로움 (Lonely)
- 감사 (Grateful)
- 흥분 (Excited)
- 피곤 (Tired)
- 압도됨 (Overwhelmed)
- 자부심 (Proud)
- 평화 (Peaceful)
- 혼란 (Confused)
- 희망 (Hopeful)

## Error Handling

All endpoints return appropriate HTTP status codes:

- `200`: Success
- `201`: Created
- `204`: No Content (delete success)
- `400`: Bad Request (validation error)
- `404`: Not Found
- `500`: Internal Server Error
- `503`: Service Unavailable

Error responses include:
```json
{
  "detail": "Error message in Korean"
}
```

## Logging

The application uses Python's built-in logging with INFO level by default. Logs include:

- API request/response information
- Emotion detection results
- Error details
- Database operations

## Security Features

- **Input Validation**: Pydantic schemas validate all inputs
- **API Key Protection**: OpenRouter API key stored in environment variables
- **CORS**: Configured for local development origins
- **Crisis Detection**: Identifies self-harm keywords and provides support resources
- **Error Sanitization**: User-friendly error messages without sensitive details

## Performance

- **Response Time**: < 3 seconds for AI analysis (95th percentile)
- **Timeout**: 10-second timeout for OpenRouter API calls
- **Database**: SQLite with proper indexing
- **Async**: Async/await for AI service calls

## Development

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

### Code Quality

```bash
# Format code
black app/

# Lint
flake8 app/

# Type checking
mypy app/
```

## Deployment

### Production Considerations

1. **Environment Variables**: Set production OpenRouter API key
2. **Database**: Consider migrating to PostgreSQL for production
3. **CORS**: Update allowed origins for production frontend
4. **Logging**: Configure logging level and output
5. **HTTPS**: Ensure HTTPS for production deployment
6. **Rate Limiting**: Add rate limiting middleware for production
7. **Monitoring**: Add health check monitoring

### Docker Deployment

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Troubleshooting

### Common Issues

1. **Module not found errors**:
   - Ensure virtual environment is activated
   - Run from backend directory

2. **OpenRouter API errors**:
   - Verify API key in `.env` file
   - Check model availability
   - Ensure internet connection

3. **Database errors**:
   - Database is auto-created on first run
   - Check write permissions in backend directory

4. **Import errors**:
   - Ensure all `__init__.py` files exist
   - Run from backend directory with `python -m app.main`

## License

MIT License

## Support

For issues or questions, please check the API documentation at `/docs` or contact the development team.
