import os
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

from backend.llm_client import UnifiedLLMClient
from backend.agents.enhanced.orchestrator import EnhancedAgentOrchestrator
from backend.models.schemas import SymptomInput, UserFeedback

load_dotenv()

app = FastAPI(title="Medicine Recommendation System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

llm_client = UnifiedLLMClient(
    provider="groq",
    model=os.getenv("GROQ_MODEL", "mixtral-8x7b-32768"),
    api_key=os.getenv("GROQ_API_KEY")
)
orchestrator = EnhancedAgentOrchestrator(llm_client)
feedback_store = None  # optional MongoDB-backed store; None when DB not configured

@app.get("/")
def root():
    return {
        "message": "Medicine Recommendation System API",
        "endpoints": ["/health", "/info", "/analyze", "/feedback", "/feedback/stats", "/feedback/patterns"]
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

@app.get("/info")
def system_info():
    return {
        "system": "Enhanced Medicine Recommendation System",
        "enhancements": ["multi-agent", "rag", "feedback"],
        "features": {
            "langgraph_orchestration": True,
            "tool_calling": True,
            "self_reflection": True,
            "feedback_learning": True,
        }
    }

@app.post("/analyze")
async def analyze(request: SymptomInput):
    if not request.user_input.strip():
        raise HTTPException(status_code=400, detail="user_input cannot be empty")
    if not orchestrator:
        raise HTTPException(status_code=500, detail="Orchestrator not initialized")
    result = await orchestrator.analyze_symptoms(request.user_input)
    return result

@app.post("/feedback")
async def submit_feedback(feedback: UserFeedback):
    if not feedback_store:
        raise HTTPException(status_code=500, detail="Feedback store not initialized")
    feedback_id = await feedback_store.store_feedback(feedback)
    return {"status": "stored", "feedback_id": feedback_id}

@app.get("/feedback/stats")
async def get_feedback_stats():
    if not feedback_store:
        raise HTTPException(status_code=500, detail="Feedback store not initialized")
    return await feedback_store.get_feedback_stats()

@app.get("/feedback/patterns")
async def get_feedback_patterns():
    if not feedback_store:
        raise HTTPException(status_code=500, detail="Feedback store not initialized")
    patterns = await feedback_store.get_feedback_patterns()
    return {"patterns": patterns}
