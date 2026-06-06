from backend.agents.symptom_agent import SymptomAgent
from backend.agents.disease_agent import DiseaseAgent
from backend.agents.medicine_agent import MedicineAgent

class EnhancedAgentOrchestrator:
    def __init__(self, llm_client):
        self.symptom_agent = SymptomAgent(llm_client)
        self.disease_agent = DiseaseAgent(llm_client)
        self.medicine_agent = MedicineAgent(llm_client)

    async def analyze_symptoms(self, user_input: str):
        try:
            # Step 1: Extract Symptoms
            symptoms = self.symptom_agent.run(user_input)
            if not symptoms:
                return {"status": "error", "message": "No symptoms detected"}

            # Step 2: Analyze Disease
            disease_info = self.disease_agent.run(symptoms)

            # Step 3: Recommend Medicine
            medicine_info = self.medicine_agent.run(disease_info)

            return {
                "status": "success",
                "extracted_symptoms": symptoms,
                "analysis": disease_info,
                "recommendations": medicine_info,
                "disclaimer": "Consult a doctor before taking any medication."
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}