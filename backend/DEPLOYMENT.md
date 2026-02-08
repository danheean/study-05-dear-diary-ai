# Deployment Guide - AI Empathy Diary Backend

This guide covers deployment options for the AI Empathy Diary backend API.

## Quick Start (Local Development)

```bash
# 1. Navigate to backend directory
cd backend

# 2. Run the setup script
./run.sh

# The server will start on http://localhost:8000
# API docs available at http://localhost:8000/docs
```

## Manual Setup

### 1. Create Virtual Environment

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment

Ensure `.env` file exists in parent directory with:

```
OPENROUTER_API_KEY=your_api_key_here
TEXT_MODEL=upstage/solar-pro-3:free
```

### 4. Run Server

```bash
# Development mode
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Production mode
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## Testing the API

### Using cURL

```bash
# Health check
curl http://localhost:8000/health

# Analyze entry
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "오늘 정말 좋은 하루였어요!"}'

# Create entry
curl -X POST http://localhost:8000/api/entries \
  -H "Content-Type: application/json" \
  -d '{
    "text": "오늘 정말 좋은 하루였어요!",
    "emotion": "행복",
    "ai_response": "정말 좋은 하루를 보내셨네요!"
  }'

# Get all entries
curl http://localhost:8000/api/entries

# Delete entry
curl -X DELETE http://localhost:8000/api/entries/1
```

### Using Python Test Script

```bash
# Make sure server is running first
python test_api.py
```

### Using API Documentation

Open in browser:
- Interactive Swagger UI: http://localhost:8000/docs
- Alternative ReDoc: http://localhost:8000/redoc

## Production Deployment

### Option 1: Docker Deployment

1. Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app/ ./app/

# Copy .env from parent (for production, use secrets management)
COPY ../.env .env

# Expose port
EXPOSE 8000

# Run application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

2. Build and run:

```bash
docker build -t ai-diary-backend .
docker run -p 8000:8000 ai-diary-backend
```

### Option 2: Cloud Platform Deployment

#### Heroku

1. Create `Procfile`:

```
web: uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

2. Create `runtime.txt`:

```
python-3.11.0
```

3. Deploy:

```bash
heroku create ai-diary-backend
heroku config:set OPENROUTER_API_KEY=your_key_here
heroku config:set TEXT_MODEL=upstage/solar-pro-3:free
git push heroku main
```

#### Railway

1. Connect GitHub repository
2. Set environment variables in Railway dashboard
3. Railway auto-detects FastAPI and deploys

#### DigitalOcean App Platform

1. Connect GitHub repository
2. Set environment variables
3. Configure build command: `pip install -r requirements.txt`
4. Configure run command: `uvicorn app.main:app --host 0.0.0.0 --port 8080`

### Option 3: VPS Deployment (Ubuntu)

```bash
# 1. Update system
sudo apt update && sudo apt upgrade -y

# 2. Install Python
sudo apt install python3 python3-pip python3-venv -y

# 3. Clone repository
git clone <your-repo-url>
cd <repo>/backend

# 4. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 5. Install dependencies
pip install -r requirements.txt

# 6. Set up environment variables
nano ../.env
# Add OPENROUTER_API_KEY and TEXT_MODEL

# 7. Install and configure Nginx
sudo apt install nginx -y
sudo nano /etc/nginx/sites-available/ai-diary

# Nginx configuration:
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}

# 8. Enable site
sudo ln -s /etc/nginx/sites-available/ai-diary /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# 9. Install and configure systemd service
sudo nano /etc/systemd/system/ai-diary.service

# Service configuration:
[Unit]
Description=AI Empathy Diary Backend
After=network.target

[Service]
User=your-user
WorkingDirectory=/path/to/backend
Environment="PATH=/path/to/backend/venv/bin"
ExecStart=/path/to/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000

[Install]
WantedBy=multi-user.target

# 10. Start service
sudo systemctl daemon-reload
sudo systemctl start ai-diary
sudo systemctl enable ai-diary

# 11. Set up SSL with Let's Encrypt
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

## Environment Variables

Required environment variables:

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENROUTER_API_KEY` | OpenRouter API key | `sk-or-v1-...` |
| `TEXT_MODEL` | LLM model to use | `upstage/solar-pro-3:free` |

