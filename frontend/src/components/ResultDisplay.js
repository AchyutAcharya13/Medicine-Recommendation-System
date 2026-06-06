import React, { useState } from 'react';
import { FiAlertTriangle, FiCheckCircle, FiTrendingUp, FiThumbsUp, FiThumbsDown, FiMessageSquare } from 'react-icons/fi';
import './ResultDisplay.css';

const ResultDisplay = ({ result, onFeedbackSubmit }) => {
  const [showFeedback, setShowFeedback] = useState(false);
  const [feedbackRating, setFeedbackRating] = useState(0);
  const [feedbackText, setFeedbackText] = useState('');
  const [corrections, setCorrections] = useState({
    symptoms: [],
    diseases: [],
    medicines: []
  });
  console.log("THIS IS WHAT PYTHON SENT:", result);
  if (!result) return null;


  const handleFeedbackSubmit = () => {
    const feedback = {
      session_id: Date.now().toString(),
      original_symptoms: result.symptoms || [],
      original_diseases: result.diseases || result.possible_diseases || [],
      original_medicines: result.medicines || result.recommended_medicines || [],
      corrected_symptoms: corrections.symptoms,
      corrected_diseases: corrections.diseases,
      corrected_medicines: corrections.medicines,
      feedback_text: feedbackText,
      rating: feedbackRating
    };

    onFeedbackSubmit(feedback);
    setShowFeedback(false);
  };

  // Handle both possible API response formats
  const displayDiseases = result.diseases || result.possible_diseases;
  const displayMedicines = result.medicines || result.recommended_medicines;

  return (
    <div className="result-container">
      {/* Enhanced Features Banner */}
      <div className="enhanced-banner">
        <FiCheckCircle className="enhanced-icon" />
        <span>Enhanced Analysis with LangGraph Orchestration & Self-Reflection</span>
      </div>

      {/* Disclaimer */}
      <div className="disclaimer-box">
        <FiAlertTriangle className="warning-icon" />
        <p>This system provides informational analysis only. Not a substitute for professional medical advice.</p>
      </div>

      {/* Emergency Alert */}
      {(result.validation_status?.emergency_detected || result.emergency_flag) && (
        <div className="emergency-alert">
          🚨 EMERGENCY SYMPTOMS DETECTED: Seek immediate medical attention
        </div>
      )}

      {/* Confidence Score */}
      {result.confidence_score && (
        <div className="confidence-section">
          <h3>Overall Confidence</h3>
          <div className="confidence-meter">
            <div
              className="confidence-bar"
              style={{ width: `${result.confidence_score * 100}%` }}
            />
          </div>
          <p className="confidence-text">
            {(result.confidence_score * 100).toFixed(1)}% Confidence
          </p>
        </div>
      )}

      {/* Extracted Symptoms */}
      {result.symptoms && result.symptoms.length > 0 && (
        <div className="section">
          <h3>🔍 Extracted Symptoms</h3>
          <div className="symptoms-list">
            {result.symptoms.map((symptom, idx) => (
              <div key={idx} className="symptom-item">
                <span className="symptom-name">{symptom.name}</span>
                <span className={`severity ${symptom.severity}`}>
                  {symptom.severity}
                </span>
                {symptom.duration && (
                  <span className="duration">{symptom.duration}</span>
                )}
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Possible Diseases */}
      {displayDiseases && displayDiseases.length > 0 && (
        <div className="section">
          <h3>🏥 Possible Conditions</h3>
          <div className="diseases-list">
            {displayDiseases.map((disease, idx) => (
              <div key={idx} className="disease-card">
                <div className="disease-header">
                  <h4>{disease.name || disease.disease_name}</h4>
                  <span className={`risk-level ${disease.risk_level}`}>
                    {disease.risk_level}
                  </span>
                </div>
                {disease.confidence_score && (
                  <div className="confidence-bar-small">
                    <div style={{ width: `${disease.confidence_score * 100}%` }} />
                  </div>
                )}
                <p className="description">{disease.description}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Recommended Medicines */}
      {displayMedicines && displayMedicines.length > 0 && (
        <div className="section">
          <h3>💊 Recommended Treatments</h3>
          <div className="medicines-list">
            {displayMedicines.map((medicine, idx) => (
              <div key={idx} className="medicine-card">
                <div className="medicine-header">
                  <h4>{medicine.name || medicine.medicine_name}</h4>
                  {medicine.otc_status && <span className="otc-badge">OTC</span>}
                </div>
                <div className="medicine-details">
                  <p><strong>Dosage:</strong> {medicine.dosage}</p>
                  <p><strong>Frequency:</strong> {medicine.frequency}</p>
                  <p><strong>Duration:</strong> {medicine.duration}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Doctor Recommendation */}
      {result.doctor_recommendation && !result.emergency_flag && (
        <div className="doctor-recommendation">
          <FiTrendingUp className="info-icon" />
          <p>{result.doctor_recommendation}</p>
        </div>
      )}

      {/* Feedback Section */}
      <div className="section">
        <div className="feedback-section">
          <button
            className="feedback-toggle"
            onClick={() => setShowFeedback(!showFeedback)}
          >
            <FiMessageSquare />
            {showFeedback ? 'Hide Feedback' : 'Provide Feedback'}
          </button>

          {showFeedback && (
            <div className="feedback-form">
              <h4>Help Improve the System</h4>
              <div className="rating-section">
                <label>Rate this analysis:</label>
                <div className="rating-stars">
                  {[1, 2, 3, 4, 5].map(star => (
                    <button
                      key={star}
                      className={`star ${feedbackRating >= star ? 'active' : ''}`}
                      onClick={() => setFeedbackRating(star)}
                    >
                      {star <= feedbackRating ? <FiThumbsUp /> : <FiThumbsDown />}
                    </button>
                  ))}
                </div>
              </div>
              <div className="feedback-textarea">
                <textarea
                  value={feedbackText}
                  onChange={(e) => setFeedbackText(e.target.value)}
                  placeholder="What was good? What could be improved?"
                  rows={4}
                />
              </div>
              <button
                className="submit-feedback"
                onClick={handleFeedbackSubmit}
                disabled={feedbackRating === 0}
              >
                Submit Feedback
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default ResultDisplay;