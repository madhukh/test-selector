import React, { useState } from 'react';

/**
 * Results component - displays test recommendations
 * Shows detailed recommendations from the backend
 */
function Results({ recommendations }) {
  if (!recommendations) {
    return (
      <div className="quiz-content">
        <div className="text-center">
          <div className="spinner"></div>
          <p className="mt-4 text-gray-600">Loading recommendations...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="quiz-content">
      <h2 className="text-3xl font-bold text-gray-900 mb-6 text-center">
        Your Personalized Test Recommendations
      </h2>

      {recommendations.detailed_recommendations &&
      recommendations.detailed_recommendations.length > 0 ? (
        <EnhancedResults recommendations={recommendations} />
      ) : (
        <SimpleResults recommendations={recommendations} />
      )}
    </div>
  );
}

/**
 * Enhanced results with detailed recommendations
 */
function EnhancedResults({ recommendations }) {
  return (
    <div className="space-y-6">
      {recommendations.detailed_recommendations.map((test, index) => (
        <TestCard key={test.test_name} test={test} rank={index + 1} />
      ))}

      {recommendations.notes && recommendations.notes.length > 0 && (
        <div className="bg-blue-50 border-l-4 border-brand-blue p-4 rounded-r-xl mt-8">
          <h4 className="font-semibold text-brand-navy mb-2">
            💡 Helpful Notes
          </h4>
          <ul className="space-y-1">
            {recommendations.notes.map((note, index) => (
              <li key={index} className="text-sm text-gray-700">
                {note}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

/**
 * Individual test card with expandable details
 */
function TestCard({ test, rank }) {
  const [expanded, setExpanded] = useState(false);
  const isTopChoice = rank === 1;

  return (
    <div
      className={`bg-white rounded-xl border-2 p-6 transition-all ${
        isTopChoice
          ? 'border-brand-green bg-green-50'
          : 'border-gray-200 hover:border-brand-blue'
      }`}
    >
      {/* Header */}
      <div className="flex items-start justify-between mb-4">
        <div>
          <div className="flex items-center gap-2 mb-2">
            {isTopChoice && (
              <span className="bg-brand-green text-white text-xs font-bold px-2 py-1 rounded">
                BEST MATCH
              </span>
            )}
            <span className="text-gray-500 text-sm">#{rank}</span>
          </div>
          <h3 className="text-2xl font-bold text-gray-900">
            {test.test_name}
          </h3>
          <p className="text-sm text-gray-600">{test.full_name}</p>
        </div>
        <div className="text-right">
          <div className="text-2xl font-bold text-brand-blue">
            ${test.estimated_cost}
          </div>
          <div className="text-xs text-gray-500">Cost</div>
        </div>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-3 gap-4 mb-4">
        <div className="text-center p-3 bg-gray-50 rounded-lg">
          <div className="text-yellow-500 text-lg">
            {'★'.repeat(test.difficulty_level)}
          </div>
          <div className="text-xs text-gray-600 mt-1">Difficulty</div>
        </div>
        <div className="text-center p-3 bg-gray-50 rounded-lg">
          <div className="text-sm font-semibold text-gray-900">
            {test.preparation_time?.split(' ')[0] || '2-4 weeks'}
          </div>
          <div className="text-xs text-gray-600 mt-1">Prep Time</div>
        </div>
        <div className="text-center p-3 bg-gray-50 rounded-lg">
          <div className="text-sm font-semibold text-gray-900">
            {Math.round(test.confidence * 100)}%
          </div>
          <div className="text-xs text-gray-600 mt-1">Match Score</div>
        </div>
      </div>

      {/* Reasoning */}
      {test.reasoning && test.reasoning.length > 0 && (
        <div className="mb-4">
          <p className="text-sm text-gray-700">
            <strong>Why we recommend this:</strong>{' '}
            {test.reasoning.slice(0, 2).join('. ')}.
          </p>
        </div>
      )}

      {/* Partner Services */}
      {test.partner_services && test.partner_services.length > 0 && (
        <div className="flex flex-wrap gap-2 mb-4">
          {test.partner_services.slice(0, 2).map((service, idx) => (
            <a
              key={idx}
              href={service.service_url}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-block px-4 py-2 bg-brand-blue text-white text-sm font-semibold rounded-lg hover:bg-brand-blue-dark transition-colors"
            >
              {service.call_to_action}
            </a>
          ))}
        </div>
      )}

      {/* Expand/Collapse Button */}
      <button
        onClick={() => setExpanded(!expanded)}
        className="text-brand-blue text-sm font-medium hover:underline"
      >
        {expanded ? '▲ Show Less' : '▼ Show Details'}
      </button>

      {/* Expanded Details */}
      {expanded && (
        <div className="mt-4 pt-4 border-t space-y-4">
          {/* Pros */}
          {test.pros && test.pros.length > 0 && (
            <div>
              <h4 className="font-semibold text-brand-green mb-2">
                ✓ Advantages
              </h4>
              <ul className="space-y-1">
                {test.pros.map((pro, idx) => (
                  <li key={idx} className="text-sm text-gray-700 flex">
                    <span className="text-brand-green mr-2">•</span>
                    <span>{pro}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}

          {/* Cons */}
          {test.cons && test.cons.length > 0 && (
            <div>
              <h4 className="font-semibold text-orange-600 mb-2">
                ⚠ Considerations
              </h4>
              <ul className="space-y-1">
                {test.cons.map((con, idx) => (
                  <li key={idx} className="text-sm text-gray-700 flex">
                    <span className="text-orange-600 mr-2">•</span>
                    <span>{con}</span>
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

/**
 * Simple results fallback
 */
function SimpleResults({ recommendations }) {
  return (
    <div className="space-y-4">
      <div className="bg-white rounded-xl border-2 border-gray-200 p-6">
        <h3 className="text-xl font-bold text-gray-900 mb-4">
          Recommended Tests
        </h3>
        <div className="space-y-2">
          {recommendations.recommended_tests.map((test, index) => (
            <div
              key={index}
              className="flex items-center p-3 bg-gray-50 rounded-lg"
            >
              <span className="font-semibold text-brand-blue mr-2">
                {index + 1}.
              </span>
              <span className="text-gray-900">{test}</span>
            </div>
          ))}
        </div>
      </div>

      {recommendations.reasoning && (
        <div className="bg-blue-50 p-4 rounded-xl">
          <p className="text-sm text-gray-700">{recommendations.reasoning}</p>
        </div>
      )}
    </div>
  );
}

export default Results;
