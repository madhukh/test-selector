import React, { useState } from 'react';

/**
 * Dropdown component for select-style questions
 * Used for: q1 (country), q4 (current country), q5 (city), q6 (budget), q7 (timeline)
 */
function Dropdown({ question, onAnswer, loading }) {
  const [selected, setSelected] = useState('');

  const handleChange = (e) => {
    const value = e.target.value;
    setSelected(value);
  };

  const handleSubmit = () => {
    if (selected) {
      onAnswer(selected);
    }
  };

  return (
    <div className="space-y-4">
      {question.sub_question && (
        <p className="quiz-sub-question">{question.sub_question}</p>
      )}

      <div className="relative">
        <select
          value={selected}
          onChange={handleChange}
          className={`dropdown-select ${selected ? 'selected' : ''}`}
          disabled={loading}
        >
          <option value="">
            {question.placeholder || 'Select an option...'}
          </option>
          {question.options.map((option) => {
            // Handle both {code, name} and {value, label} formats
            const value = option.code || option.value;
            const label = option.name || option.label;

            return (
              <option key={value} value={value}>
                {label}
              </option>
            );
          })}
        </select>

        {/* Custom dropdown arrow */}
        <div className="absolute right-4 top-1/2 transform -translate-y-1/2 pointer-events-none">
          <svg
            className="w-5 h-5 text-gray-500"
            fill="none"
            stroke="currentColor"
            viewBox="0 0 24 24"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M19 9l-7 7-7-7"
            />
          </svg>
        </div>
      </div>

      <button
        onClick={handleSubmit}
        disabled={!selected || loading}
        className="btn-primary mt-4"
      >
        {loading ? 'Loading...' : 'Continue'}
      </button>

      {question.optional && (
        <button
          onClick={() => onAnswer('')}
          disabled={loading}
          className="btn-secondary"
        >
          Skip (Optional)
        </button>
      )}
    </div>
  );
}

export default Dropdown;
