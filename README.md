# Enhanced AI Medicine Recommendation System

A comprehensive, production-ready AI-powered medical recommendation system featuring advanced multi-agent coordination, tool calling, self-reflection loops, and continuous learning capabilities.

## 🚀 Key Features

### Core AI Capabilities
- **Multi-Agent Coordination**: LangGraph-based orchestration of 4 specialized AI agents
- **Tool Calling**: Integrated medical database search and drug interaction checking
- **Self-Reflection Loops**: AI critiques its own analysis for quality improvement
- **Feedback Learning**: Continuous system improvement through user corrections
- **RAG Pipeline**: Retrieval-Augmented Generation with FAISS vector database

### Advanced Features
- **Google AI Studio Integration**: Primary LLM with Gemini Pro
- **Emergency Detection**: Real-time identification of critical symptoms
- **Confidence Scoring**: Multi-layered confidence assessment
- **Chain-of-Thought Reasoning**: Transparent AI decision-making process
- **Safety Validation**: Comprehensive medical disclaimers and warnings

### Production Ready
- **Docker Deployment**: Complete containerization with docker-compose
- **CI/CD Pipeline**: GitHub Actions with automated testing and deployment
- **API Documentation**: Interactive Swagger/OpenAPI docs
- **Monitoring**: Health checks and system status endpoints
- **Security**: Input validation and CORS protection

## 🏗️ Architecture

### Multi-Agent System
```
User Input → Symptom Extraction Agent → Disease Reasoning Agent → Medicine Recommendation Agent → Validation Agent → Output
    ↓              ↓                        ↓                        ↓                      ↓
Tool Calls    Medical DB Search      Drug Interactions       Self-Reflection      Feedback Learning
```

### Tech Stack
- **Backend**: FastAPI (Python 3.11) with async support
- **Frontend**: React 18 with modern hooks and responsive design
- **Database**: MongoDB for feedback storage, FAISS for vector search
- **AI/ML**: Google Gemini Pro, Sentence Transformers, LangGraph
- **Deployment**: Docker, docker-compose, Nginx reverse proxy
- **CI/CD**: GitHub Actions with security scanning

## 📋 Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- MongoDB (for feedback storage)
- Google AI Studio API key

## 🛠️ Quick Start

### 1. Clone and Setup
```bash
git clone <repository-url>
cd medicine-recommendation-system
```

### 2. Environment Configuration
```bash
# Backend environment
cp backend/.env.example backend/.env
# Edit backend/.env with your Google AI API key
```

### 3. Docker Deployment (Recommended)
```bash
# Build and start all services
docker-compose up --build

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### 4. Manual Development Setup
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Frontend (new terminal)
cd frontend
npm install
npm start
```

## 🔧 Configuration

### Environment Variables
```bash
# backend/.env
LLM_PROVIDER=google
GOOGLE_API_KEY=your_google_ai_api_key
GOOGLE_MODEL=gemini-pro
MONGODB_URL=mongodb://localhost:27017
CORS_ORIGINS_STR=http://localhost:3000,http://frontend:3000
CRITICAL_SYMPTOMS_STR=chest pain,difficulty breathing,severe headache
```

### Docker Environment
```bash
# .env for docker-compose
GOOGLE_API_KEY=your_api_key_here
```

## 📚 API Endpoints

### Core Endpoints
- `POST /analyze` - Analyze symptoms with enhanced AI pipeline
- `GET /health` - System health check
- `GET /info` - System information and capabilities

### Feedback & Learning
- `POST /feedback` - Submit user corrections for learning
- `GET /feedback/stats` - Get feedback statistics
- `GET /feedback/patterns` - Get learned correction patterns

### Request/Response Examples

#### Symptom Analysis
```bash
curl -X POST "http://localhost:8000/analyze" \
     -H "Content-Type: application/json" \
     -d '{
       "user_input": "I have fever and cough for 3 days",
       "age": 35,
       "gender": "female"
     }'
```

