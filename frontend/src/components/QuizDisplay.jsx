import React from 'react';

const QuizDisplay = ({ quiz }) => {
  if (!quiz) return null;

  return (
    <div className="space-y-6">
      {/* Title */}
      <div className="text-center">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">{quiz.title}</h1>
        <p className="text-sm text-gray-500">
          Generated on {new Date(quiz.date_generated).toLocaleDateString()}
        </p>
      </div>

      {/* Summary Card */}
      <div className="bg-blue-50 border border-blue-200 rounded-xl p-6">
        <h2 className="text-lg font-semibold text-blue-900 mb-2">Summary</h2>
        <p className="text-gray-700 leading-relaxed">{quiz.summary}</p>
      </div>

      {/* Key Entities */}
      <div className="bg-white rounded-xl p-6 shadow-sm border border-gray-200">
        <h2 className="text-lg font-semibold text-gray-900 mb-3">Key Entities</h2>
        <div className="flex flex-wrap gap-2">
          {quiz.key_entities.map((entity, index) => (
            <span
              key={index}
              className="px-3 py-1.5 bg-purple-100 text-purple-700 rounded-full text-sm font-medium"
            >
              {entity}
            </span>
          ))}
        </div>
      </div>

      {/* Questions */}
      <div className="space-y-4">
        <h2 className="text-2xl font-bold text-gray-900">Quiz Questions</h2>
        {quiz.questions.map((q, index) => (
          <div
            key={index}
            className="bg-white rounded-xl p-6 shadow-sm border border-gray-200 hover:shadow-md transition-shadow duration-200"
          >
            <h3 className="text-lg font-semibold text-gray-900 mb-4">
              {index + 1}. {q.question}
            </h3>
            <div className="space-y-2">
              {q.options.map((option, optIndex) => (
                <div
                  key={optIndex}
                  className={`p-4 rounded-lg border-2 transition-all duration-200 ${
                    option === q.answer
                      ? 'bg-green-50 border-green-500 font-medium'
                      : 'bg-gray-50 border-gray-200 hover:border-gray-300'
                  }`}
                >
                  <span className="text-gray-700">{option}</span>
                  {option === q.answer && (
                    <span className="ml-2 text-green-600 font-semibold">✓ Correct</span>
                  )}
                </div>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default QuizDisplay;
