# Deployment Guide

Complete guide for deploying the Travel Chatbot to production.

## Pre-Deployment Checklist

### Backend
- [ ] All environment variables set in `.env`
- [ ] OpenAI API key valid and has quota
- [ ] Vector database populated with documents
- [ ] Dependencies installed from `requirements.txt`
- [ ] Python 3.9+ runtime available
- [ ] Sufficient disk space for sessions
- [ ] Port 5001 available (or configured alternative)

### Frontend
- [ ] Dependencies installed from `package.json`
- [ ] API URL configured correctly
- [ ] Build completes without errors
- [ ] Node.js 18+ runtime available
- [ ] Static hosting configured

### Security
- [ ] Strong SECRET_KEY set (not default)
- [ ] CORS origins limited to production domains
- [ ] API keys not committed to version control
- [ ] HTTPS certificates obtained
- [ ] Rate limiting configured
- [ ] Authentication system ready

## Development Deployment

### Using the Scripts

```bash
# One-time setup
./setup.sh

# Start both servers
./run.sh
```

### Manual Start

**Backend:**
```bash
cd backend
source venv/bin/activate
python app.py
```

**Frontend:**
```bash
cd frontend
npm start
```

## Production Deployment

### Option 1: Traditional Server (VPS)

#### Backend Setup

1. **Install system dependencies:**
```bash
sudo apt update
sudo apt install python3.9 python3-pip python3-venv nginx
```

2. **Set up application:**
```bash
cd /var/www/travel-chatbot
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

3. **Configure Gunicorn:**
```bash
# /etc/systemd/system/travel-chatbot.service
[Unit]
Description=Travel Chatbot Backend
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/travel-chatbot/backend
Environment="PATH=/var/www/travel-chatbot/backend/venv/bin"
EnvironmentFile=/var/www/travel-chatbot/backend/.env
ExecStart=/var/www/travel-chatbot/backend/venv/bin/gunicorn -w 4 -b 127.0.0.1:5001 app:app

