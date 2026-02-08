# AI Empathy Diary Backend - Project Structure

## Directory Layout

```
study-05/
├── .env                              # Environment variables (parent directory)
│   ├── OPENROUTER_API_KEY
│   └── TEXT_MODEL
│
├── PRD_AI_Empathy_Diary.md          # Product Requirements Document
│
└── backend/                          # Backend application directory
    ├── diary.db                      # SQLite database (auto-created)
    │
    ├── app/                          # Main application package
    │   ├── __init__.py              # Package initialization
    │   ├── main.py                  # FastAPI application (300+ lines)
    │   ├── database.py              # Database configuration
    │   ├── models.py                # SQLAlchemy ORM models
    │   ├── schemas.py               # Pydantic validation schemas
    │   │
    │   └── services/                # Business logic services
    │       ├── __init__.py
    │       └── ai_service.py        # OpenRouter AI integration (250+ lines)
    │
    ├── requirements.txt              # Python dependencies
    ├── .gitignore                   # Git ignore rules
    ├── run.sh                       # Startup script (executable)
    │
    ├── test_api.py                  # Automated test suite
    │
    ├── README.md                    # Main documentation
    ├── DEPLOYMENT.md                # Deployment guide
    ├── USAGE_EXAMPLES.md            # Client integration examples
    ├── CHECKLIST.md                 # Implementation verification
    ├── IMPLEMENTATION_SUMMARY.md    # Implementation overview
    └── PROJECT_STRUCTURE.md         # This file
```

## File Descriptions

### Configuration Files

**`.env` (parent directory)**
- Environment variables configuration
- API keys and model settings
- Required before running the application

**`requirements.txt`**
- Python package dependencies
- Pinned versions for reproducibility
- Install with: `pip install -r requirements.txt`

**`.gitignore`**
- Excludes virtual environments
- Excludes database files
- Excludes Python cache files
- Excludes sensitive .env files

**`run.sh`**
- Automated startup script
- Creates virtual environment
- Installs dependencies
- Starts uvicorn server
- Executable: `chmod +x run.sh`

### Application Code

**`app/__init__.py`**
- Package initialization
- Version information

**`app/main.py`** (Core Application)
- FastAPI application setup
- CORS middleware configuration
- Lifespan management (database initialization)
- API endpoint definitions:
  - Health checks (/, /health)
  - Analysis endpoint (/api/analyze)
  - CRUD endpoints (/api/entries)
- Error handling
- Request/response logging

**`app/database.py`** (Database Layer)
- SQLAlchemy engine configuration
- Session factory setup
- Database initialization function
- Dependency injection for sessions
- SQLite connection with threading support

**`app/models.py`** (Data Models)
- DiaryEntry SQLAlchemy model
- Table schema definition
- Column types and constraints
- Relationships (if any)

**`app/schemas.py`** (Validation Schemas)
- Pydantic models for type validation
- Request schemas (AnalyzeRequest, CreateEntryRequest)
- Response schemas (AnalyzeResponse, DiaryEntryResponse, etc.)
- Field validators
- JSON schema examples

**`app/services/ai_service.py`** (AI Integration)
- OpenRouter API integration
- Emotion detection logic
- Empathy response generation
- Crisis keyword detection
- Error handling and retries
- Logging and monitoring
- Korean language prompts

### Testing Files

**`test_api.py`**
- Automated test suite
- Health check tests
- Validation tests
- CRUD operation tests
- AI analysis tests
- Error handling tests

### Documentation Files

**`README.md`**
- Project overview
- Setup instructions
- API endpoint documentation
- Quick start guide
- Troubleshooting

**`DEPLOYMENT.md`**
- Local development setup
- Docker deployment
- Cloud platform deployment (Heroku, Railway, DigitalOcean)
- VPS deployment with Nginx
- Production configuration
- Security checklist
- Backup strategies

**`USAGE_EXAMPLES.md`**
- Python client examples
- JavaScript/TypeScript examples
- cURL commands
- React integration
- Vue integration
- Error handling patterns
- Best practices

**`CHECKLIST.md`**
- Implementation verification
- Feature checklist
- API endpoint checklist
- Security checklist
- Documentation checklist

**`IMPLEMENTATION_SUMMARY.md`**
- High-level overview
- Features implemented
- Technical stack
- Quick start
- Example usage
- Production considerations

**`PROJECT_STRUCTURE.md`** (This File)
- Directory layout
- File descriptions
- Data flow
- Component relationships

### Runtime Files (Auto-Generated)

**`diary.db`** (Created on first run)
- SQLite database file
- Stores diary entries
- Auto-initialized by SQLAlchemy
- Not tracked in git

**`venv/`** (Created by run.sh or manually)
- Python virtual environment
- Isolated dependencies
- Not tracked in git