#### Feedback Submission
```bash
curl -X POST "http://localhost:8000/feedback" \
     -H "Content-Type: application/json" \
     -d '{
       "session_id": "session_123",
       "rating": 4,
       "feedback_text": "Good analysis but missed the sore throat symptom",
       "original_symptoms": [{"name": "fever", "severity": "high"}],
       "corrected_symptoms": [{"name": "fever", "severity": "high"}, {"name": "sore throat", "severity": "medium"}]
     }'
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
python -m pytest tests/ -v --cov=. --cov-report=html
```

### Frontend Tests
```bash
cd frontend
npm test
```

### Integration Tests
```bash
# Run all services
docker-compose -f docker-compose.test.yml up --abort-on-container-exit
```

## 🚀 Deployment

### Production Docker Deployment
```bash
# Build for production
docker-compose -f docker-compose.prod.yml up --build -d

# Scale services
docker-compose up -d --scale api=3
```

### Cloud Deployment Options

#### Azure Container Apps
```bash
# Using Azure CLI
az containerapp create \
  --name medicine-recommendation \
  --resource-group your-rg \
  --environment your-env \
  --image your-registry.azurecr.io/medicine-recommendation:latest \
  --target-port 8000 \
  --ingress external \
  --query properties.configuration.ingress.fqdn
```

#### AWS ECS
```bash
# Using AWS CLI
aws ecs create-service \
  --cluster your-cluster \
  --service-name medicine-recommendation \
  --task-definition medicine-recommendation-task \
  --desired-count 2 \
  --launch-type FARGATE
```

#### Google Cloud Run
```bash
# Using gcloud CLI
gcloud run deploy medicine-recommendation \
  --source . \
  --platform managed \
  --port 8000 \
  --allow-unauthenticated \
  --region us-central1
```

## 🔒 Security & Compliance

### Data Protection
- No personal health data stored permanently
- Feedback data anonymized and aggregated
- End-to-end encryption for API communications
- Input validation and sanitization

### Medical Disclaimers
- System provides informational analysis only
- Not a substitute for professional medical advice
- Users must consult healthcare professionals
- Emergency symptoms trigger immediate warnings

### Security Features
- CORS protection
- Input validation
- Rate limiting (configurable)
- API key authentication for production
- Security headers and HTTPS enforcement

## 📊 Monitoring & Analytics

### Health Checks
- `/health` - Basic service availability
- Container health checks
- Database connectivity monitoring

### Metrics (Future Enhancement)
- Response times and throughput
- Error rates and types
- User feedback trends
- Model performance metrics

### Logging
- Structured JSON logging
- Log aggregation with ELK stack
- Error tracking and alerting

## 🔄 CI/CD Pipeline

### GitHub Actions Workflow
- **Build**: Multi-stage Docker builds
- **Test**: Unit and integration tests
- **Security**: Trivy vulnerability scanning
- **Deploy**: Automated deployment to staging/production

### Quality Gates
- Code coverage > 80%
- Security scan pass
- All tests passing
- Performance benchmarks met

## 🤝 Contributing

### Development Workflow
1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Run tests (`npm test && python -m pytest`)
4. Commit changes (`git commit -m 'Add amazing feature'`)
5. Push to branch (`git push origin feature/amazing-feature`)
6. Open Pull Request

### Code Standards
- **Backend**: Black formatting, isort imports, flake8 linting
- **Frontend**: ESLint, Prettier formatting
- **Testing**: pytest for backend, Jest for frontend
- **Documentation**: Comprehensive docstrings and comments

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Important Disclaimers

**MEDICAL DISCLAIMER**: This system is designed for educational and informational purposes only. It is NOT intended to provide medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns. The system may make errors and should not be relied upon for medical decisions.

