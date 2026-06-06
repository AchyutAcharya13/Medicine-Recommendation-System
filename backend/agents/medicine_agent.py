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

class MedicineAgent:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def run(self, disease_info):
        disease_name = disease_info.get('disease_name') or disease_info.get('name', 'unknown')
        prompt = [
            {"role": "system", "content": "Suggest standard OTC medicines for a disease. Return JSON: {\"medicines\": [{\"name\": \"\", \"dosage\": \"\", \"warning\": \"\"}]}. ALWAYS include a disclaimer."},
            {"role": "user", "content": f"Disease: {disease_name}"}
        ]
        response = self.llm_client.create_chat_response(prompt)
        return _parse_json(response)
