import json

def _parse_json(response) -> dict:
    if isinstance(response, dict):
        return response
    text = str(response)
    if "```json" in text:
        text = text.split("```json")[1].split("```")[0].strip()
    elif "```" in text:
        text = text.split("```")[1].split("```")[0].strip()
    return json.loads(text)

class DiseaseAgent:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def run(self, symptoms):
        symptom_str = ", ".join([s.get('symptom_name', s.get('name', '')) for s in symptoms])
        prompt = [
            {"role": "system", "content": "Based on symptoms, predict the most likely disease. Return JSON: {\"disease_name\": \"\", \"confidence\": 0.0, \"logic\": \"\"}"},
            {"role": "user", "content": f"Symptoms identified: {symptom_str}"}
        ]
        response = self.llm_client.create_chat_response(prompt)
        return _parse_json(response)
