/**
 * API utility functions for TestSelector Quiz
 * Communicates with FastAPI backend
 */

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1/quiz';

/**
 * Start a new quiz session
 * @param {string} personaType - 'student', 'immigrant', or 'professional'
 * @returns {Promise<{session_id: string, question: object}>}
 */
export async function startQuiz(personaType = 'student') {
  const response = await fetch(`${API_BASE}/start`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ persona_type: personaType }),
  });

  if (!response.ok) {
    throw new Error(`Failed to start quiz: ${response.statusText}`);
  }

  return response.json();
}

/**
 * Submit an answer and get the next question
 * @param {string} sessionId - Session identifier
 * @param {string} questionId - Current question ID
 * @param {any} answer - User's answer
 * @returns {Promise<{complete: boolean, question?: object, message?: string}>}
 */
export async function submitAnswer(sessionId, questionId, answer) {
  const response = await fetch(`${API_BASE}/question`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      session_id: sessionId,
      question_id: questionId,
      answer: answer,
    }),
  });

  if (!response.ok) {
    throw new Error(`Failed to submit answer: ${response.statusText}`);
  }

  return response.json();
}

/**
 * Capture user lead information
 * @param {string} sessionId - Session identifier
 * @param {object} leadData - { name, email, phone }
 * @returns {Promise<{success: boolean, message: string, user_id?: number}>}
 */
export async function captureLead(sessionId, leadData) {
  const response = await fetch(`${API_BASE}/capture-lead`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      session_id: sessionId,
      ...leadData,
    }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || `Failed to capture lead: ${response.statusText}`);
  }

  return response.json();
}

/**
 * Get quiz results and recommendations
 * @param {string} sessionId - Session identifier
 * @returns {Promise<{success: boolean, recommendations: object, user_responses: object}>}
 */
export async function getResults(sessionId) {
  const response = await fetch(`${API_BASE}/results`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ session_id: sessionId }),
  });

  if (!response.ok) {
    throw new Error(`Failed to get results: ${response.statusText}`);
  }

  return response.json();
}

/**
 * Validate E.164 phone number format
 * @param {string} phone - Phone number to validate
 * @returns {boolean} - True if valid E.164 format
 */
export function validateE164Phone(phone) {
  if (!phone || phone.trim() === '') return true; // Optional field
  const e164Pattern = /^\+[1-9]\d{1,14}$/;
  return e164Pattern.test(phone);
}

/**
 * Validate email format
 * @param {string} email - Email to validate
 * @returns {boolean} - True if valid email
 */
export function validateEmail(email) {
  const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return emailPattern.test(email);
}
