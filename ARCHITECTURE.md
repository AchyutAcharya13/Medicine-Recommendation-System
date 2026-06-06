# System Design & Architecture

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      User Interface                         │
│              (React.js Chat-based Frontend)                 │
└────────────────────┬────────────────────────────────────────┘
                     │ HTTP/REST (JSON)
                     ↓
┌─────────────────────────────────────────────────────────────┐
│                   FastAPI Backend Server                    │
├─────────────────────────────────────────────────────────────┤
│                  Routes & API Layer                         │
│  ├── POST /analyze                                          │
│  ├── GET /health                                            │
│  └── GET /info                                              │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        ↓                         ↓
   ┌─────────────┐          ┌─────────────┐
   │   LLM API   │          │  Agent      │
   │  (OpenAI)   │          │ Orchestrator│
   └─────────────┘          │             │
                            └──────┬──────┘
                                   │
        ┌──────────┬───────────────┼───────────────┬──────────┐
        ↓          ↓               ↓               ↓          ↓
   ┌─────────┐ ┌────────┐   ┌──────────┐   ┌───────────┐ ┌──────────┐
   │Symptom  │ │Disease │   │ Medicine │   │Validation │ │RAG Pipeline
   │Extraction│ │Reasoning│   │Recommend │   │   Agent   │ │          │
   │ Agent   │ │ Agent  │   │  Agent   │   │           │ │FAISS Index
   └─────────┘ └────────┘   └──────────┘   └───────────┘ └────┬─────┘
        │          │               │              │            │
        └──────────┴───────────────┴──────────────┘            │
                   │                                            │
                   ↓                                            │
         ┌──────────────────────┐                              │
         │  Safety & Validation │                              │
         │  - Drug Interactions │                              │
         │  - Emergency Check   │                              │
         │  - Confidence Check  │                              │
         └──────────────────────┘                              │
                   │                                            │
                   ↓                                            │
         ┌──────────────────────┐                              │
         │   JSON Response      │                              │
         │  - Symptoms          │                              │
         │  - Diseases          │                              │
         │  - Medicines         │                              │
         │  - Confidence        │                              │
         │  - Chain-of-Thought  │                              │
         └──────────────────────┘                              ↓
                                                    ┌────────────────────┐
                                                    │ Vector Database    │
                                                    │ Medical Knowledge  │
                                                    │ Base (JSON)        │
                                                    └────────────────────┘
```

---

## 📊 Data Flow Diagram

```
User Input (Symptoms)
        ↓
   ┌────────────────────────────────────────┐
   │ 1. INPUT VALIDATION                    │
   │  - Check length (3-1000 chars)         │
   │  - Sanitize input                      │
   │  - Validate format                     │
   └────────────────────────────────────────┘
        ↓ (Valid)
   ┌────────────────────────────────────────┐
   │ 2. SYMPTOM EXTRACTION                  │
   │  - LLM parses natural language         │
   │  - Normalizes symptom names            │
   │  - Extracts severity & duration        │
   │  Output: [Symptom, Symptom, ...]       │
   └────────────────────────────────────────┘
        ↓
   ┌────────────────────────────────────────┐
   │ 3. RAG RETRIEVAL                       │
   │  - Embed symptoms (Sentence Transform) │
   │  - Search FAISS index                  │
   │  - Retrieve relevant medical info      │
   └────────────────────────────────────────┘
        ↓
   ┌────────────────────────────────────────┐
   │ 4. DISEASE REASONING                   │
   │  - LLM analyzes symptoms + context     │
   │  - Identifies possible diseases        │
   │  - Assigns confidence scores           │
   │  Output: [Disease, Disease, ...]       │
   └────────────────────────────────────────┘
        ↓
   ┌────────────────────────────────────────┐
   │ 5. MEDICINE RECOMMENDATION             │
   │  - LLM recommends medicines for        │
   │    identified diseases                 │
   │  - Includes dosage & frequency         │
   │  Output: [Medicine, Medicine, ...]     │
   └────────────────────────────────────────┘
        ↓
   ┌────────────────────────────────────────┐
   │ 6. VALIDATION & SAFETY CHECK           │
   │  - Check drug interactions             │
   │  - Detect emergency symptoms           │
   │  - Validate recommendations            │
   │  - Cross-check consistency             │
   └────────────────────────────────────────┘
        ↓
   ┌────────────────────────────────────────┐
   │ 7. RESPONSE GENERATION                 │
   │  - Compile all findings                │
   │  - Generate chain-of-thought           │
   │  - Add disclaimers & warnings          │
   └────────────────────────────────────────┘
        ↓
   JSON Response sent to Frontend
