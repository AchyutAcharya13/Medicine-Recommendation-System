"""
Simplified Enhanced Multi-Agent System for testing
"""
from typing import Dict, List, Any, Optional, TypedDict

from backend.models.schemas import (
    RecommendationOutput, ExtractedSymptom, Disease, Medicine,
    UserFeedback, AgentState
)


class GraphState(TypedDict):
    """State for the LangGraph workflow"""
    user_input: str
    symptoms: List[ExtractedSymptom]
    diseases: List[Disease]
    medicines: List[Medicine]
    tool_usage: List[Dict]
    self_reflection: str
    confidence_score: float
    final_output: Optional[RecommendationOutput]


class EnhancedAgentOrchestrator:
    """
    Simplified version for testing import issues
    """

    def __init__(
        self,
        llm_client,
        knowledge_base,
        feedback_store=None,
        max_iterations: int = 3
    ):
        self.llm_client = llm_client
        self.knowledge_base = knowledge_base
        self.feedback_store = feedback_store
        self.max_iterations = max_iterations

    async def analyze_symptoms(self, user_input: str) -> RecommendationOutput:
        """Analyze symptoms and provide recommendations"""
        return RecommendationOutput(
            symptoms=[],
            diseases=[],
            medicines=[],
            confidence_score=0.5,
            self_reflection="Basic analysis completed",
            tool_usage=[],
            timestamp="2024-01-01T00:00:00Z"
        )