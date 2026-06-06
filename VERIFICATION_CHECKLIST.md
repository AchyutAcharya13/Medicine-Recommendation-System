# ✅ System Verification Checklist

Use this checklist to verify that all components are properly installed and functioning.

---

## 📋 Pre-Setup Verification

- [ ] Python 3.8+ installed
  ```bash
  python --version  # Should show 3.8 or higher
  ```

- [ ] Node.js 14+ installed
  ```bash
  node --version    # Should show v14 or higher
  npm --version     # Should show 6 or higher
  ```

- [ ] OpenAI API key obtained
  - Visit: https://platform.openai.com/api-keys
  - Copy your API key

---

## 🚀 Setup Verification

### Windows
- [ ] Run `setup.bat`
  ```bash
  setup.bat
  ```
- [ ] Check backend venv created: `backend\venv\Scripts\activate`
- [ ] Check frontend node_modules created: `frontend\node_modules`

### Linux/Mac
- [ ] Run `setup.sh`
  ```bash
  chmod +x setup.sh
  ./setup.sh
  ```
- [ ] Check backend venv created: `backend/venv/bin/activate`
- [ ] Check frontend node_modules created: `frontend/node_modules`

---

## 🔧 Configuration Verification

### Backend Configuration
- [ ] Backend `.env` file created from template
- [ ] `OPENAI_API_KEY` set in backend `.env`
- [ ] `PORT` set to `8000` (or your choice)
- [ ] `OPENAI_MODEL` set to `gpt-4-turbo-preview`

Verify:
```bash
cd backend
cat .env  # (On Linux/Mac)
type .env # (On Windows)
```

### Frontend Configuration
- [ ] Frontend `.env` file created from template
- [ ] `REACT_APP_API_URL` set to `http://localhost:8000`

Verify:
```bash
cd frontend
cat .env  # (On Linux/Mac)
type .env # (On Windows)
```

---

## 📦 Dependency Verification

### Backend Dependencies
```bash
cd backend
pip list | grep -E "fastapi|openai|faiss|sentence-transformers|pydantic"
```

Should show:
- [ ] fastapi (0.104+)
- [ ] uvicorn (0.24+)
- [ ] openai (1.0+)
- [ ] langchain
- [ ] faiss-cpu (1.7+)
- [ ] sentence-transformers (2.2+)
- [ ] pydantic (2.5+)

### Frontend Dependencies
```bash
cd frontend
npm list react axios
```

Should show:
- [ ] react (18.2.0)
- [ ] axios (1.6.0+)
- [ ] react-icons

---

## 🌐 Backend Verification

### Start Backend
```bash
cd backend
python -m uvicorn main:app --reload
```

Check these should appear:
- [ ] "Uvicorn running on http://127.0.0.1:8000"
- [ ] "Application startup complete"

### Health Check
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "healthy"}
```

### API Documentation
- [ ] Visit http://localhost:8000/docs
- [ ] Should see Swagger UI with all endpoints
- [ ] POST /analyze endpoint visible
- [ ] GET /health endpoint visible
- [ ] GET /info endpoint visible

---

## ⚛️ Frontend Verification

### Start Frontend
```bash
cd frontend
npm start
```

Check these should appear:
- [ ] "webpack compiled with warnings"
- [ ] Browser should auto-open http://localhost:3000
- [ ] React app loads

### Frontend Checks
- [ ] Page title shows "Medicine Recommendation System"
- [ ] Header displays correctly
- [ ] Status shows "Backend connected" (green)
- [ ] Input form visible with textarea
- [ ] "Analyze Symptoms" button visible
- [ ] "Clear" button visible

---

## 🧪 Basic Functionality Test

### Test 1: Simple Symptom Analysis
1. Go to http://localhost:3000
2. Enter symptoms: "fever and cough"
3. Click "Analyze Symptoms"
4. Check results appear:
   - [ ] Extracted symptoms displayed
   - [ ] Possible diseases shown
   - [ ] Medicines recommended
   - [ ] Confidence scores visible
   - [ ] Chain-of-thought visible

### Test 2: API Direct Test
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"symptoms": "headache and body ache"}'
```

Expected response should contain:
- [ ] `extracted_symptoms`
- [ ] `possible_diseases`
- [ ] `recommended_medicines`
- [ ] `overall_confidence`
- [ ] `chain_of_thought`

