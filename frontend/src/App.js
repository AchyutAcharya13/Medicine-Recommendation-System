import React, { useState, useEffect } from 'react';
import SymptomInput from './components/SymptomInput';
import { healthCheck } from './services/api';
import './App.css';

function App() {
  const [status, setStatus] = useState('checking');

  useEffect(() => {
    healthCheck()
      .then(() => setStatus('ready'))
      .catch(() => setStatus('error'));
  }, []);

  return (
    <div className="app">
      <header className="header">
        <div className="header-content">
          <h1>🏥 AI Medicine Recommendation</h1>
          <p>Describe your symptoms and get instant AI-powered analysis with medicine recommendations</p>
          <span className={`system-status ${status}`}>
            {status === 'ready' && '✅ System Ready'}
            {status === 'checking' && '⏳ Connecting...'}
            {status === 'error' && '❌ Backend Offline'}
          </span>
        </div>
      </header>

      <main className="main-content">
        {status === 'error' ? (
          <div className="loading-container">
            <p>Backend is not running. Start it with:</p>
            <code>python -m uvicorn backend.main:app --reload --port 8000</code>
          </div>
        ) : (
          <SymptomInput />
        )}
      </main>

      <footer className="footer">
        <p>⚠️ For informational purposes only. Always consult a qualified healthcare professional.</p>
      </footer>
    </div>
  );
}

export default App;
