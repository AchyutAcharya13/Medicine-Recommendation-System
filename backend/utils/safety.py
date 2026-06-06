"""
Utility functions for safety checks, normalization, and medical reasoning
"""
import re
from typing import List, Tuple
from datetime import datetime


def normalize_symptom(symptom: str) -> str:
    """
    Normalize symptom text by standardizing common variations.
    
    Args:
        symptom: Raw symptom text
        
    Returns:
        Normalized symptom text
    """
    normalization_map = {
        r'fever|high temp|high temperature': 'elevated temperature',
        r'cold|cough': 'respiratory symptoms',
        r'stomach ache|abdominal pain|belly pain': 'abdominal pain',
        r'nausea|vomiting': 'nausea and vomiting',
        r'diarrhea|loose motion': 'diarrhea',
        r'itching|itchy': 'pruritus',
        r'rash|skin rash': 'dermatological symptoms',
        r'headache|migraine': 'headache',
        r'anxiety|stress|depression': 'psychological distress',
        r'insomnia|sleepless': 'sleep disturbance',
        r'fatigue|tired|weakness': 'fatigue and weakness',
        r'dizziness|vertigo': 'dizziness',
        r'muscle pain|myalgia|joint pain': 'musculoskeletal pain',
    }
    
    symptom_lower = symptom.lower().strip()
    
    for pattern, replacement in normalization_map.items():
        if re.search(pattern, symptom_lower):
            return replacement
    
    return symptom_lower


def detect_emergency_symptoms(symptoms: List[str], critical_symptoms: List[str]) -> Tuple[bool, str]:
    """
    Detect if symptoms indicate an emergency situation.
    
    Args:
        symptoms: List of extracted symptoms
        critical_symptoms: List of critical symptom keywords
        
    Returns:
        Tuple of (is_emergency, recommendation_text)
    """
    symptoms_lower = [s.lower() for s in symptoms]
    
    emergency_indicators = [
        'chest pain', 'difficulty breathing', 'shortness of breath',
        'severe headache', 'seizures', 'loss of consciousness',
        'severe allergic reaction', 'anaphylaxis', 'stroke',
        'heart attack', 'severe bleeding', 'poisoning'
    ]
    
    for symptom in symptoms_lower:
        for indicator in emergency_indicators:
            if indicator in symptom:
                return True, f"⚠️ EMERGENCY ALERT: {symptom} detected. Please seek immediate medical attention or call emergency services."
    
    return False, ""


def is_medicine_safe_combination(medicine1: str, medicine2: str, drug_interactions: dict) -> Tuple[bool, str]:
    """
    Check if two medicines can be safely combined.
    
    Args:
        medicine1: First medicine name
        medicine2: Second medicine name
        drug_interactions: Dictionary of known interactions
        
    Returns:
        Tuple of (is_safe, warning_message)
    """
    m1_lower = medicine1.lower().strip()
    m2_lower = medicine2.lower().strip()
    
    # Check both directions for drug interactions
    for med in drug_interactions.get(m1_lower, []):
        if med.lower() == m2_lower:
            return False, f"⚠️ Potential drug interaction: {medicine1} and {medicine2}. Consult a pharmacist."
    
    return True, ""


def validate_recommendation_safety(medicines: List[dict], contraindications: dict) -> Tuple[bool, List[str]]:
    """
    Validate overall safety of medicine recommendations.
    
    Args:
        medicines: List of recommended medicines
        contraindications: Dictionary of contraindications by medical condition
        
    Returns:
        Tuple of (is_safe, list_of_warnings)
    """
    warnings = []
    
    # Check for duplicate medicines
    medicine_names = [m.get('medicine_name', '').lower() for m in medicines]
    for med in medicine_names:
        if medicine_names.count(med) > 1:
            warnings.append(f"⚠️ Duplicate recommendation detected: {med}")
    
    # Check for high number of medicines
    if len(medicines) > 5:
        warnings.append(f"⚠️ High number of medicines recommended ({len(medicines)}). Consider consulting a doctor.")
    
    return len(warnings) == 0, warnings


def calculate_confidence_score(symptom_matches: List[float], evidence_strength: float = 1.0) -> float:
    """
    Calculate confidence score based on symptom matches.
    
    Args:
        symptom_matches: List of confidence scores for each symptom match
        evidence_strength: Strength of evidence multiplier
        
    Returns:
        Overall confidence score (0-1)
    """
    if not symptom_matches:
        return 0.0
    
    average_match = sum(symptom_matches) / len(symptom_matches)
    weighted_confidence = min(1.0, average_match * evidence_strength)
    
    return round(weighted_confidence, 2)


def generate_chain_of_thought(extraction_log: str, disease_log: str, medicine_log: str) -> str:
    """
    Generate a chain-of-thought explanation from agent logs.
    
    Args:
        extraction_log: Symptom extraction reasoning
        disease_log: Disease reasoning
        medicine_log: Medicine recommendation reasoning
        
    Returns:
        Formatted chain-of-thought explanation
    """
    chain_of_thought = f"""
## Chain of Thought Analysis:

### Step 1: Symptom Extraction
{extraction_log}

### Step 2: Disease Analysis
{disease_log}

### Step 3: Medicine Recommendation
{medicine_log}
"""
    return chain_of_thought.strip()


def format_timestamp() -> str:
    """Get current timestamp in ISO format"""
    return datetime.utcnow().isoformat()


def validate_user_input(user_input: str, min_length: int = 3, max_length: int = 1000) -> Tuple[bool, str]:
    """
    Validate user input for length and content.
    
    Args:
        user_input: User's symptom description
        min_length: Minimum allowed length
        max_length: Maximum allowed length
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not user_input or not user_input.strip():
        return False, "Please provide symptom description"
    
    if len(user_input) < min_length:
        return False, f"Input too short. Please provide at least {min_length} characters."
    
    if len(user_input) > max_length:
        return False, f"Input too long. Maximum {max_length} characters allowed."
    
    return True, ""
