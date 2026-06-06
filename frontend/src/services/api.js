import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const analyzeSymptoms = async (userInput, age = null, gender = null, medicalHistory = null) => {
  try {
    const response = await api.post('/analyze', {
      user_input: userInput,
      age,
      gender,
      medical_history: medicalHistory,
    });
    return response.data;
  } catch (error) {
    console.error('Error analyzing symptoms:', error);
    throw error;
  }
};

export const submitFeedback = async (feedback) => {
  try {
    const response = await api.post('/feedback', feedback);
    return response.data;
  } catch (error) {
    console.error('Error submitting feedback:', error);
    throw error;
  }
};

export const getFeedbackStats = async () => {
  try {
    const response = await api.get('/feedback/stats');
    return response.data;
  } catch (error) {
    console.error('Error fetching feedback stats:', error);
    throw error;
  }
};

export const getFeedbackPatterns = async () => {
  try {
    const response = await api.get('/feedback/patterns');
    return response.data;
  } catch (error) {
    console.error('Error fetching feedback patterns:', error);
    throw error;
  }
};

export const getSystemInfo = async () => {
  try {
    const response = await api.get('/info');
    return response.data;
  } catch (error) {
    console.error('Error fetching system info:', error);
    throw error;
  }
};

export const healthCheck = async () => {
  try {
    const response = await api.get('/health');
    return response.data;
  } catch (error) {
    console.error('Error health check:', error);
    throw error;
  }
};

export default api;
