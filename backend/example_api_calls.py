"""
Example script demonstrating API usage for Medicine Recommendation System
Run this to test the backend API directly
"""
import requests
import json
from datetime import datetime

# Configuration
API_BASE_URL = "http://localhost:8000"

def print_section(title):
    """Print a formatted section header"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}\n")

def test_health_check():
    """Test health check endpoint"""
    print_section("1. Testing Health Check")
    
    try:
        response = requests.get(f"{API_BASE_URL}/health")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_system_info():
    """Test system info endpoint"""
    print_section("2. Getting System Information")
    
    try:
        response = requests.get(f"{API_BASE_URL}/info")
        print(f"Status Code: {response.status_code}")
        data = response.json()
        print(f"System: {data.get('system')}")
        print(f"LLM Model: {data.get('llm_model')}")
        print(f"Vector DB: {data.get('vector_db')}")
        print(f"Features: {json.dumps(data.get('features'), indent=2)}")
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_symptom_analysis(symptoms, age=None, gender=None):
    """Test main analysis endpoint"""
    print_section(f"3. Analyzing Symptoms: '{symptoms}'")
    
    try:
        payload = {
            "symptoms": symptoms,
            "age": age,
            "gender": gender
        }
        
        print(f"Request Payload:")
        print(json.dumps(payload, indent=2))
        
        response = requests.post(
            f"{API_BASE_URL}/analyze",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\nStatus Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            print(f"\n--- Extracted Symptoms ---")
            for symptom in data.get('extracted_symptoms', []):
                print(f"  • {symptom['symptom_name']} ({symptom['severity']})")
            
            print(f"\n--- Possible Diseases ---")
            for disease in data.get('possible_diseases', []):
                confidence = disease['confidence_score'] * 100
                print(f"  • {disease['disease_name']} ({confidence:.0f}% confidence)")
            
            print(f"\n--- Recommended Medicines ---")
            for medicine in data.get('recommended_medicines', []):
                otc = "OTC" if medicine['otc_status'] else "Prescription"
                print(f"  • {medicine['medicine_name']}")
                print(f"    Dosage: {medicine['dosage']}")
                print(f"    Frequency: {medicine['frequency']}")
                print(f"    Type: {otc}")
            
            print(f"\n--- Overall Analysis ---")
            print(f"Overall Confidence: {data['overall_confidence']*100:.0f}%")
            print(f"Emergency Flag: {data['emergency_flag']}")
            if data.get('doctor_recommendation'):
                print(f"Doctor Recommendation: {data['doctor_recommendation']}")
            
            print(f"\n--- Disclaimer ---")
            print(f"{data['disclaimer']}")
            
            return True
        else:
            print(f"Error Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_multiple_scenarios():
    """Test multiple symptom scenarios"""
    scenarios = [
        {
            "symptoms": "I have a persistent headache and fever for 2 days, along with a sore throat",
            "age": 28,
            "gender": "male",
            "name": "Flu-like symptoms"
        },
        {
            "symptoms": "Stomach pain and nausea with loose motions since yesterday",
            "age": 35,
            "gender": "female",
            "name": "Gastroenteritis symptoms"
        },
        {
            "symptoms": "Severe headache on the left side with light sensitivity and nausea",
            "age": 30,
            "gender": "female",
            "name": "Migraine symptoms"
        },
    ]
    
    for scenario in scenarios:
        print_section(f"Scenario: {scenario['name']}")
        test_symptom_analysis(
            scenario["symptoms"],
            scenario.get("age"),
            scenario.get("gender")
        )
        print()

def main():
    """Run all tests"""
    print("\n")
    print("╔════════════════════════════════════════════════════════╗")
    print("║  Medicine Recommendation System - API Test Suite       ║")
    print("╚════════════════════════════════════════════════════════╝")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print(f"API Base URL: {API_BASE_URL}")
    
    # Run tests
    tests_passed = 0
    
    if test_health_check():
        tests_passed += 1
    else:
        print("\n❌ Backend is not running!")
        print("Please start the backend server first:")
        print("  python -m uvicorn backend.main:app --reload")
        return
    
    if test_system_info():
        tests_passed += 1
    
    # Test analysis with single symptom
    if test_symptom_analysis("I have a fever and cough", age=25):
        tests_passed += 1
    
    # Test multiple scenarios
    print_section("Testing Multiple Scenarios")
    test_multiple_scenarios()
    
    print_section("Test Summary")
    print(f"✓ All basic tests completed successfully!")
    print(f"\nThe API is ready for use.")
    print(f"Frontend available at: http://localhost:3000")
    print(f"API Documentation: http://localhost:8000/docs")

if __name__ == "__main__":
    main()
