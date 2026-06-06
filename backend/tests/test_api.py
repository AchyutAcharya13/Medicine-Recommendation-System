"""
Tests for the Enhanced Medicine Recommendation System API
"""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import Mock, AsyncMock
import json

from backend.main import app
from backend.models.schemas import SymptomInput, UserFeedback


@pytest.fixture
def client():
    """Test client fixture"""
    return TestClient(app)


@pytest.fixture
def mock_orchestrator():
    """Mock orchestrator fixture"""
    mock_orch = Mock()
    mock_orch.analyze_symptoms = AsyncMock()
    return mock_orch


@pytest.fixture
def mock_feedback_store():
    """Mock feedback store fixture"""
    mock_store = Mock()
    mock_store.store_feedback = AsyncMock(return_value="test-feedback-id")
    mock_store.get_feedback_stats = AsyncMock(return_value={"total_feedback": 10})
    mock_store.get_feedback_patterns = AsyncMock(return_value=[])
    return mock_store


def test_health_check(client):
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data


def test_root_endpoint(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "Medicine Recommendation System API" in data["message"]
    assert "endpoints" in data


def test_system_info(client):
    """Test system info endpoint"""
    response = client.get("/info")
    assert response.status_code == 200
    data = response.json()
    assert "Enhanced Medicine Recommendation System" in data["system"]
    assert "enhancements" in data
    assert data["features"]["langgraph_orchestration"] is True
    assert data["features"]["tool_calling"] is True
    assert data["features"]["self_reflection"] is True
    assert data["features"]["feedback_learning"] is True


def test_analyze_symptoms_valid_input(client, monkeypatch, mock_orchestrator):
    """Test symptom analysis with valid input"""
    # Mock the global orchestrator
    monkeypatch.setattr("main.orchestrator", mock_orchestrator)

    # Mock response
    mock_response = {
        "symptoms": [{"name": "fever", "severity": "high"}],
        "diseases": [{"name": "flu", "confidence_score": 0.8}],
        "medicines": [{"name": "paracetamol", "dosage": "500mg"}],
        "confidence_score": 0.85,
        "chain_of_thought": "Analysis completed",
        "timestamp": "2024-01-01T00:00:00",
        "validation_status": {},
        "tool_usage": [],
        "self_reflection": "Good analysis"
    }
    mock_orchestrator.analyze_symptoms.return_value = mock_response

    request_data = {"user_input": "I have fever and cough"}
    response = client.post("/analyze", json=request_data)

    assert response.status_code == 200
    data = response.json()
    assert "symptoms" in data
    assert "diseases" in data
    assert "medicines" in data
    mock_orchestrator.analyze_symptoms.assert_called_once()


def test_analyze_symptoms_empty_input(client):
    """Test symptom analysis with empty input"""
    request_data = {"user_input": ""}
    response = client.post("/analyze", json=request_data)

    assert response.status_code == 400
    data = response.json()
    assert "cannot be empty" in data["detail"]


def test_submit_feedback(client, monkeypatch, mock_feedback_store):
    """Test feedback submission"""
    monkeypatch.setattr("main.feedback_store", mock_feedback_store)

    feedback_data = {
        "session_id": "test-session",
        "original_symptoms": [{"name": "fever"}],
        "original_diseases": [{"name": "flu"}],
        "original_medicines": [{"name": "aspirin"}],
        "corrected_symptoms": [{"name": "high fever"}],
        "feedback_text": "Better symptom description",
        "rating": 4
    }

    response = client.post("/feedback", json=feedback_data)

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "stored"
    assert "feedback_id" in data
    mock_feedback_store.store_feedback.assert_called_once()


def test_get_feedback_stats(client, monkeypatch, mock_feedback_store):
    """Test getting feedback statistics"""
    monkeypatch.setattr("main.feedback_store", mock_feedback_store)

    response = client.get("/feedback/stats")

    assert response.status_code == 200
    data = response.json()
    assert "total_feedback" in data
    mock_feedback_store.get_feedback_stats.assert_called_once()


def test_get_feedback_patterns(client, monkeypatch, mock_feedback_store):
    """Test getting feedback patterns"""
    monkeypatch.setattr("main.feedback_store", mock_feedback_store)

    response = client.get("/feedback/patterns")

    assert response.status_code == 200
    data = response.json()
    assert "patterns" in data
    mock_feedback_store.get_feedback_patterns.assert_called_once()


def test_analyze_without_orchestrator(client, monkeypatch):
    """Test analysis when orchestrator is not initialized"""
    monkeypatch.setattr("main.orchestrator", None)

    request_data = {"user_input": "fever"}
    response = client.post("/analyze", json=request_data)

    assert response.status_code == 500
    data = response.json()
    assert "not initialized" in data["detail"]


def test_feedback_without_store(client, monkeypatch):
    """Test feedback submission when store is not initialized"""
    monkeypatch.setattr("main.feedback_store", None)

    feedback_data = {"session_id": "test"}
    response = client.post("/feedback", json=feedback_data)

    assert response.status_code == 500
    data = response.json()
    assert "not initialized" in data["detail"]