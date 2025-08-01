import React, { useState, useEffect } from 'react';
import ApiKeyManager from '../components/ApiKeyManager';
import Chatbot from '../components/Chatbot';
import axios from 'axios';

function Dashboard() {
  const [status, setStatus] = useState('Checking...');

  useEffect(() => {
    axios.get('http://localhost:8000/api/status')
      .then(response => setStatus(response.data.status))
      .catch(() => setStatus('Error connecting to backend'));
  }, []);

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-blue-900 to-gray-900 text-white">
      {/* Header */}
      <div className="text-center py-12">
        <div className="inline-flex items-center justify-center w-16 h-16 bg-blue-600 rounded-full mb-6">
          <span className="text-2xl">🤖</span>
        </div>
        <h1 className="text-5xl font-bold bg-gradient-to-r from-blue-400 to-purple-400 bg-clip-text text-transparent mb-4">
          Otic RAG Chatbot Dashboard
        </h1>
        <p className="text-xl text-gray-300 mb-8">Intelligent AI Assistant for Otic Group</p>
        
        {/* Status Badge */}
        <div className="inline-flex items-center space-x-2">
          <span className="text-gray-300 font-medium">Backend Status:</span>
          <span className={`px-4 py-2 rounded-full text-sm font-semibold ${
            status === 'OK' 
              ? 'bg-green-500/20 text-green-400 border border-green-500/30' 
              : 'bg-red-500/20 text-red-400 border border-red-500/30'
          }`}>
            {status === 'OK' ? '✅ Connected' : '❌ Disconnected'}
          </span>
        </div>
      </div>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-6 pb-12">
        <div className="grid grid-cols-1 xl:grid-cols-2 gap-8">
          {/* API Key Management Card */}
          <div className="bg-white/5 backdrop-blur-sm rounded-2xl border border-white/10 p-8 shadow-2xl">
            <div className="flex items-center mb-6">
              <div className="w-10 h-10 bg-yellow-500/20 rounded-lg flex items-center justify-center mr-3">
                <span className="text-yellow-400 text-xl">🔑</span>
              </div>
              <h2 className="text-2xl font-bold text-white">API Key Management</h2>
            </div>
            <ApiKeyManager />
          </div>

          {/* Chatbot Card */}
          <div className="bg-white/5 backdrop-blur-sm rounded-2xl border border-white/10 p-8 shadow-2xl">
            <div className="flex items-center mb-6">
              <div className="w-10 h-10 bg-blue-500/20 rounded-lg flex items-center justify-center mr-3">
                <span className="text-blue-400 text-xl">💬</span>
              </div>
              <h2 className="text-2xl font-bold text-white">AI Assistant</h2>
            </div>
            <Chatbot />
          </div>
        </div>

        {/* Footer */}
        <div className="text-center mt-16 text-gray-400">
          <p className="text-sm">
            Powered by Google Gemini AI • Built with React & Tailwind CSS
          </p>
        </div>
      </div>
    </div>
  );
}

export default Dashboard;
