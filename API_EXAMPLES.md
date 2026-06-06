# API Examples using cURL

All examples assume the backend is running on `http://localhost:8000`

## 1. Health Check

```bash
curl http://localhost:8000/health
```

**Response:**
```json
{
  "status": "healthy",
  "message": "Medicine Recommendation System is running",
  "timestamp": "2024-01-15T10:30:00.123456"
}
```

---

## 2. Get System Info

```bash
curl http://localhost:8000/info
```

**Response:**
```json
{
  "system": "Medicine Recommendation System",
  "version": "1.0.0",
  "llm_provider": "openai",
  "llm_model": "gpt-4-turbo-preview",
  "vector_db": "faiss",
  "features": {
    "voice_input": false,
    "multi_language": false,
    "user_history": true,
    "emergency_detection": true
  }
}
```

---

## 3. Analyze Symptoms - Basic

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "symptoms": "I have a fever and cough"
  }'
```

---

## 4. Analyze Symptoms - With Demographics

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "symptoms": "Severe headache with fever and body aches for 3 days",
    "age": 32,
    "gender": "male"
  }'
```

---

## 5. Analyze Symptoms - Complex Case

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "symptoms": "Persistent stomach pain, nausea, and diarrhea since 2 days. Lost appetite.",
    "age": 45,
    "gender": "female",
    "medical_history": ["diabetes", "hypertension"]
  }'
```

---

## 6. Emergency Symptom

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "symptoms": "Sudden severe chest pain and difficulty breathing"
  }'
```

**Expected Response:** Emergency flag will be true with urgent message

---

## 7. Low Confidence Case

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "symptoms": "I feel weird"
  }'
```

**Note:** Vague symptoms may result in low confidence scores

---

## 8. Using Python Requests

```python
import requests
import json

# Setup
api_url = "http://localhost:8000/analyze"
headers = {"Content-Type": "application/json"}

# Payload
payload = {
    "symptoms": "I have a headache and fever for 2 days",
    "age": 28,
    "gender": "male"
}

# Make request
response = requests.post(api_url, json=payload, headers=headers)

# Process response
if response.status_code == 200:
    result = response.json()
    
    # Print results
    print("Extracted Symptoms:")
    for symptom in result['extracted_symptoms']:
        print(f"  - {symptom['symptom_name']} ({symptom['severity']})")
    
    print("\nPossible Diseases:")
    for disease in result['possible_diseases']:
        conf = disease['confidence_score'] * 100
        print(f"  - {disease['disease_name']} ({conf:.0f}%)")
    
    print("\nRecommended Medicines:")
    for medicine in result['recommended_medicines']:
        print(f"  - {medicine['medicine_name']}")
        print(f"    Dosage: {medicine['dosage']}")
        print(f"    Frequency: {medicine['frequency']}")
    
    print(f"\nOverall Confidence: {result['overall_confidence']*100:.0f}%")
    print(f"Emergency: {result['emergency_flag']}")
else:
    print(f"Error: {response.status_code}")
    print(response.text)
```

---

## 9. Using JavaScript/Fetch

```javascript
const payload = {
  symptoms: "I have a persistent cough and sore throat",
  age: 35,
  gender: "female"
};

fetch('http://localhost:8000/analyze', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify(payload)
})
.then(response => response.json())
.then(data => {
  console.log('Extracted Symptoms:', data.extracted_symptoms);
  console.log('Possible Diseases:', data.possible_diseases);
  console.log('Recommended Medicines:', data.recommended_medicines);
  console.log('Confidence:', data.overall_confidence);
})
.catch(error => console.error('Error:', error));
```

---

## 10. Batch Processing Multiple Cases

```python
import requests
import json
from concurrent.futures import ThreadPoolExecutor

api_url = "http://localhost:8000/analyze"
headers = {"Content-Type": "application/json"}

cases = [
    {"symptoms": "Headache and fever"},
    {"symptoms": "Stomach pain and nausea"},
    {"symptoms": "Cough and sore throat"},
]

def analyze_case(symptoms):
    payload = {"symptoms": symptoms}
    response = requests.post(api_url, json=payload, headers=headers)
    return response.json()

# Process in parallel
with ThreadPoolExecutor(max_workers=3) as executor:
    results = list(executor.map(lambda c: analyze_case(c['symptoms']), cases))

# Print results
for i, result in enumerate(results):
    print(f"Case {i+1}:")
    print(f"  Confidence: {result['overall_confidence']*100:.0f}%")
    print(f"  Top Disease: {result['possible_diseases'][0]['disease_name']}")
    print()
```

---

## Response Structure Reference

```json
{
  "extracted_symptoms": [
    {
      "symptom_name": "string",
      "severity": "low|medium|high",
      "duration": "string (optional)",
      "normalized_form": "string"
    }
  ],
  "possible_diseases": [
    {
      "disease_name": "string",
      "confidence_score": 0.0-1.0,
      "symptoms_match": ["string"],
      "description": "string",
      "risk_level": "low|medium|high"
    }
  ],
  "recommended_medicines": [
    {
      "medicine_name": "string",
      "dosage": "string",
      "frequency": "string",
      "duration": "string",
      "side_effects": ["string"],
      "contraindications": ["string"],
      "otc_status": true|false,
      "effectiveness_score": 0.0-1.0
    }
  ],
  "chain_of_thought": "string",
  "overall_confidence": 0.0-1.0,
  "disclaimer": "string",
  "emergency_flag": true|false,
  "doctor_recommendation": "string (nullable)"
}
```

---

## Error Responses

### 400 - Bad Request
```json
{
  "detail": "Symptoms cannot be empty"
}
```

### 500 - Server Error
```json
{
  "detail": "Analysis failed: [error message]"
}
```

---

## Performance Tips

1. **Parallel Requests**: Use multiple workers for batch processing
2. **Connection Pooling**: Reuse HTTP connections
3. **Caching**: Cache results for identical symptoms
4. **Timeout**: Set reasonable timeouts (30-60 seconds)

```python
session = requests.Session()
session.headers.update({'timeout': 60})
response = session.post(api_url, json=payload)
```

---

## Testing with Postman

1. Open Postman
2. Create new POST request
3. URL: `http://localhost:8000/analyze`
4. Headers: `Content-Type: application/json`
5. Body (raw JSON):
   ```json
   {
     "symptoms": "fever and cough",
     "age": 30
   }
   ```
6. Click Send

---

⚠️ **Remember**: All recommendations require medical consultation. This API is for informational purposes only.
