import React, { useState } from 'react';
import TabButton from './components/TabButton';
import GenerateQuiz from './tabs/GenerateQuiz';
import History from './tabs/History';

function App() {
  const [activeTab, setActiveTab] = useState('generate');

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                🎓 AI Wiki Quiz Generator
              </h1>
              <p className="text-gray-600 mt-1">
                Generate intelligent quizzes from Wikipedia articles
              </p>
            </div>
            <div className="flex items-center gap-2">
              <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm font-medium">
                ✓ Online
              </span>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Tabs */}
        <div className="flex gap-3 mb-8">
          <TabButton
            label="Generate Quiz"
            isActive={activeTab === 'generate'}
            onClick={() => setActiveTab('generate')}
          />
          <TabButton
            label="History"
            isActive={activeTab === 'history'}
            onClick={() => setActiveTab('history')}
          />
        </div>

        {/* Tab Content */}
        <div className="transition-all duration-300">
          {activeTab === 'generate' ? <GenerateQuiz /> : <History />}
        </div>
      </main>

      {/* Footer */}
      <footer className="bg-white border-t border-gray-200 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <p className="text-center text-gray-600 text-sm">
            Powered by Gemini 2.5 Flash • Built with FastAPI & React
          </p>
        </div>
      </footer>
    </div>
  );
}

export default App;