[Install]
WantedBy=multi-user.target
```

4. **Start service:**
```bash
sudo systemctl enable travel-chatbot
sudo systemctl start travel-chatbot
```

#### Frontend Setup

1. **Build for production:**
```bash
cd frontend
npm run build
```

2. **Configure Nginx:**
```nginx
# /etc/nginx/sites-available/travel-chatbot
server {
    listen 80;
    server_name your-domain.com;

    # Frontend
    location / {
        root /var/www/travel-chatbot/frontend/dist/travel-chatbot;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /api {
        proxy_pass http://127.0.0.1:5001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

3. **Enable site:**
```bash
sudo ln -s /etc/nginx/sites-available/travel-chatbot /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

4. **Setup SSL:**
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### Option 2: Docker Deployment

#### Backend Dockerfile

```dockerfile
# backend/Dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5001

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5001", "app:app"]
```

#### Frontend Dockerfile

```dockerfile
# frontend/Dockerfile
FROM node:18 AS build

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

FROM nginx:alpine

COPY --from=build /app/dist/travel-chatbot /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
```

#### Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "5001:5001"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - CHROMA_DB_PATH=/app/data/chroma_db
    volumes:
      - ./backend/data:/app/data
      - session-data:/tmp/flask_session
    restart: unless-stopped

  frontend:
    build: ./frontend
    ports:
      - "80:80"
    depends_on:
      - backend
    restart: unless-stopped

volumes:
  session-data:
```

#### Deploy with Docker

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Option 3: Cloud Platform (AWS/GCP/Azure)

#### AWS Example (Elastic Beanstalk)

1. **Prepare application:**
```bash
cd backend
eb init -p python-3.9 travel-chatbot
eb create production-env
```

2. **Configure environment:**
```bash
eb setenv OPENAI_API_KEY=your-key-here
eb setenv CHROMA_DB_PATH=/var/app/data/chroma_db
```

3. **Deploy:**
```bash
eb deploy
```

#### Frontend (S3 + CloudFront)

1. **Build:**
```bash
cd frontend
npm run build
```

2. **Upload to S3:**
```bash
aws s3 sync dist/travel-chatbot s3://your-bucket-name
```

3. **Configure CloudFront** for CDN delivery

## Environment Variables

### Backend Production

```env
# Required
OPENAI_API_KEY=sk-...
SECRET_KEY=generate-a-strong-random-key-here

# Paths
CHROMA_DB_PATH=/var/app/data/chroma_db

# OpenAI Settings
OPENAI_MODEL=gpt-4
OPENAI_TEMPERATURE=0.7
OPENAI_MAX_TOKENS=1000

# Search Configuration
SEARCH_TYPE=hybrid
TOP_K_RESULTS=5
SEMANTIC_WEIGHT=0.7
KEYWORD_WEIGHT=0.3

# Chat Configuration
CONVERSATION_MEMORY_SIZE=10
MAX_CONTEXT_MESSAGES=10

# Flask Configuration
FLASK_ENV=production
SESSION_TYPE=redis  # Recommended for production
REDIS_URL=redis://localhost:6379/0
```

### Frontend Production

Update `src/app/services/chat.service.ts`:
```typescript
private apiUrl = 'https://api.your-domain.com/api/chat';
```

Or use environment files (Angular environments).

## Monitoring & Maintenance

### Backend Health Monitoring

```bash
# Check backend status
curl http://localhost:5001/health

# Monitor logs
tail -f /var/log/travel-chatbot/app.log

# Check system resources
htop
df -h
```

### Application Monitoring

Recommended tools:
- **APM**: New Relic, DataDog, or Application Insights
- **Logging**: ELK Stack or Splunk
- **Error Tracking**: Sentry
- **Uptime**: UptimeRobot or Pingdom

### Log Rotation

```bash
# /etc/logrotate.d/travel-chatbot
/var/log/travel-chatbot/*.log {
    daily
    rotate 14
    compress
    delaycompress
    notifempty
    create 0640 www-data www-data
    sharedscripts
    postrotate
        systemctl reload travel-chatbot
    endscript
}
```

## Backup Strategy

### Vector Database
```bash
# Backup Chroma DB
tar -czf chroma_backup_$(date +%Y%m%d).tar.gz /var/app/data/chroma_db

# Upload to S3
aws s3 cp chroma_backup_*.tar.gz s3://your-backup-bucket/
```

### Session Data (if using Redis)
```bash
# Redis backup
redis-cli BGSAVE

# Copy RDB file
cp /var/lib/redis/dump.rdb /backup/redis_$(date +%Y%m%d).rdb
```

### Configuration
```bash
# Backup .env and configs
tar -czf config_backup_$(date +%Y%m%d).tar.gz /var/www/travel-chatbot/backend/.env
```

## Performance Tuning

### Backend

**Gunicorn Workers:**
```bash
# Formula: (2 x $num_cores) + 1
gunicorn -w 9 -b 0.0.0.0:5001 app:app
```

**Caching:**
```python
# Add Redis caching for frequent queries
from flask_caching import Cache

cache = Cache(app, config={
    'CACHE_TYPE': 'redis',
    'CACHE_REDIS_URL': 'redis://localhost:6379/1'
})
```

### Frontend

**Build Optimization:**
```bash
# Production build with optimization
ng build --configuration production --optimization
```

**CDN for Assets:**
- Use CloudFront, Cloudflare, or similar
- Enable gzip compression
- Set proper cache headers

### Database

**Chroma DB Optimization:**
- Use SSD storage
- Increase memory allocation
- Consider sharding for large datasets

## Security Hardening

### Backend

1. **Use environment variables** (never hardcode secrets)
2. **Enable HTTPS** (required for production)
3. **Set secure session cookies:**
```python
app.config['SESSION_COOKIE_SECURE'] = True
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
```

4. **Implement rate limiting:**
```python
from flask_limiter import Limiter

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["100 per hour"]
)
```

5. **Add authentication:**
```python
# JWT, OAuth2, or similar
# See authentication section in main README
```

### Frontend

1. **Content Security Policy:**
```nginx
add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline';";
```

2. **Enable CORS properly:**
```python
CORS(app, origins=['https://your-domain.com'])
```

3. **Sanitize all user input** (already done with markdown service)

### Infrastructure

1. **Firewall rules:**
```bash
sudo ufw allow 22    # SSH
sudo ufw allow 80    # HTTP
sudo ufw allow 443   # HTTPS
sudo ufw enable
```

2. **Regular updates:**
```bash
sudo apt update && sudo apt upgrade -y
```

3. **Fail2ban** for brute force protection

## Scaling Strategies

### Horizontal Scaling

**Load Balancer Configuration:**
```nginx
upstream backend {
    server backend1.internal:5001;
    server backend2.internal:5001;
    server backend3.internal:5001;
}

server {
    location /api {
        proxy_pass http://backend;
    }
}
```

### Session Store

**Switch to Redis:**
```python
app.config['SESSION_TYPE'] = 'redis'
app.config['SESSION_REDIS'] = redis.from_url('redis://localhost:6379')
```

### Caching Strategy

1. **Query Results**: Cache vector DB searches
2. **Embeddings**: Cache frequently used embeddings
3. **Static Content**: Use CDN

## Rollback Procedure

If deployment fails:

1. **Stop new version:**
```bash
sudo systemctl stop travel-chatbot
```

2. **Restore previous version:**
```bash
cd /var/www/travel-chatbot
git checkout previous-tag
```

3. **Restart services:**
```bash
sudo systemctl start travel-chatbot
sudo systemctl reload nginx
```

4. **Verify:**
```bash
curl http://localhost:5001/health
```

## Testing in Production

### Smoke Tests

```bash
# Backend health
curl https://api.your-domain.com/health

# Frontend loads
curl https://your-domain.com

# Chat endpoint
curl -X POST https://api.your-domain.com/api/chat/message \
  -H "Content-Type: application/json" \
  -d '{"message": "test"}'
```

### Load Testing

```bash
# Install Apache Bench
sudo apt install apache2-utils

# Test backend
ab -n 1000 -c 10 https://api.your-domain.com/health
```

## Cost Optimization

### OpenAI API
- Monitor token usage
- Set spending limits
- Use cheaper models for non-critical paths
- Cache responses when possible

### Infrastructure
- Right-size servers
- Use spot instances (AWS)
- Scale down during off-hours
- Optimize storage

## Troubleshooting Production

### High Memory Usage
```bash
# Check processes
ps aux | sort -nrk 4 | head

# Reduce Gunicorn workers if needed
```

### Slow Responses
```bash
# Check backend logs
journalctl -u travel-chatbot -f

# Monitor OpenAI API latency
# Check Chroma DB performance
```

### Session Issues
```bash
# Clear session data
rm -rf /tmp/flask_session/*

# Or for Redis
redis-cli FLUSHDB
```

---

**Deployment Version**: 1.0  
**Last Updated**: 2024  
**Contact**: DevOps Team