**AI LIMITATIONS**: While this system uses advanced AI techniques, it has limitations inherent to current AI technology. Results should be verified by medical professionals.

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/your-repo/issues)
- **Documentation**: [API Docs](/docs)
- **Discussions**: [GitHub Discussions](https://github.com/your-repo/discussions)

## 🔄 Future Enhancements

- [ ] Voice input processing
- [ ] Multi-language support
- [ ] Integration with medical APIs
- [ ] Advanced analytics dashboard
- [ ] Mobile application
- [ ] Integration with electronic health records
- [ ] Real-time collaboration features
- ✅ **Chat-Style UI** - Intuitive symptom input interface
- ✅ **Real-Time Analysis** - Immediate results with streaming support
- ✅ **Visual Confidence Meter** - Shows reliability of recommendations
- ✅ **Responsive Design** - Works on desktop, tablet, mobile
- ✅ **Dark Mode Support** - Easy on the eyes

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     React Frontend                      │
│         (Chat UI, Result Display, Visualization)        │
└─────────────────────────────────────────────────────────┘
                          ↓ (HTTP/REST)
┌─────────────────────────────────────────────────────────┐
│                    FastAPI Backend                      │
├─────────────────────────────────────────────────────────┤
│  Agent Orchestrator                                     │
│  ├── Symptom Extraction Agent                          │
│  ├── Disease Reasoning Agent                           │
│  ├── Medicine Recommendation Agent                     │
│  └── Validation Agent                                  │
└─────────────────────────────────────────────────────────┘
              ↓                              ↓
    ┌─────────────────┐        ┌──────────────────────┐
    │  LLM (OpenAI)   │        │  RAG Pipeline        │
    │  GPT-4 Turbo    │        │  (FAISS + Embeddings)│
    └─────────────────┘        └──────────────────────┘
                                         ↓
                            ┌────────────────────────┐
                            │  Vector DB (FAISS)     │
                            │  Medical Knowledge Base│
                            └────────────────────────┘
```

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI
- **LLM**: OpenAI API (GPT-4 Turbo)
- **Vector DB**: FAISS
- **Embeddings**: Sentence Transformers
- **Server**: Uvicorn
- **Language**: Python 3.8+

### Frontend
- **Framework**: React 18
- **HTTP Client**: Axios
- **Styling**: CSS3 + Tailwind CSS
- **Icons**: React Icons
- **Build Tool**: Create React App

### Database
- **Knowledge Base**: JSON (FAISS indexed)
- **Optional**: MongoDB for user history

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- Node.js 16+ and npm
- OpenAI API key
- ~2GB disk space for models

### Quick Setup (Windows)
```bash
# Run the setup script
setup.bat
```

### Quick Setup (Linux/Mac)
```bash
# Make script executable
chmod +x setup.sh

# Run setup
./setup.sh
```

### Manual Setup

#### Backend Setup
```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (see Configuration section)
copy .env.example .env
# Edit .env and add your OpenAI API key
```

#### Frontend Setup
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Create .env file
echo "REACT_APP_API_URL=http://localhost:8000" > .env
```

## ⚙️ Configuration

### Backend Configuration (.env)

```env
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# LLM Configuration
LLM_PROVIDER=openai
OPENAI_MODEL=gpt-4-turbo-preview
TEMPERATURE=0.3  # Lower = more deterministic (good for medical)
MAX_TOKENS=2000

# RAG Configuration
VECTOR_DB_TYPE=faiss
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
FAISS_INDEX_PATH=./data/faiss_index

# Safety Configuration
ENABLE_EMERGENCY_DETECTION=True
CONFIDENCE_THRESHOLD=0.3
```

### Frontend Configuration (.env)

```env
REACT_APP_API_URL=http://localhost:8000
```

## 🚀 Usage

### Starting the System

**Terminal 1 - Backend:**
```bash
cd backend
# Activate virtual environment first
python -m uvicorn main:app --reload
# Server runs on http://localhost:8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
# App opens on http://localhost:3000
```

### Using the Application

1. Open http://localhost:3000 in your browser
2. Describe your symptoms in natural language
3. (Optional) Enter your age and gender
4. Click "Analyze Symptoms"
5. Review the recommendations with AI reasoning

### API Documentation

Interactive API docs available at: **http://localhost:8000/docs**

## 📚 API Documentation

### Main Endpoint: POST /analyze

Analyzes symptoms and returns recommendations.

**Request:**
```json
{
  "symptoms": "I have a headache and fever since 2 days",
  "age": 28,
  "gender": "male"
}
```

**Response:**
```json
{
  "extracted_symptoms": [
    {
      "symptom_name": "headache",
      "severity": "medium",
      "duration": "2 days",
      "normalized_form": "cephalgia"
    }
  ],
  "possible_diseases": [
    {
      "disease_name": "Influenza",
      "confidence_score": 0.85,
      "symptoms_match": ["fever", "headache"],
      "description": "Viral infection...",
      "risk_level": "medium"
    }
  ],
  "recommended_medicines": [
    {
      "medicine_name": "Ibuprofen",
      "dosage": "400mg",
      "frequency": "Every 6 hours",
      "duration": "7 days",
      "side_effects": ["nausea", "stomach upset"],
      "contraindications": ["kidney disease"],
      "otc_status": true,
      "effectiveness_score": 0.85
    }
  ],
  "chain_of_thought": "Step-by-step reasoning...",
  "overall_confidence": 0.82,
  "emergency_flag": false,
  "doctor_recommendation": null,
  "disclaimer": "⚠️ DISCLAIMER: This is an AI-based system..."
}
```

### Other Endpoints

**GET /health** - Health check
```bash
curl http://localhost:8000/health
```

**GET /info** - System information
```bash
curl http://localhost:8000/info
```

**GET /docs** - Interactive API documentation (Swagger UI)

## 📁 Project Structure

```
Medicine Recommendation System/
├── backend/
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── symptom_agent.py      # Extracts symptoms from text
│   │   ├── disease_agent.py       # Identifies diseases using RAG
│   │   ├── medicine_agent.py      # Recommends medicines
│   │   ├── validation_agent.py    # Validates recommendations
│   │   └── orchestrator.py        # Coordinates agent pipeline
│   ├── rag/
│   │   ├── __init__.py
│   │   └── pipeline.py            # RAG pipeline and knowledge base
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py             # Pydantic models
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py            # Configuration management
│   ├── utils/
│   │   ├── __init__.py
│   │   └── safety.py              # Safety checks and utilities
│   ├── data/
│   │   └── medical_knowledge.json # Medical knowledge base
│   ├── main.py                    # FastAPI application
│   ├── requirements.txt           # Python dependencies
│   ├── .env                       # Environment variables
│   └── example_api_calls.py       # Example usage script
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── SymptomInput.js   # Input form component
│   │   │   ├── SymptomInput.css
│   │   │   ├── ResultDisplay.js  # Results component
│   │   │   └── ResultDisplay.css
│   │   ├── services/
│   │   │   └── api.js            # API client
│   │   ├── App.js                # Main app component
│   │   ├── App.css
│   │   ├── index.js
│   │   └── index.css
│   ├── public/
│   │   └── index.html
│   ├── package.json              # Dependencies
│   └── .env                      # Frontend config
├── setup.sh                       # Linux/Mac setup script
├── setup.bat                      # Windows setup script
└── README.md                      # This file
```

## 🔒 Safety Features

### Emergency Detection
- Automatically detects critical symptoms (chest pain, seizures, etc.)
- Directs users to emergency services
- Flags in response with urgent message

### Drug Interaction Checking
- Validates medicine combinations for safety
- Warns about contraindications
- Prevents harmful recommendations

### Confidence Thresholds
- Only recommends when confidence > 30%
- Shows confidence score to user
- Suggests doctor consultation for low confidence

### Medical Disclaimers
- Clear disclaimer on every recommendation
- "Not a medical diagnosis" warnings
- Instructions to consult healthcare professionals

### Data Validation
- Input sanitization
- Length validation (3-1000 characters)
- Safe JSON parsing with error handling

## 💡 Examples

### Example 1: Common Cold

**Input:**
```
"I have a runny nose and sore throat for 2 days"
```

**Output:**
```
Extracted Symptoms:
- Runny nose (severity: low)
- Sore throat (severity: medium)

Possible Diseases:
- Common Cold (85% confidence)
- Allergies (45% confidence)

Recommended Medicines:
- Ibuprofen 400mg every 6 hours for 5 days
- Throat lozenges as needed
```

### Example 2: Emergency Detection

**Input:**
```
"Severe chest pain and difficulty breathing for 30 minutes"
```

**Output:**
```
⚠️ EMERGENCY DETECTED
Please call emergency services immediately or go to the nearest hospital.
```

### Testing API Directly

```bash
# Run example API calls script
python backend/example_api_calls.py
```

## 🐛 Troubleshooting

### Backend Won't Start

**Problem:** `ModuleNotFoundError: No module named 'fastapi'`

**Solution:**
```bash
cd backend
python -m venv venv
# Activate virtual environment
# On Windows: venv\Scripts\activate
# On Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
```

### OpenAI API Error

**Problem:** `AuthenticationError: Invalid API key`

**Solution:**
1. Get API key from https://platform.openai.com/api-keys
2. Add to .env file: `OPENAI_API_KEY=your_key_here`
3. Restart backend

### CORS Errors

**Problem:** `Access to XMLHttpRequest blocked by CORS policy`

**Solution:** Backend CORS is configured for all origins. If still failing:
1. Check that backend is running on port 8000
2. Verify `CORS_ORIGINS=["*"]` in settings.py
3. Check frontend `.env` has correct `REACT_APP_API_URL`

### Port Already in Use

**Problem:** `Address already in use`

**Solution:**
```bash
# Change port in .env
PORT=8001

# Or kill process using port
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac:
lsof -ti:8000 | xargs kill -9
```

### Frontend Won't Load

**Problem:** Blank white page or 404 errors

**Solution:**
1. Check browser console for errors (F12)
2. Ensure backend is running (http://localhost:8000/health)
3. Check `.env` file exists in frontend directory
4. Clear browser cache and hard reload (Ctrl+Shift+R)

## 📖 How the Agent System Works

### 1. Symptom Extraction Agent
```
Input: "I have a headache and fever"
↓
Process: Uses LLM to parse natural language
↓
Output: 
- symptom_name: "headache"
- symptom_name: "elevated temperature"
- severity levels and durations
```

### 2. Disease Reasoning Agent
```
Input: [Headache, Fever]
↓
RAG Process:
  - Embed symptoms using sentence transformers
  - Retrieve similar cases from FAISS index
  - Provide medical context to LLM
↓
Output: [Common Cold (85%), Flu (75%), Migraine (40%)]
```

### 3. Medicine Recommendation Agent
```
Input: Flu (75% confidence)
↓
RAG Process:
  - Search for medicines for Flu
  - Get drug information and interactions
↓
Output: [Oseltamivir, Acetaminophen, etc.]
```

### 4. Validation Agent
```
Input: All recommendations
↓
Checks:
  - Emergency symptoms? → YES → ALERT
  - Drug interactions? → YES → WARNING
  - Confidence > threshold? → VALIDATE
  - Consistency? → CHECK
↓
Output: Safe, validated recommendations
```

## 🔧 Extending the System

### Adding Custom Knowledge

Edit `backend/data/medical_knowledge.json`:

```json
{
  "disease_info": [
    {
      "name": "Your Disease",
      "description": "...",
      "typical_symptoms": ["symptom1", "symptom2"],
      "typical_duration": "...",
      "severity": "..."
    }
  ]
}
```

### Adding Custom Medicine

```json
{
  "medicine_name": "Your Medicine",
  "dosage": "...",
  "side_effects": ["..."],
  "contraindications": ["..."]
}
```

### Local LLM Support

Replace OpenAI with local LLMs:

```python
# In orchestrator.py
from langchain.llms import LlamaCpp
llm = LlamaCpp(model_path="./models/mistral-7b.gguf")
```

## 📞 Support

- **Issues**: Check Troubleshooting section
- **Documentation**: See `/docs` endpoint
- **Examples**: Check `backend/example_api_calls.py`

## ⚠️ DISCLAIMER

**IMPORTANT MEDICAL DISCLAIMER**

This is an **AI-based system** and **NOT** a substitute for professional medical advice, diagnosis, or treatment. 

- Always consult a qualified healthcare professional
- Do not rely solely on this system for medical decisions
- In case of emergency, call emergency services immediately
- Individual medical conditions vary greatly
- Always inform healthcare providers about all medications

By using this system, you agree that you understand these limitations.

## 📄 License

This project is provided as-is for educational and informational purposes.

## 👥 Contributing

Contributions welcome! Please ensure:
- Code follows PEP 8 standards
- All safety features are maintained
- Clear medical disclaimers added
- Testing is comprehensive

---

**Built with ❤️ for better healthcare access through AI**
