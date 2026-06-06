import json
from typing import Dict, Any, TypedDict
from datetime import datetime

from backend.llm_client import UnifiedLLMClient
from backend.models.schemas import RecommendationOutput

class GraphState(TypedDict):
    user_input: str
    analysis_data: Dict[str, Any]

class EnhancedAgentOrchestrator:
    def __init__(self, llm_client: UnifiedLLMClient):
        self.llm_client = llm_client
        self.search_tool = self._create_search_tool()

    def _create_search_tool(self):
        try:
            from tavily import TavilyClient
            import os

            api_key = os.environ.get("TAVILY_API_KEY")
            if not api_key:
                print("[EnhancedAgentOrchestrator] Warning: TAVILY_API_KEY not set. Search tool disabled.")
                return None
            return TavilyClient(api_key=api_key)
        except ImportError:
            print("[EnhancedAgentOrchestrator] Warning: tavily-python is not installed. Search tool disabled.")
            return None
        except Exception as e:
            print(f"[EnhancedAgentOrchestrator] Search tool initialization failed: {e}")
            return None

    async def analyze_symptoms(self, user_input: str) -> RecommendationOutput:
        search_results = ""
        if self.search_tool:
            try:
                response = self.search_tool.search(
                    query=f"standard medical treatments and OTC drugs for {user_input}",
                    max_results=3
                )
                # Extract content from Tavily results
                if 'results' in response:
                    search_results = "\n".join([r.get('content', '') for r in response['results']])
                else:
                    search_results = str(response)
            except Exception as e:
                print(f"[EnhancedAgentOrchestrator] Search tool error: {e}")
                search_results = ""

        prompt = f"""
USER SYMPTOMS: {user_input}
INTERNET RESEARCH: {search_results or 'No live search results available.'}

Task: Based on the research, identify potential conditions and OTC medicines.
You MUST return ONLY a JSON object exactly like this:
{{
    "symptoms": [{{"name": "string", "severity": "string"}}],
    "diseases": [{{"name": "string", "confidence_score": 0.9, "description": "string"}}],
    "medicines": [{{"name": "string", "dosage": "string", "frequency": "string", "duration": "string", "otc_status": true}}]
}}
"""

        try:
            response_text = self.llm_client.create_chat_response(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a medical reasoning expert who outputs only valid JSON."
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.3,
                max_tokens=1200,
            )
        except Exception as e:
            print(f"[EnhancedAgentOrchestrator] LLM error: {e}")
            return RecommendationOutput(
                symptoms=[],
                diseases=[],
                medicines=[],
                confidence_score=0.0,
                chain_of_thought=f"LLM error: {e}",
                validation_status={},
                tool_usage=[],
                self_reflection=""
            )

        try:
            if isinstance(response_text, (dict, list)):
                content = json.dumps(response_text)
            else:
                content = str(response_text or "")

            if "```json" in content:
                content = content.split("```json")[1].split("```")[0].strip()

            try:
                data = json.loads(content)
            except Exception as e:
                print(f"[EnhancedAgentOrchestrator] JSON parse error: {e}")
                try:
                    data = json.loads(str(content))
                except Exception:
                    data = {"symptoms": [], "diseases": [], "medicines": [], "error": str(e)}

            return RecommendationOutput(
                symptoms=data.get("symptoms", []),
                diseases=data.get("diseases", []),
                medicines=data.get("medicines", []),
                confidence_score=0.0,
                chain_of_thought=data.get("error", "Information retrieved via DuckDuckGo Web Search."),
                timestamp=datetime.now().isoformat(),
                validation_status={},
                tool_usage=[],
                self_reflection=""
            )
        except Exception as e:
            print(f"[EnhancedAgentOrchestrator] unexpected error: {e}")
            return RecommendationOutput(
                symptoms=[],
                diseases=[],
                medicines=[],
                confidence_score=0.0,
                chain_of_thought=f"Unexpected error: {e}",
                validation_status={},
                tool_usage=[],
                self_reflection=""
            )