```

---

## 🔄 Agent Orchestration Flow

```
┌─────────────────────────────────────────────────────────┐
│           Agent Orchestrator (Main Controller)          │
└────┬────────────────────────────────────────────────────┘
     │
     │  analyze_symptoms(user_input)
     ↓
┌──────────────────────────────────────────────────────────┐
│ Step 1: Input Validation Agent                          │
│  - validate_user_input()                                │
│  - Returns: (is_valid, error_message)                  │
└────┬─────────────────────────────────────────────────────┘
     │
     ↓
┌──────────────────────────────────────────────────────────┐
│ Step 2: Symptom Extraction Agent                        │
│  - extract_symptoms(user_input)                        │
│  - validate_symptoms()                                 │
│  - Returns: (extracted_symptoms, reasoning_log)        │
└────┬─────────────────────────────────────────────────────┘
     │
     ↓
┌──────────────────────────────────────────────────────────┐
│ Step 3: Disease Reasoning Agent                         │
│  - reason_diseases(extracted_symptoms)                 │
│  - Uses RAG for knowledge retrieval                    │
│  - Returns: (possible_diseases, reasoning_log)         │
└────┬─────────────────────────────────────────────────────┘
     │
     ↓
┌──────────────────────────────────────────────────────────┐
│ Step 4: Medicine Recommendation Agent                   │
│  - recommend_medicines(possible_diseases)              │
│  - Uses RAG for medicine information                   │
│  - Returns: (recommended_medicines, reasoning_log)     │
└────┬─────────────────────────────────────────────────────┘
     │
     ↓
┌──────────────────────────────────────────────────────────┐
│ Step 5: Validation Agent                                │
│  - validate_recommendations()                          │
│  - Check: symptoms, diseases, medicines                │
│  - Check: emergency, interactions, consistency        │
│  - Returns: (validation_result, reasoning_log)         │
└────┬─────────────────────────────────────────────────────┘
     │
     ↓
┌──────────────────────────────────────────────────────────┐
│ Step 6: Response Compilation                            │
│  - Aggregate all findings                              │
│  - Calculate confidence scores                         │
│  - Generate chain-of-thought                           │
│  - Add medical disclaimers                             │
│  - Returns: RecommendationOutput                       │
└────┬─────────────────────────────────────────────────────┘
     │
     ↓
   Final Response → Frontend
```

---

## 🗄️ Database Schema

### Medical Knowledge Base Structure

```json
{
  "symptom_disease_map": {
    "fever": ["Common Cold", "Influenza", ...],
    "cough": ["Pneumonia", "Bronchitis", ...]
  },
  "disease_medicine_map": {
    "Common Cold": ["Ibuprofen", "Acetaminophen", ...],
    "Influenza": ["Oseltamivir", "Zanamivir", ...]
  },
  "drug_interactions": {
    "ibuprofen": ["Aspirin", "Warfarin", ...],
    "acetaminophen": ["Alcohol", ...]
  },
  "disease_info": [
    {
      "name": "Common Cold",
      "description": "...",
      "typical_symptoms": [...],
      "typical_duration": "...",
      "severity": "Low"
    }
  ],
  "medicine_info": [
    {
      "name": "Ibuprofen",
      "type": "NSAID",
      "otc": true,
      "dosage": "...",
      "side_effects": [...],
      "contraindications": [...]
    }
  ]
}
```

### Optional MongoDB Collections

```javascript
// User History
db.user_history.insertOne({
  user_id: "uuid",
  timestamp: ISODate(),
  symptoms: "...",
  analysis_result: {...},
  feedback: {...}
})

// Recommendations Cache
db.recommendations_cache.insertOne({
  symptoms_hash: "sha256",
  result: {...},
  created_at: ISODate(),
  ttl: 86400 // 24 hours
})

// System Logs
db.system_logs.insertOne({
  timestamp: ISODate(),
  level: "INFO|WARN|ERROR",
  message: "...",
  metadata: {...}
})
```

---

## 🔐 Security Architecture

```
┌───────────────────────────────────────────┐
│        HTTPS/SSL Layer                    │
└───────────────────────────────────────────┘
              ↓
