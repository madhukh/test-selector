import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './styles.css';

/**
 * Entry point for TestSelector Quiz
 * Initializes React app and mounts to DOM
 */

// Wait for DOM to be ready
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initializeQuiz);
} else {
  initializeQuiz();
}

function initializeQuiz() {
  // Find the root element
  const rootElement = document.getElementById('testselector-quiz-root');

  if (!rootElement) {
    console.error(
      'TestSelector Quiz: Could not find root element #testselector-quiz-root'
    );
    return;
  }

  // Create React root and render app
  const root = ReactDOM.createRoot(rootElement);
  root.render(
    <React.StrictMode>
      <App />
    </React.StrictMode>
  );

  console.log('TestSelector Quiz initialized successfully');
}

// Expose version for debugging
if (typeof window !== 'undefined') {
  window.TestSelectorQuiz = {
    version: '1.0.0',
    initialized: true,
  };
}