### Test 3: Example Script
```bash
python backend/example_api_calls.py
```

Should show:
- [ ] Health check passed
- [ ] System info retrieved
- [ ] 10 test scenarios executed
- [ ] All responses received successfully

---

## 🔐 Safety Features Verification

### Test Emergency Detection
Symptoms to trigger emergency:
```json
{"symptoms": "chest pain and difficulty breathing"}
```

Should show:
- [ ] `emergency_flag` is `true`
- [ ] Warning message appears
- [ ] Message directs to emergency services

### Test Drug Interaction
Verify multiple medicines don't conflict:
- [ ] Validation agent checks interactions
- [ ] Safety warnings displayed when needed
- [ ] Safe combinations recommended

### Test Low Confidence
Unusual/ambiguous symptoms:
```json
{"symptoms": "something feels weird"}
```

Should show:
- [ ] Lower confidence score
- [ ] Warning about uncertainty
- [ ] Recommendation to see doctor

---

## 📁 File Structure Verification

Verify all core files exist:

### Backend Files
```
backend/
├── main.py ✓
├── requirements.txt ✓
├── .env ✓
├── example_api_calls.py ✓
├── agents/
│   ├── orchestrator.py ✓
│   ├── symptom_agent.py ✓
│   ├── disease_agent.py ✓
│   ├── medicine_agent.py ✓
│   └── validation_agent.py ✓
├── rag/
│   └── pipeline.py ✓
├── models/
│   └── schemas.py ✓
├── config/
│   └── settings.py ✓
├── utils/
│   └── safety.py ✓
└── data/
    └── medical_knowledge.json ✓
```

Verification commands:
```bash
ls -la backend/*.py
ls -la backend/agents/
ls -la backend/rag/
ls -la backend/models/
```

### Frontend Files
```
frontend/
├── package.json ✓
├── .env ✓
├── public/
│   └── index.html ✓
└── src/
    ├── App.js ✓
    ├── index.js ✓
    ├── components/
    │   ├── SymptomInput.js ✓
    │   └── ResultDisplay.js ✓
    └── services/
        └── api.js ✓
```

Verification commands:
```bash
ls -la frontend/src/
ls -la frontend/src/components/
ls -la frontend/src/services/
```

### Documentation Files
```
├── README.md ✓
├── QUICKSTART.md ✓
├── API_EXAMPLES.md ✓
├── DEPLOYMENT.md ✓
├── ARCHITECTURE.md ✓
├── BUILD_SUMMARY.md ✓
├── INDEX.md ✓
└── VERIFICATION_CHECKLIST.md ✓
```

---

## 🌍 Browser Verification

### Chrome/Firefox/Edge
- [ ] Navigate to http://localhost:3000
- [ ] Page loads without errors
- [ ] No console errors (F12 → Console)
- [ ] All CSS loads correctly
- [ ] Responsive on mobile (F12 → Toggle device toolbar)

### Mobile View Test
- [ ] F12 → Toggle device toolbar
- [ ] Test iPhone SE size: 375×667
- [ ] Test iPad size: 768×1024
- [ ] All elements responsive
- [ ] Buttons clickable on mobile

---

## 🔗 Endpoint Verification

### GET /health
```bash
curl http://localhost:8000/health
```
Response:
```json
{"status": "healthy"}
```

### GET /info
```bash
curl http://localhost:8000/info
```
Response should include:
- [ ] app_name
- [ ] version
- [ ] status
- [ ] available_endpoints

