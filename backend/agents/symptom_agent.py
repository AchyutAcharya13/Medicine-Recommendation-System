import json
from backend.models.schemas import ExtractedSymptom

def _parse_json(response) -> dict:
    if isinstance(response, dict):
        return response
    text = str(response)
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()
    return json.loads(text)

class SymptomAgent:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def run(self, user_input: str):
        prompt = [
            {"role": "system", "content": "Extract symptoms from text into a JSON list. Schema: {\"symptoms\": [{\"symptom_name\": \"\", \"severity\": \"\", \"duration\": \"\", \"normalized_form\": \"\"}]}"},
            {"role": "user", "content": user_input}
        ]
        response = self.llm_client.create_chat_response(prompt)
        data = _parse_json(response)
        return data.get("symptoms", [])