Optional:

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | Database connection | `sqlite:///./diary.db` |
| `LOG_LEVEL` | Logging level | `INFO` |
| `CORS_ORIGINS` | Allowed CORS origins | Local development URLs |

## Database Migration (SQLite to PostgreSQL)

For production with multiple instances, migrate to PostgreSQL:

1. Install PostgreSQL adapter:

```bash
pip install psycopg2-binary
```

2. Update `database.py`:

```python
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://user:password@localhost/ai_diary"
)

engine = create_engine(SQLALCHEMY_DATABASE_URL)
```

3. Set environment variable:

```bash
export DATABASE_URL="postgresql://user:password@host:port/database"
```

## Monitoring and Logging

### Application Logs

Logs are written to stdout. In production, configure log aggregation:

```bash
# View logs with systemd
sudo journalctl -u ai-diary -f

# With Docker
docker logs -f container-name
```

### Health Monitoring

Set up health check monitoring:

```bash
# Cron job to check health
*/5 * * * * curl -f http://localhost:8000/health || systemctl restart ai-diary
```

### Performance Monitoring

Consider adding:
- Prometheus metrics
- Sentry for error tracking
- New Relic or Datadog for APM

## Security Checklist

- [ ] API keys stored in environment variables (not in code)
- [ ] HTTPS enabled in production
- [ ] CORS configured for production domains only
- [ ] Rate limiting enabled
- [ ] Input validation on all endpoints
- [ ] SQL injection protection (using SQLAlchemy ORM)
- [ ] Regular dependency updates
- [ ] Database backups configured
- [ ] Firewall configured (only ports 80, 443, 22 open)
- [ ] SSH key authentication only (no password auth)

## Backup and Recovery

### Database Backup (SQLite)

```bash
# Backup
cp diary.db diary.db.backup-$(date +%Y%m%d)

# Automated daily backup
echo "0 2 * * * cp /path/to/diary.db /path/to/backups/diary.db.$(date +\%Y\%m\%d)" | crontab -
```

### Database Backup (PostgreSQL)

```bash
# Backup
pg_dump ai_diary > backup.sql

# Restore
psql ai_diary < backup.sql
```

## Scaling Considerations

For high traffic:

1. **Horizontal Scaling**: Use multiple uvicorn workers
```bash
uvicorn app.main:app --workers 4
```

2. **Load Balancing**: Use Nginx or cloud load balancer

3. **Database**: Migrate to PostgreSQL with connection pooling

4. **Caching**: Add Redis for caching AI responses

5. **CDN**: Use CDN for static assets

6. **Queue**: Add Celery for async AI processing

## Troubleshooting

### Server won't start

```bash
# Check if port is in use
lsof -i :8000

# Kill process on port
kill -9 $(lsof -t -i:8000)
```

### Database errors

```bash
# Delete database and recreate
rm diary.db
# Database will be recreated on next server start
```

### OpenRouter API errors

```bash
# Test API key
curl -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  https://openrouter.ai/api/v1/models

# Check model availability
curl -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  https://openrouter.ai/api/v1/models | grep solar-pro
```

### Module import errors

```bash
# Ensure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt
```

## Performance Optimization

1. **Database Indexing**: Already configured in models
2. **Connection Pooling**: SQLAlchemy handles this
3. **Async Operations**: Using async/await for AI calls
4. **Response Caching**: Consider caching common responses
5. **API Timeout**: Set to 10 seconds, adjust as needed

## Support

For deployment issues:

1. Check logs first
2. Verify environment variables
3. Test API endpoints manually
4. Review API documentation at `/docs`
5. Check OpenRouter API status

## Next Steps

After deployment:

1. Set up monitoring and alerts
2. Configure automated backups
3. Set up CI/CD pipeline
4. Load testing
5. Security audit
6. Performance tuning