## Data Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                          Client                                  │
│                    (Browser/Mobile App)                          │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           │ HTTP/HTTPS Request
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                       FastAPI App                                │
│                      (app/main.py)                               │
│                                                                   │
│  ┌─────────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │  CORS Middleware│  │   Logging    │  │  Validation  │       │
│  └─────────────────┘  └──────────────┘  └──────────────┘       │
└──────────────┬──────────────────────────────────────────────────┘
               │
               ├─────────────────┐
               │                 │
               ▼                 ▼
    ┌──────────────────┐  ┌─────────────────┐
    │   AI Service     │  │   Database      │
    │ (ai_service.py)  │  │  (database.py)  │
    └────────┬─────────┘  └────────┬────────┘
             │                     │
             │                     │
             ▼                     ▼
    ┌─────────────────┐  ┌─────────────────┐
    │ OpenRouter API  │  │  SQLite DB      │
    │  (External)     │  │  (diary.db)     │
    └─────────────────┘  └─────────────────┘
```

## Component Relationships

### Request Flow (Analyze Entry)

1. **Client** sends POST to `/api/analyze` with diary text
2. **main.py** receives request
3. **Pydantic** validates request against `AnalyzeRequest` schema
4. **ai_service.py** analyzes entry:
   - Calls OpenRouter API for emotion detection
   - Calls OpenRouter API for empathy response
   - Checks for crisis keywords
5. **main.py** returns response as `AnalyzeResponse`
6. **Client** receives emotion + AI response

### Request Flow (Save Entry)

1. **Client** sends POST to `/api/entries` with entry data
2. **main.py** receives request
3. **Pydantic** validates request against `CreateEntryRequest` schema
4. **database.py** provides database session
5. **models.py** DiaryEntry model created
6. **SQLAlchemy** saves to database
7. **main.py** returns saved entry as `DiaryEntryResponse`
8. **Client** receives confirmation with entry ID

### Request Flow (Get Entries)

1. **Client** sends GET to `/api/entries`
2. **main.py** receives request
3. **database.py** provides database session
4. **SQLAlchemy** queries DiaryEntry table
5. **main.py** converts to `DiaryEntriesResponse`
6. **Client** receives list of entries

## Environment Configuration

### Development
```bash
# .env file in parent directory
OPENROUTER_API_KEY=sk-or-v1-...
TEXT_MODEL=upstage/solar-pro-3:free
```

### Production (Additional)
```bash
DATABASE_URL=postgresql://user:pass@host:port/db
LOG_LEVEL=WARNING
CORS_ORIGINS=https://yourdomain.com
```

## Logging

Logs are written to stdout with format:
```
%(asctime)s - %(name)s - %(levelname)s - %(message)s
```

Logged information includes:
- Server startup/shutdown
- Incoming requests
- AI service calls
- Database operations
- Errors and exceptions

## Database Schema

### diary_entries Table

| Column      | Type     | Constraints                    |
|-------------|----------|--------------------------------|
| id          | Integer  | Primary Key, Auto Increment    |
| text        | Text     | Not Null                       |
| emotion     | String   | Not Null, Max 50 chars         |
| ai_response | Text     | Not Null                       |
| created_at  | DateTime | Not Null, Default UTC now      |

### Indexes
- Primary key index on `id`
- Automatic timestamp sorting via `created_at`

## API Endpoints

### Health
- `GET /` - Root endpoint
- `GET /health` - Health check

### Analysis
- `POST /api/analyze` - Analyze diary entry

### CRUD Operations
- `POST /api/entries` - Create entry
- `GET /api/entries` - List entries (paginated)
- `GET /api/entries/{id}` - Get single entry
- `DELETE /api/entries/{id}` - Delete entry

## Dependencies Graph

```
app/main.py
├── app/database.py
│   └── app/models.py
├── app/schemas.py
└── app/services/ai_service.py
    └── External: OpenRouter API
```

## Security Layers

1. **Environment Variables** - API keys not in code
2. **Input Validation** - Pydantic schemas
3. **SQL Injection Protection** - SQLAlchemy ORM
4. **CORS** - Restricted origins
5. **Error Sanitization** - User-friendly messages
6. **Logging** - Audit trail

## Scalability Considerations

### Current (V1)
- Single SQLite database
- Single uvicorn worker
- File-based storage
- Local deployment

### Future (V2)
- PostgreSQL database
- Multiple workers
- Redis caching
- Load balancer
- Cloud deployment

## Development Workflow

1. **Setup**
   ```bash
   cd backend
   ./run.sh
   ```

2. **Development**
   - Edit code in `app/`
   - Uvicorn auto-reloads on changes
   - Check logs in terminal

3. **Testing**
   ```bash
   python test_api.py
   ```

4. **Documentation**
   - Auto-generated: http://localhost:8000/docs
   - Alternative: http://localhost:8000/redoc

5. **Deployment**
   - Follow DEPLOYMENT.md
   - Configure production environment
   - Set up monitoring

## Size Metrics

- Total Python code: ~1,500 lines
- Documentation: ~3,000 lines
- Test code: ~200 lines
- Configuration: ~50 lines

## Code Quality

- Type hints throughout
- Comprehensive docstrings
- Error handling in all endpoints
- Logging for debugging
- Separation of concerns
- DRY principles followed

## Next Steps After Setup

1. Start server: `./run.sh`
2. Test API: `python test_api.py`
3. Check docs: http://localhost:8000/docs
4. Integrate with frontend
5. Deploy to production (see DEPLOYMENT.md)
