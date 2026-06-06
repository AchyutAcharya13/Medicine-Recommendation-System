from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class SymptomInput(BaseModel):
    user_input: str = Field(..., min_length=3, max_length=1000)

class ExtractedSymptom(BaseModel):
    symptom_name: str
    severity: str
    duration: str = ""
    normalized_form: str = ""

class Disease(BaseModel):
    name: str = ""
    disease_name: str = ""
    confidence_score: float = 0.0
    description: str = ""
    risk_level: str = "low"

class Medicine(BaseModel):
    name: str = ""
    medicine_name: str = ""
    dosage: str = ""
    frequency: str = ""
    duration: str = ""
    warning: str = ""
    otc_status: bool = True
    effectiveness_score: float = 0.8

class RecommendationOutput(BaseModel):
    symptoms: List[Dict[str, Any]] = []
    diseases: List[Dict[str, Any]] = []
    medicines: List[Dict[str, Any]] = []
    confidence_score: float = 0.0
    chain_of_thought: str = ""
    timestamp: str = ""
    validation_status: Dict[str, Any] = {}
    tool_usage: List[Any] = []
    self_reflection: str = ""

class UserFeedback(BaseModel):
    session_id: str = ""
    user_id: str = ""
    original_symptoms: List[Dict[str, Any]] = []
    original_diseases: List[Dict[str, Any]] = []
    original_medicines: List[Dict[str, Any]] = []
    corrected_symptoms: List[Optional[Dict[str, Any]]] = []
    corrected_diseases: List[Optional[Dict[str, Any]]] = []
    corrected_medicines: List[Optional[Dict[str, Any]]] = []
    feedback_text: str = ""
    rating: Optional[int] = None

class FeedbackPattern(BaseModel):
    type: str
    frequency: int = 0
    last_updated: str = ""

class AgentAnalysisRequest(BaseModel):
    user_input: str
    session_id: str = ""

class HealthCheckResponse(BaseModel):
    status: str
    timestamp: str

class AgentState(BaseModel):
    user_input: str = ""
    symptoms: List[Dict] = []
    diseases: List[Dict] = []
    medicines: List[Dict] = []
