import React, { useState } from 'react';
import axios from 'axios';

function ApiKeyManager() {
  const [apiKey, setApiKey] = useState('');
  const [currentKey, setCurrentKey] = useState(null);
  const [message, setMessage] = useState('');

  const fetchApiKey = async () => {
    try {
      const response = await axios.get('http://localhost:8000/api/api-key');
      setCurrentKey(response.data.api_key);
      setMessage('API key fetched successfully');
    } catch (error) {
      setMessage('Error fetching API key');
    }
  };

  const updateApiKey = async () => {
    try {
      await axios.post('http://localhost:8000/api/api-key', { api_key: apiKey });
      setMessage('API key updated successfully');
      setApiKey('');
      fetchApiKey();
    } catch (error) {
      setMessage('Error updating API key');
    }
  };

  const removeApiKey = async () => {
    try {
      await axios.delete('http://localhost:8000/api/api-key');
      setMessage('API key removed successfully');
      setCurrentKey(null);
    } catch (error) {
      setMessage('Error removing API key');
    }
  };

  return (
    <div className="space-y-6">
      {/* Current API Key Display */}
      <div className="text-center">
        <p className="text-sm text-gray-400 mb-2">Current API Key</p>
        <div className="bg-gray-800/50 rounded-lg p-4 border border-gray-700">
          <span className="font-mono text-sm text-gray-300">
            {currentKey ? `${currentKey.substring(0, 15)}...` : 'No API key set'}
          </span>
        </div>
      </div>

      {/* API Key Input */}
      <div className="space-y-4">
        <input
          type="password"
          value={apiKey}
          onChange={(e) => setApiKey(e.target.value)}
          placeholder="Enter your Google Gemini API key"
          className="w-full px-4 py-3 bg-gray-800/50 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
        />
        
        {/* Action Buttons */}
        <div className="grid grid-cols-1 gap-3">
          <button 
            onClick={updateApiKey}
            disabled={!apiKey.trim()}
            className="w-full px-4 py-3 bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-700 hover:to-blue-800 disabled:from-gray-600 disabled:to-gray-700 disabled:cursor-not-allowed text-white rounded-lg font-medium transition-all duration-200 transform hover:scale-105"
          >
            {apiKey.trim() ? 'Update API Key' : 'Enter API Key'}
          </button>
          
          <div className="grid grid-cols-2 gap-3">
            <button 
              onClick={fetchApiKey}
              className="px-4 py-2 bg-green-600/20 hover:bg-green-600/30 text-green-400 border border-green-600/30 rounded-lg font-medium transition-all duration-200"
            >
              Fetch Current
            </button>
            <button 
              onClick={removeApiKey}
              className="px-4 py-2 bg-red-600/20 hover:bg-red-600/30 text-red-400 border border-red-600/30 rounded-lg font-medium transition-all duration-200"
            >
              Remove Key
            </button>
          </div>
        </div>
      </div>

      {/* Status Message */}
      {message && (
        <div className={`text-center p-3 rounded-lg text-sm font-medium ${
          message.includes('Error') 
            ? 'bg-red-500/20 text-red-400 border border-red-500/30' 
            : 'bg-green-500/20 text-green-400 border border-green-500/30'
        }`}>
          {message}
        </div>
      )}
    </div>
  );
}

export default ApiKeyManager;