### POST /analyze
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"symptoms": "test"}'
```
Response should include:
- [ ] extracted_symptoms
- [ ] possible_diseases
- [ ] recommended_medicines
- [ ] overall_confidence
- [ ] chain_of_thought

### GET /docs
- [ ] Visit http://localhost:8000/docs
- [ ] Swagger UI loads
- [ ] All endpoints documented
- [ ] Try-it-out feature works

---

## ⚙️ Performance Verification

### Response Time Test
```bash
time python backend/example_api_calls.py
```

Expected:
- [ ] First request: <10 seconds
- [ ] Subsequent requests: <5 seconds
- [ ] No timeouts

### Load Test (Optional)
```bash
# Install: pip install locust
locust -f backend/load_test.py --host=http://localhost:8000
```

Expected:
- [ ] Handles 10+ concurrent requests
- [ ] <1% error rate

---

## 🐛 Debugging Verification

### Check Backend Logs
- [ ] Look for error messages
- [ ] Check for deprecation warnings
- [ ] Verify LLM calls successful

### Check Frontend Console
- [ ] F12 → Console tab
- [ ] No red error messages
- [ ] API calls logged
- [ ] Network requests successful (Network tab)

### Check Network Traffic
F12 → Network tab:
- [ ] POST /analyze shows 200 status
- [ ] Response contains data
- [ ] No CORS errors

---

## ✨ Advanced Verification

### Test with Complex Input
```json
{
  "symptoms": "persistent cough with mucus, fever 101F, body aches, fatigue for 3 days",
  "age": 35,
  "gender": "female"
}
```

Expected:
- [ ] Multiple symptoms extracted
- [ ] Multiple diseases identified
- [ ] Appropriate confidence scores
- [ ] Relevant medicines recommended

### Test with Medical Terms
```json
{"symptoms": "severe rhinitis with productive cough"}
```

Expected:
- [ ] Medical terms recognized
- [ ] Proper normalization applied
- [ ] Accurate results returned

### Test Multiple Sessions
- [ ] Run 5 different analyses
- [ ] Each produces different results
- [ ] No memory leaks
- [ ] Backend remains stable

---

## 📊 Data Verification

### Check Medical Knowledge Base
```bash
python -c "import json; kb = json.load(open('backend/data/medical_knowledge.json')); print(f'Diseases: {len(kb.get(\"diseases\", {}))}'); print(f'Symptoms: {len(kb.get(\"symptoms\", {}))}'); print(f'Medicines: {len(kb.get(\"medicines\", {}))}')"
```

Should show:
- [ ] 10+ diseases loaded
- [ ] 50+ symptoms loaded
- [ ] 20+ medicines loaded

### Check Drug Interactions
```bash
python -c "import json; kb = json.load(open('backend/data/medical_knowledge.json')); print(f'Interactions: {len(kb.get(\"drug_interactions\", {}))}')"
```

Should show:
- [ ] 10+ drug interactions defined

---

## 🚀 Deployment Readiness

### Pre-Deployment Checklist
- [ ] All tests pass
- [ ] No error messages
- [ ] API responds correctly
- [ ] Frontend displays properly
- [ ] Documentation complete
- [ ] .env files properly configured
- [ ] No hardcoded secrets in code
- [ ] CORS configured correctly

### Docker Verification (if using)
```bash
docker --version
docker-compose --version
```

Should show:
- [ ] Docker installed
- [ ] Docker Compose installed

---

## 📝 Troubleshooting Verification

If something fails, use this section:

### Backend Won't Start
- [ ] Python version correct: `python --version`
- [ ] Virtual environment activated
- [ ] Dependencies installed: `pip list | grep fastapi`
- [ ] Port 8000 available: `netstat -ano | findstr :8000` (Windows)
- [ ] OpenAI API key valid

### Frontend Won't Load
- [ ] Node.js installed: `node --version`
- [ ] Dependencies installed: `npm list react`
- [ ] .env file exists: `ls frontend/.env`
- [ ] Backend running: `curl http://localhost:8000/health`
- [ ] Port 3000 available

### API Returns Errors
- [ ] OpenAI API key valid
- [ ] API key has sufficient credits
- [ ] Internet connection working
- [ ] Check backend logs for errors
- [ ] Verify request format with API_EXAMPLES.md

---

## ✅ Final Sign-Off

- [ ] All checklist items completed
- [ ] System responds to requests
- [ ] Frontend displays results
- [ ] No error messages
- [ ] Documentation accessible
- [ ] Ready for use/deployment

---

## 🎉 Verification Complete!

Once all items are checked:

1. **For Local Development**: You're ready to develop!
2. **For Production**: See [DEPLOYMENT.md](./DEPLOYMENT.md)
3. **For More Help**: See [README.md](./README.md)
4. **For Quick Start**: See [QUICKSTART.md](./QUICKSTART.md)

---

**Date Verified**: _______________

**By**: _______________

**Notes**: 

```
[Add any notes or issues encountered]
```

---

If you encounter any issues, refer to [README.md](./README.md#troubleshooting) for troubleshooting steps.
