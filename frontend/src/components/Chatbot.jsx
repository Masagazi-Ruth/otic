import React, { useState } from 'react';
import axios from 'axios';

function Chatbot() {
  const [question, setQuestion] = useState('');
  const [conversation, setConversation] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const askQuestion = async () => {
    if (!question.trim()) return;
    
    setLoading(true);
    setError('');
    
    // Add user message to conversation
    const userMessage = { type: 'user', content: question, timestamp: new Date() };
    setConversation(prev => [...prev, userMessage]);
    
    const currentQuestion = question;
    setQuestion(''); // Clear input immediately
    
    try {
      const res = await axios.post('http://localhost:8000/api/ask', { 
        question: currentQuestion,
        conversation_history: conversation // Send conversation history
      });
      
      // Add AI response to conversation
      const aiMessage = { type: 'ai', content: res.data.answer, timestamp: new Date() };
      setConversation(prev => [...prev, aiMessage]);
    } catch (err) {
      setError('Error getting response from chatbot');
      // Remove the user message if there was an error
      setConversation(prev => prev.slice(0, -1));
    }
    setLoading(false);
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !loading && question.trim()) {
      askQuestion();
    }
  };

  const clearConversation = () => {
    setConversation([]);
    setError('');
  };

  const quickQuestions = [
    "What is Otic?",
    "What services does Otic offer?",
    "How can I contact Otic?"
  ];

  return (
    <div className="space-y-6">
      {/* Conversation History */}
      <div className="min-h-[400px] max-h-[400px] overflow-y-auto space-y-4 bg-gray-800/30 rounded-lg p-4 border border-gray-700">
        {conversation.length === 0 ? (
          <div className="text-center py-16">
            <div className="w-16 h-16 bg-blue-500/20 rounded-full flex items-center justify-center mx-auto mb-4">
              <span className="text-blue-400 text-2xl">💭</span>
            </div>
            <p className="text-gray-400 text-lg mb-2">Ready to help!</p>
            <p className="text-gray-500 text-sm">Ask me anything about Otic Group and I'll remember our conversation.</p>
          </div>
        ) : (
          conversation.map((message, index) => (
            <div key={index} className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div className={`max-w-[80%] p-4 rounded-lg ${
                message.type === 'user' 
                  ? 'bg-blue-600/20 border border-blue-500/30 text-blue-100' 
                  : 'bg-green-600/20 border border-green-500/30 text-green-100'
              }`}>
                <div className="flex items-start gap-3">
                  <div className={`w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 ${
                    message.type === 'user' ? 'bg-blue-500/20' : 'bg-green-500/20'
                  }`}>
                    <span className="text-sm">
                      {message.type === 'user' ? '👤' : '🤖'}
                    </span>
                  </div>
                  <div className="flex-1">
                    <p className={`font-semibold mb-1 text-sm ${
                      message.type === 'user' ? 'text-blue-400' : 'text-green-400'
                    }`}>
                      {message.type === 'user' ? 'You' : 'AI Assistant'}
                    </p>
                    <div className="whitespace-pre-wrap leading-relaxed">
                      {message.content}
                    </div>
                    <p className="text-xs text-gray-500 mt-2">
                      {message.timestamp.toLocaleTimeString()}
                    </p>
                  </div>
                </div>
              </div>
            </div>
          ))
        )}
        
        {loading && (
          <div className="flex justify-start">
            <div className="max-w-[80%] p-4 rounded-lg bg-green-600/20 border border-green-500/30">
              <div className="flex items-center gap-3">
                <div className="w-8 h-8 bg-green-500/20 rounded-full flex items-center justify-center">
                  <span className="text-sm">🤖</span>
                </div>
                <div className="flex items-center gap-2">
                  <div className="animate-spin w-4 h-4 border-2 border-green-400 border-t-transparent rounded-full"></div>
                  <span className="text-green-400">AI is thinking...</span>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Error Message */}
      {error && (
        <div className="bg-gradient-to-br from-red-500/10 to-red-600/10 border border-red-500/20 rounded-lg p-4 backdrop-blur-sm">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 bg-red-500/20 rounded-full flex items-center justify-center">
              <span className="text-red-400 text-sm">⚠️</span>
            </div>
            <div className="text-red-300">{error}</div>
          </div>
        </div>
      )}

      {/* Chat Input */}
      <div className="flex gap-3">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask a question about Otic..."
          className="flex-1 px-4 py-3 bg-gray-800/50 border border-gray-600 rounded-lg text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-green-500 focus:border-transparent transition-all"
          onKeyPress={handleKeyPress}
          disabled={loading}
        />
        <button
          onClick={askQuestion}
          disabled={loading || !question.trim()}
          className="px-6 py-3 bg-gradient-to-r from-green-600 to-green-700 hover:from-green-700 hover:to-green-800 disabled:from-gray-600 disabled:to-gray-700 disabled:cursor-not-allowed text-white rounded-lg font-medium transition-all duration-200 transform hover:scale-105 flex items-center gap-2"
        >
          {loading ? (
            <>
              <div className="animate-spin w-4 h-4 border-2 border-white border-t-transparent rounded-full"></div>
              Thinking...
            </>
          ) : (
            <>
              <span>💬</span>
              Ask
            </>
          )}
        </button>
      </div>

      {/* Controls */}
      <div className="flex justify-between items-center">
        {/* Quick Questions */}
        <div className="space-y-2">
          <p className="text-sm text-gray-400">Quick questions:</p>
          <div className="flex flex-wrap gap-2">
            {quickQuestions.map((q, index) => (
              <button
                key={index}
                onClick={() => setQuestion(q)}
                disabled={loading}
                className="px-3 py-2 bg-gray-700/50 hover:bg-gray-600/50 disabled:opacity-50 text-gray-300 text-sm rounded-lg border border-gray-600/50 transition-all duration-200 hover:border-blue-500/50"
              >
                {q}
              </button>
            ))}
          </div>
        </div>

        {/* Clear Button */}
        {conversation.length > 0 && (
          <button
            onClick={clearConversation}
            className="px-4 py-2 bg-red-600/20 hover:bg-red-600/30 text-red-400 border border-red-600/30 rounded-lg font-medium transition-all duration-200 text-sm"
          >
            🗑️ Clear Chat
          </button>
        )}
      </div>
    </div>
  );
}

export default Chatbot;
