import React, { useState } from 'react';

/**
 * SingleChoice component for radio-button style questions
 * Used for: q0 (purpose), q2 (universities?), q8 (format), q9 (location), q10 (history)
 */
function SingleChoice({ question, onAnswer, loading }) {
  const [selected, setSelected] = useState(null);

  const handleSelect = (value) => {
    setSelected(value);
    // Auto-submit after selection (smooth UX)
    setTimeout(() => onAnswer(value), 300);
  };

  return (
    <div className="space-y-4">
      {question.sub_question && (
        <p className="quiz-sub-question">{question.sub_question}</p>
      )}

      <div className="space-y-3">
        {question.options.map((option) => (
          <button
            key={option.value}
            onClick={() => !option.disabled && handleSelect(option.value)}
            disabled={option.disabled || loading}
            className={`option-button ${selected === option.value ? 'selected' : ''} ${
              option.disabled ? 'opacity-50 cursor-not-allowed' : ''
            }`}
          >
            {option.icon && <span className="text-3xl mr-4">{option.icon}</span>}
            <div className="flex-1">
              <div className="font-semibold text-lg">{option.label}</div>
              {option.subtitle && (
                <div className="text-sm text-gray-600 mt-1">{option.subtitle}</div>
              )}
            </div>
          </button>
        ))}
      </div>

      {question.note && (
        <p className="text-sm text-gray-500 mt-4 text-center italic">
          {question.note}
        </p>
      )}

      {loading && (
        <div className="text-center mt-4">
          <div className="spinner"></div>
        </div>
      )}
    </div>
  );
}

export default SingleChoice;
