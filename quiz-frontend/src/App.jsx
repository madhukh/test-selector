import React, { useState, useEffect } from 'react';
import { startQuiz, submitAnswer, captureLead, getResults } from './utils/api';
import SingleChoice from './components/SingleChoice';
import Dropdown from './components/Dropdown';
import LeadCaptureModal from './components/LeadCaptureModal';
import Results from './components/Results';

/**
 * Main Quiz App Component
 * Orchestrates the entire quiz flow
 */
function App() {
  const [state, setState] = useState({
    sessionId: null,
    question: null,
    loading: true,
    error: null,
    stage: 'quiz', // 'quiz' | 'leadCapture' | 'results'
    recommendations: null,
  });

  // Initialize quiz on mount
  useEffect(() => {
    initializeQuiz();
  }, []);

  const initializeQuiz = async () => {
    try {
      setState((s) => ({ ...s, loading: true, error: null }));

      const data = await startQuiz('student');

      setState((s) => ({
        ...s,
        sessionId: data.session_id,
        question: data.question,
        loading: false,
      }));
    } catch (error) {
      console.error('Failed to start quiz:', error);
      setState((s) => ({
        ...s,
        loading: false,
        error: 'Failed to load quiz. Please refresh the page.',
      }));
    }
  };

  const handleAnswer = async (answer) => {
    try {
      setState((s) => ({ ...s, loading: true, error: null }));

      const data = await submitAnswer(
        state.sessionId,
        state.question.id,
        answer
      );

      if (data.complete) {
        // Quiz complete - show lead capture modal
        setState((s) => ({
          ...s,
          loading: false,
          stage: 'leadCapture',
        }));
      } else {
        // Continue to next question
        setState((s) => ({
          ...s,
          question: data.question,
          loading: false,
        }));
      }
    } catch (error) {
      console.error('Failed to submit answer:', error);
      setState((s) => ({
        ...s,
        loading: false,
        error: 'Failed to submit answer. Please try again.',
      }));
    }
  };

  const handleLeadCapture = async (leadData) => {
    try {
      setState((s) => ({ ...s, loading: true, error: null }));

      // Capture lead
      await captureLead(state.sessionId, leadData);

      // Get results
      const resultsData = await getResults(state.sessionId);

      setState((s) => ({
        ...s,
        loading: false,
        stage: 'results',
        recommendations: resultsData.recommendations,
      }));
    } catch (error) {
      console.error('Failed to capture lead:', error);

      // Check if it's a validation error
      const errorMessage = error.message.includes('E.164')
        ? 'Phone number must be in E.164 format (e.g., +12025551234)'
        : 'Failed to process your information. Please try again.';

      setState((s) => ({
        ...s,
        loading: false,
        error: errorMessage,
      }));

      // Show error for 5 seconds then clear
      setTimeout(() => {
        setState((s) => ({ ...s, error: null }));
      }, 5000);
    }
  };

  const calculateProgress = () => {
    if (!state.question) return 0;
    const step = state.question.step || 1;
    const totalSteps = 12;
    return ((step - 1) / (totalSteps - 1)) * 100;
  };

  // Loading state
  if (state.loading && !state.question && state.stage === 'quiz') {
    return (
      <div className="quiz-container">
        <div className="quiz-header relative z-10">
          <h1 className="text-3xl font-semibold mb-2">
            Find Your Perfect English Test
          </h1>
          <p className="text-lg opacity-90">
            Get personalized recommendations in minutes
          </p>
        </div>
        <div className="quiz-content text-center">
          <div className="spinner"></div>
          <p className="mt-4 text-gray-600">Loading quiz...</p>
        </div>
      </div>
    );
  }

  // Error state
  if (state.error && !state.question) {
    return (
      <div className="quiz-container">
        <div className="quiz-header relative z-10">
          <h1 className="text-3xl font-semibold">TestSelector Quiz</h1>
        </div>
        <div className="quiz-content text-center">
          <div className="text-red-500 mb-4">⚠️ {state.error}</div>
          <button onClick={initializeQuiz} className="btn-primary max-w-xs mx-auto">
            Try Again
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="quiz-container">
      {/* Header */}
      <div className="quiz-header relative z-10">
        <h1 className="text-3xl font-semibold mb-2">
          Find Your Perfect English Test
        </h1>
        <p className="text-lg opacity-90">
          Get personalized recommendations based on your goals
        </p>
      </div>

      {/* Progress Bar */}
      {state.stage === 'quiz' && (
        <div className="quiz-progress">
          <div
            className="quiz-progress-fill"
            style={{ width: `${calculateProgress()}%` }}
          ></div>
        </div>
      )}

      {/* Quiz Stage */}
      {state.stage === 'quiz' && state.question && (
        <div className="quiz-content">
          {/* Step Indicator */}
          <div className="text-center mb-4">
            <span className="inline-block bg-gray-100 text-gray-600 text-sm font-medium px-4 py-2 rounded-full border border-gray-200">
              Question {state.question.step} of 12
            </span>
          </div>

          {/* Question */}
          <h2 className="quiz-question">{state.question.question}</h2>

          {/* Error Message */}
          {state.error && (
            <div className="bg-red-50 border-l-4 border-red-500 p-4 mb-4 rounded-r">
              <p className="text-red-700 text-sm">{state.error}</p>
            </div>
          )}

          {/* Render appropriate question type */}
          {renderQuestionType(state.question, handleAnswer, state.loading)}
        </div>
      )}

      {/* Lead Capture Stage */}
      {state.stage === 'leadCapture' && (
        <LeadCaptureModal onSubmit={handleLeadCapture} loading={state.loading} />
      )}

      {/* Results Stage */}
      {state.stage === 'results' && (
        <Results recommendations={state.recommendations} />
      )}
    </div>
  );
}

/**
 * Render the appropriate question component based on type
 */
function renderQuestionType(question, onAnswer, loading) {
  switch (question.type) {
    case 'single_choice':
      return <SingleChoice question={question} onAnswer={onAnswer} loading={loading} />;

    case 'dropdown':
      return <Dropdown question={question} onAnswer={onAnswer} loading={loading} />;

    case 'university_search':
      // Placeholder - you can enhance this later with autocomplete
      return (
        <div className="space-y-4">
          <p className="quiz-sub-question">{question.sub_question}</p>
          <input
            type="text"
            className="input-field"
            placeholder={question.placeholder || 'Enter universities...'}
            onKeyDown={(e) => {
              if (e.key === 'Enter') {
                onAnswer(e.target.value);
              }
            }}
            disabled={loading}
          />
          <button
            onClick={(e) => {
              const input = e.target.previousElementSibling;
              onAnswer(input.value);
            }}
            disabled={loading}
            className="btn-primary"
          >
            Continue
          </button>
          <button
            onClick={() => onAnswer('')}
            disabled={loading}
            className="btn-secondary"
          >
            Skip (I'll choose later)
          </button>
        </div>
      );

    case 'contact_form':
      // This shouldn't be reached - handled by leadCapture stage
      return <div>Contact form</div>;

    default:
      return (
        <div className="text-center text-gray-500">
          Unknown question type: {question.type}
        </div>
      );
  }
}

export default App;
