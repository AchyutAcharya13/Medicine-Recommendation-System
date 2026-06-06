import React, { useState } from 'react';
import { FiSend, FiLoader } from 'react-icons/fi';
import { analyzeSymptoms, submitFeedback } from '../services/api';
import ResultDisplay from './ResultDisplay';
import './SymptomInput.css';

const SymptomInput = () => {
  const [userInput, setUserInput] = useState('');
  const [age, setAge] = useState('');
  const [gender, setGender] = useState('');
  const [medicalHistory, setMedicalHistory] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [feedbackSubmitted, setFeedbackSubmitted] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!userInput.trim()) {
      setError('Please describe your symptoms');
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);
    setFeedbackSubmitted(false);

    try {
      const analysisResult = await analyzeSymptoms(
        userInput,
        age ? parseInt(age) : null,
        gender || null,
        medicalHistory ? medicalHistory.split(',').map(item => item.trim()) : null
      );
      setResult(analysisResult);
    } catch (err) {
      setError(err.response?.data?.detail || 'Error analyzing symptoms. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleFeedbackSubmit = async (feedback) => {
    try {
      await submitFeedback(feedback);
      setFeedbackSubmitted(true);
      // Show success message briefly
      setTimeout(() => setFeedbackSubmitted(false), 3000);
    } catch (err) {
      console.error('Failed to submit feedback:', err);
      // Could show error message to user
    }
  };

  const handleClear = () => {
    setUserInput('');
    setAge('');
    setGender('');
    setMedicalHistory('');
    setResult(null);
    setError(null);
    setFeedbackSubmitted(false);
  };

  return (
    <div className="symptom-container">
      <div className="input-section">
        <form onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="symptoms">Describe Your Symptoms</label>
            <textarea
              id="symptoms"
              value={userInput}
              onChange={(e) => setUserInput(e.target.value)}
              placeholder="e.g., I have a headache and fever since 2 days..."
              rows="5"
              disabled={loading}
            />
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="age">Age (Optional)</label>
              <input
                id="age"
                type="number"
                value={age}
                onChange={(e) => setAge(e.target.value)}
                placeholder="Enter your age"
                min="1"
                max="120"
                disabled={loading}
              />
            </div>

            <div className="form-group">
              <label htmlFor="gender">Gender (Optional)</label>
              <select
                id="gender"
                value={gender}
                onChange={(e) => setGender(e.target.value)}
                disabled={loading}
              >
                <option value="">Select gender</option>
                <option value="male">Male</option>
                <option value="female">Female</option>
                <option value="other">Other</option>
              </select>
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="medicalHistory">Medical History (Optional)</label>
            <input
              id="medicalHistory"
              type="text"
              value={medicalHistory}
              onChange={(e) => setMedicalHistory(e.target.value)}
              placeholder="e.g., diabetes, hypertension (comma-separated)"
              disabled={loading}
            />
          </div>

          <div className="button-group">
            <button
              type="submit"
              className="submit-btn"
              disabled={loading}
            >
              {loading ? (
                <>
                  <FiLoader className="spinner" />
                  Analyzing...
                </>
              ) : (
                <>
                  <FiSend />
                  Analyze Symptoms
                </>
              )}
            </button>

            <button
              type="button"
              className="clear-btn"
              onClick={handleClear}
              disabled={loading}
            >
              Clear
            </button>
          </div>
        </form>

        {error && (
          <div className="error-message">
            ❌ {error}
          </div>
        )}

        {feedbackSubmitted && (
          <div className="success-message">
            ✅ Thank you for your feedback! It helps improve the system.
          </div>
        )}
      </div>

      {result && <ResultDisplay result={result} onFeedbackSubmit={handleFeedbackSubmit} />}
    </div>
  );
};

export default SymptomInput;
