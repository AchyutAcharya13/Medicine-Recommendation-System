"""
Validation Agent: Validates and cross-checks recommendations for safety and consistency
"""
from typing import List, Dict, Tuple
from backend.models.schemas import ExtractedSymptom
from backend.utils.safety import (
    is_medicine_safe_combination,
    validate_recommendation_safety,
    detect_emergency_symptoms
)


class ValidationAgent:
    """
    AI Agent that validates medicine recommendations for safety, consistency, and medical correctness.
    Filters out unsafe or contradictory outputs.
    """
    
    def __init__(self, emergency_symptoms: List[str] = None, drug_interactions: Dict = None):
        """
        Initialize the validation agent.
        
        Args:
            emergency_symptoms: List of critical symptoms indicating emergency
            drug_interactions: Dictionary of known drug interactions
        """
        self.agent_name = "Validation Agent"
        self.reasoning_log = ""
        self.emergency_symptoms = emergency_symptoms or [
            'chest pain', 'difficulty breathing', 'severe headache',
            'seizures', 'loss of consciousness', 'severe allergic reaction'
        ]
        self.drug_interactions = drug_interactions or {}
    
    def validate_recommendations(
        self,
        symptoms: List[ExtractedSymptom],
        diseases: List[Dict],
        medicines: List[Dict]
    ) -> Tuple[Dict, str]:
        """
        Validate the complete recommendation pipeline.
        
        Args:
            symptoms: Extracted symptoms
            diseases: Identified diseases
            medicines: Recommended medicines
            
        Returns:
            Tuple of (validation result dict, reasoning log)
        """
        
        validation_result = {
            'is_valid': True,
            'warnings': [],
            'errors': [],
            'emergency_flag': False,
            'emergency_message': ''
        }
        
        self.reasoning_log = f"[{self.agent_name}] Starting validation...\n"
        
        # Step 1: Check for emergency symptoms
        emergency_flag, emergency_msg = detect_emergency_symptoms(
            [s.symptom_name for s in symptoms],
            self.emergency_symptoms
        )
        
        if emergency_flag:
            validation_result['emergency_flag'] = True
            validation_result['emergency_message'] = emergency_msg
            validation_result['errors'].append("EMERGENCY: Seek immediate medical attention")
            self.reasoning_log += f"\n⚠️ EMERGENCY DETECTED: {emergency_msg}"
        
        # Step 2: Validate symptom extraction
        symptoms_valid, symptom_warnings = self._validate_symptoms(symptoms)
        validation_result['warnings'].extend(symptom_warnings)
        self.reasoning_log += f"\n\nSymptom Validation: {'✓ PASS' if symptoms_valid else '✗ FAIL'}"
        if symptom_warnings:
            self.reasoning_log += f"\nWarnings: {', '.join(symptom_warnings)}"
        
        # Step 3: Validate disease reasoning
        diseases_valid, disease_warnings = self._validate_diseases(diseases)
        validation_result['warnings'].extend(disease_warnings)
        self.reasoning_log += f"\n\nDisease Validation: {'✓ PASS' if diseases_valid else '✗ FAIL'}"
        if disease_warnings:
            self.reasoning_log += f"\nWarnings: {', '.join(disease_warnings)}"
        
        # Step 4: Validate medicine recommendations
        medicines_valid, medicine_warnings = self._validate_medicines(medicines)
        validation_result['warnings'].extend(medicine_warnings)
        self.reasoning_log += f"\n\nMedicine Validation: {'✓ PASS' if medicines_valid else '✗ FAIL'}"
        if medicine_warnings:
            self.reasoning_log += f"\nWarnings: {', '.join(medicine_warnings)}"
        
        # Step 5: Check drug interactions
        interactions, interaction_warnings = self._check_drug_interactions(medicines)
        if interaction_warnings:
            validation_result['errors'].extend(interaction_warnings)
            self.reasoning_log += f"\n\n⚠️ Drug Interaction Check: FOUND"
            self.reasoning_log += f"\nInteractions: {', '.join(interaction_warnings)}"
        else:
            self.reasoning_log += f"\n\n✓ Drug Interaction Check: PASS (No interactions found)"
        
        # Step 6: Check consistency between recommendations
        consistency_check, consistency_warnings = self._validate_consistency(symptoms, diseases, medicines)
        if not consistency_check:
            validation_result['warnings'].extend(consistency_warnings)
            self.reasoning_log += f"\n\nConsistency Check: WARNINGS"
            self.reasoning_log += f"\n{', '.join(consistency_warnings)}"
        else:
            self.reasoning_log += f"\n\nConsistency Check: ✓ PASS"
        
        # Step 7: Final safety check
        overall_safe, safety_warnings = validate_recommendation_safety(
            medicines,
            self.drug_interactions
        )
        
        if not overall_safe:
            validation_result['warnings'].extend(safety_warnings)
            self.reasoning_log += f"\n\n⚠️ Overall Safety Review: WARNINGS"
        else:
            self.reasoning_log += f"\n\n✓ Overall Safety Review: PASS"
        
        # Determine final validity
        validation_result['is_valid'] = len(validation_result['errors']) == 0
        
        self.reasoning_log += f"\n\nFinal Status: {'✓ APPROVED' if validation_result['is_valid'] else '✗ REQUIRES REVIEW'}"
        
        return validation_result, self.reasoning_log
    
    def _validate_symptoms(self, symptoms: List[ExtractedSymptom]) -> Tuple[bool, List[str]]:
        """Validate extracted symptoms"""
        warnings = []
        
        if not symptoms:
            return False, ["No symptoms extracted"]
        
        if len(symptoms) > 10:
            warnings.append(f"Unusually high number of symptoms ({len(symptoms)})")
        
        for symptom in symptoms:
            if not symptom.symptom_name:
                return False, ["Empty symptom name found"]
            if symptom.severity not in ['low', 'medium', 'high']:
                warnings.append(f"Invalid severity level: {symptom.severity}")
        
        return True, warnings
    
    def _validate_diseases(self, diseases: List[Dict]) -> Tuple[bool, List[str]]:
        """Validate identified diseases"""
        warnings = []
        
        if not diseases:
            return False, ["No diseases identified"]
        
        for disease in diseases:
            name = disease.get('disease_name') or disease.get('name', '')
            if not name:
                return False, ["Empty disease name found"]
            conf = disease.get('confidence_score', 0)
            if conf < 0.3:
                warnings.append(f"Low confidence for {name} ({conf:.1%})")
            risk = disease.get('risk_level', 'low')
            if risk not in ['low', 'medium', 'high']:
                warnings.append(f"Invalid risk level: {risk}")
        
        return True, warnings
    
    def _validate_medicines(self, medicines: List[Dict]) -> Tuple[bool, List[str]]:
        """Validate recommended medicines"""
        warnings = []
        
        if not medicines:
            warnings.append("No medicines recommended - consider consultation with doctor")
            return True, warnings
        
        if len(medicines) > 5:
            warnings.append(f"High number of medicines recommended ({len(medicines)})")
        
        for medicine in medicines:
            med_name = medicine.get('medicine_name') or medicine.get('name', '')
            if not med_name:
                return False, ["Empty medicine name found"]
            if not medicine.get('dosage') or not medicine.get('frequency') or not medicine.get('duration'):
                warnings.append(f"{med_name}: Missing dosage/frequency/duration information")
            eff = medicine.get('effectiveness_score', 0.8)
            if eff < 0.5:
                warnings.append(f"{med_name}: Low effectiveness score ({eff:.1%})")
        
        return True, warnings
    
    def _check_drug_interactions(self, medicines: List[Dict]) -> Tuple[List[str], List[str]]:
        """Check for drug-drug interactions"""
        interactions = []
        warnings = []
        
        medicine_names = [m.get('medicine_name') or m.get('name', '') for m in medicines]
        
        for i, med1 in enumerate(medicine_names):
            for med2 in medicine_names[i+1:]:
                safe, warning = is_medicine_safe_combination(med1, med2, self.drug_interactions)
                if not safe:
                    warnings.append(warning)
                    interactions.append((med1, med2))
        
        return interactions, warnings
    
    def _validate_consistency(
        self,
        symptoms: List[ExtractedSymptom],
        diseases: List[Dict],
        medicines: List[Dict]
    ) -> Tuple[bool, List[str]]:
        """Validate consistency between symptoms, diseases, and medicines"""
        warnings = []
        
        # Check if recommended medicines match identified diseases
        if medicines and diseases:
            high_confidence_diseases = [d for d in diseases if d.get('confidence_score', 0) > 0.6]
            if not high_confidence_diseases and medicines:
                warnings.append("Medicines recommended despite low confidence in disease identification")
        
        # Check symptom severity vs medicine recommendations
        high_severity_symptoms = [s for s in symptoms if s.severity == 'high']
        if high_severity_symptoms and not medicines:
            warnings.append("No medicines recommended despite high-severity symptoms")
        
        return len(warnings) == 0, warnings
    
    def get_reasoning_log(self) -> str:
        """Get the agent's reasoning log"""
        return self.reasoning_log
