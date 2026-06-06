# Deployment Guide

## 📦 Deployment Options

### Option 1: Heroku Deployment (Simple)

#### Prerequisites
- Heroku account
- Heroku CLI installed
- Git repository initialized

#### Steps

1. **Create Heroku Apps**
   ```bash
   heroku create your-app-backend
   heroku create your-app-frontend
   ```

2. **Configure Backend Environment**
   ```bash
   heroku config:set OPENAI_API_KEY=your_key_here -a your-app-backend
   heroku config:set PYTHON_RUNTIME=python-3.11
   ```

3. **Create Procfile** (backend/Procfile)
   ```
   web: gunicorn -w 4 -b 0.0.0.0:$PORT main:app
   ```

4. **Deploy Backend**
   ```bash
   cd backend
   git push heroku main
   ```

5. **Update Frontend .env**
   ```
   REACT_APP_API_URL=https://your-app-backend.herokuapp.com
   ```

6. **Deploy Frontend**
   ```bash
   cd frontend
   npm run build
   # Deploy to Vercel or Netlify
   ```

---

### Option 2: Docker Deployment

#### Create Dockerfile (Backend)

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### Build and Run

```bash
# Build image
docker build -t medicine-rec-backend .

# Run container
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=your_key \
  medicine-rec-backend
```

#### Docker Compose

```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - TEMPERATURE=0.3
    volumes:
      - ./backend/data:/app/data

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - REACT_APP_API_URL=http://backend:8000
    depends_on:
      - backend
```

Run: `docker-compose up`

---

### Option 3: AWS Deployment

#### Using AWS Elastic Beanstalk

1. **Install EB CLI**
   ```bash
   pip install awsebcli
   ```

2. **Initialize EB Application**
   ```bash
   cd backend
   eb init -p python-3.11 medicine-recommendation
   eb create medicine-rec-env
   ```

3. **Configure Environment Variables**
   ```bash
   eb setenv OPENAI_API_KEY=your_key
   ```

4. **Deploy**
   ```bash
   eb deploy
   ```

5. **Get Endpoint**
   ```bash
   eb open
   ```

#### Using AWS Lambda + API Gateway

See: https://docs.aws.amazon.com/lambda/latest/dg/python-handler.html

---

### Option 4: Google Cloud Deployment

#### Using Cloud Run

1. **Build Docker Image**
   ```bash
   docker build -t gcr.io/your-project/medicine-rec-backend .
   ```

2. **Push to Container Registry**
   ```bash
   docker push gcr.io/your-project/medicine-rec-backend
   ```

3. **Deploy to Cloud Run**
   ```bash
   gcloud run deploy medicine-rec-backend \
     --image gcr.io/your-project/medicine-rec-backend \
     --platform managed \
     --set-env-vars OPENAI_API_KEY=your_key
   ```

---

### Option 5: Azure Deployment

#### Using Azure App Service

1. **Create App Service Plan**
   ```bash
   az appservice plan create \
     --name medicine-rec-plan \
     --resource-group myResourceGroup \
     --sku B1 --is-linux
   ```

2. **Create Web App**
   ```bash
   az webapp create \
     --resource-group myResourceGroup \
     --plan medicine-rec-plan \
     --name medicine-rec-backend \
     --runtime "PYTHON:3.11"
   ```

3. **Deploy Code**
   ```bash
   az webapp up \
     --name medicine-rec-backend \
     --location eastus
   ```

---

### Option 6: DigitalOcean App Platform

1. Link GitHub repository
2. Select Python (backend) and Node.js (frontend)
3. Set environment variables
4. Deploy

---

## Production Checklist

- [ ] OpenAI API key secured in environment variables
- [ ] CORS properly configured for your domain
- [ ] SSL/HTTPS enabled
- [ ] Error logging set up
- [ ] Rate limiting implemented
- [ ] Database backups configured
- [ ] Monitoring and alerts set up
- [ ] Load balancing if needed
- [ ] CDN for static assets
- [ ] Security headers added

---

## Security Considerations

### 1. API Key Protection
```python
# Don't expose API key in logs
import logging
logging.getLogger("openai").setLevel(logging.WARNING)
```

### 2. Rate Limiting
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/analyze")
@limiter.limit("10/minute")
async def analyze_symptoms(request):
    # ...
```

### 3. HTTPS/SSL
```python
# Configure HTTPS in deployment
app = FastAPI()
```

### 4. Input Validation
Already implemented in models with Pydantic

### 5. CORS Security
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Specific domain
    allow_credentials=True,
)
```

---

## Performance Optimization

### 1. Caching
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_knowledge_base():
    return MedicalKnowledgeBase(...)
```

### 2. Connection Pooling
```python
from openai import OpenAI

client = OpenAI(
    api_key=settings.OPENAI_API_KEY,
    timeout=30.0,
)
```

### 3. Async Processing
```python
import asyncio

@app.post("/analyze")
async def analyze_symptoms(request: AgentAnalysisRequest):
    result = await asyncio.create_task(
        orchestrator.analyze_symptoms(request.symptoms)
    )
    return result
```

---

## Monitoring & Logging

### Set Up Logging
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

### Health Checks
```bash
# Periodically check
curl https://your-api.com/health
```

### Error Tracking (Sentry)
```python
import sentry_sdk

sentry_sdk.init(
    "https://your-sentry-dsn@sentry.io/projectid",
    traces_sample_rate=1.0
)
```

---

## Database Backup

### MongoDB Atlas (Recommended)
- Automatic daily backups
- Point-in-time recovery
- Global distribution

### Local MongoDB Backup
```bash
mongodump --uri "mongodb://localhost:27017" \
  --out ./backup
```

---

## Scaling Strategy

1. **Vertical**: Increase server resources
2. **Horizontal**: Load balance multiple instances
3. **Database**: Use read replicas
4. **Caching**: Redis for frequent queries
5. **CDN**: CloudFlare for static content

---

## Cost Optimization

- Use cheaper LLM models for less critical tasks
- Implement caching to reduce API calls
- Use spot instances for non-critical services
- Monitor API usage regularly

---

## Troubleshooting Deployment

### 502 Bad Gateway
- Check application logs
- Verify port binding
- Check memory usage

### High Latency
- Check LLM API latency
- Implement caching
- Add more workers

### Out of Memory
- Reduce worker processes
- Optimize database queries
- Use streaming for large responses

---

For detailed deployment instructions, see specific platform documentation.
