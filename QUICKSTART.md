# Quick Start Guide

## 🚀 Get Running in 5 Minutes

### Step 1: Get OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy it (you'll need it in Step 3)

### Step 2: Run Setup Script

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### Step 3: Configure Backend

1. Open `backend/.env`
2. Replace `your_openai_api_key_here` with your actual key
3. Save the file

### Step 4: Start Backend

```bash
cd backend
# Activate virtual environment:
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate

python -m uvicorn main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Step 5: Start Frontend (New Terminal)

```bash
cd frontend
npm start
```

The app opens automatically at http://localhost:3000

### Step 6: Test It!

1. Enter symptoms in the input box
2. Click "Analyze Symptoms"
3. Review the AI recommendations

---

## 📝 Minimal Example

```python
# Quick test in Python
import requests

response = requests.post(
    "http://localhost:8000/analyze",
    json={
        "symptoms": "I have a headache and fever for 2 days",
        "age": 28
    }
)

print(response.json())
```

---

## 🐛 Common Issues

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `AuthenticationError` | Add valid OpenAI API key to `.env` |
| `Port 8000 in use` | Change `PORT=8001` in `.env` |
| Can't connect to backend | Check backend is running on port 8000 |

---

## 📚 Next Steps

- Check full [README.md](./README.md) for detailed docs
- Run `python backend/example_api_calls.py` for API examples
- Visit http://localhost:8000/docs for API documentation

---

## 💡 API Quick Reference

### POST /analyze
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"symptoms": "fever and cough"}'
```

### GET /health
```bash
curl http://localhost:8000/health
```

### GET /docs
Interactive API docs at http://localhost:8000/docs

---

## ✨ Features

- ✅ Natural language symptom input
- ✅ AI-powered disease identification
- ✅ Safe medicine recommendations
- ✅ Emergency detection
- ✅ Confidence scores
- ✅ Chain-of-thought explanations

---

⚠️ **Remember**: This is informational only. Always consult a doctor!