┌───────────────────────────────────────────┐
│     CORS Policy & Rate Limiting           │
│     - Restrict origins                    │
│     - 10 requests/minute limit            │
└───────────────────────────────────────────┘
              ↓
┌───────────────────────────────────────────┐
│     Input Validation & Sanitization       │
│     - Length checks                       │
│     - Type validation                     │
│     - SQL injection prevention            │
└───────────────────────────────────────────┘
              ↓
┌───────────────────────────────────────────┐
│     Authentication (Optional)             │
│     - API key validation                  │
│     - JWT tokens                          │
│     - User sessions                       │
└───────────────────────────────────────────┘
              ↓
┌───────────────────────────────────────────┐
│     Authorization & Access Control        │
│     - Role-based access                   │
│     - Resource-level permissions          │
└───────────────────────────────────────────┘
              ↓
┌───────────────────────────────────────────┐
│     API Key Protection                    │
│     - Environment variables only          │
│     - Never in logs                       │
│     - Key rotation                        │
└───────────────────────────────────────────┘
              ↓
┌───────────────────────────────────────────┐
│     Data Encryption                       │
│     - TLS for transit                     │
│     - AES for storage                     │
└───────────────────────────────────────────┘
              ↓
┌───────────────────────────────────────────┐
│     Audit Logging                         │
│     - Request logging                     │
│     - Response logging                    │
│     - Error tracking                      │
└───────────────────────────────────────────┘
```

---

## 🚀 Performance Optimization

### Caching Strategy
```
User Input
    ↓
Hash(symptoms)
    ↓
Check Cache
    ├─ HIT → Return cached result
    └─ MISS → Process & Cache result
```

### Database Indexing
```
FAISS Index:
- Symptom vectors: O(log n) lookup
- Disease similarity: Approximate nearest neighbor
- Medicine search: Vector space search
```

### Request Pipeline
```
Concurrent Processing:
1. Input validation (parallel)
2. RAG retrieval (parallel)
3. LLM requests (sequential, but optimized)
4. Validation (parallel)
5. Response compilation
```

---

## 📈 Scalability

### Horizontal Scaling
```
Load Balancer
    ├── Backend Instance 1
    ├── Backend Instance 2
    └── Backend Instance N
    
Shared Resources:
    ├── Redis Cache (session)
    ├── MongoDB (database)
    └── FAISS Index (shared)
```

### Vertical Scaling
- Increase CPU cores for LLM processing
- Increase RAM for vector embeddings
- Faster SSD for FAISS index

---

## 🔍 Monitoring & Observability

### Key Metrics
```
- Request latency (p50, p95, p99)
- Error rate (5xx, 4xx)
- API usage (requests/hour)
- LLM API costs
- Cache hit ratio
- Database query times
```

### Logging Levels
```
DEBUG    - Detailed tracing
INFO     - General information
WARNING  - Warning conditions
ERROR    - Error conditions
CRITICAL - Critical failures
```

### Alerting Thresholds
```
- Latency > 30s → Alert
- Error rate > 5% → Alert
- Memory usage > 90% → Alert
- API quota > 80% → Alert
```

---

## 🧪 Testing Strategy

### Unit Tests
```python
# Test individual agents
test_symptom_extraction()
test_disease_reasoning()
test_medicine_recommendation()
test_validation()
```

### Integration Tests
```python
# Test agent orchestration
test_full_pipeline()
test_rag_pipeline()
test_api_endpoints()
```

### E2E Tests
```python
# Test complete user flow
test_symptom_to_recommendation()
test_emergency_detection()
test_edge_cases()
```

### Load Tests
```bash
locust -f locustfile.py --host=http://localhost:8000
```

---

## 📚 Technology Choices Rationale

| Component | Choice | Reason |
|-----------|--------|--------|
| Backend | FastAPI | High performance, easy to use, modern async |
| Frontend | React | Component-based, reactive UI, large ecosystem |
| LLM | OpenAI GPT-4 | State-of-art, reliable, medical knowledge |
| Vector DB | FAISS | Fast, open-source, no external dependencies |
| Embeddings | Sentence Transformers | Medical-aware, efficient, local |
| Database | MongoDB | Flexible schema, scalable, document-oriented |

---

For detailed implementation, see the source code comments.
