#!/usr/bin/env python3
"""
Test script to run the Otic RAG chatbot directly in the terminal
"""

import sys
import os

# Change to backend directory where the API key file is located
os.chdir('c:/Users/user/Desktop/otic/backend')

# Add the backend directory to Python path
sys.path.append('c:/Users/user/Desktop/otic/backend')

# Import the chatbot
from rag_module import chatbot

def test_chatbot():
    print("🤖 Otic RAG Chatbot - Terminal Test")
    print("=" * 50)
    
    # Test if chatbot is initialized
    if not chatbot.qa_chain:
        print("❌ Chatbot not initialized. Checking API key...")
        api_key = chatbot.load_api_key()
        if api_key:
            print(f"✅ API key found: {api_key[:10]}...")
            print("🔄 Reinitializing chatbot...")
            chatbot.initialize()
            if chatbot.qa_chain:
                print("✅ Chatbot initialized successfully!")
            else:
                print("❌ Failed to initialize chatbot")
                return
        else:
            print("❌ No API key found")
            return
    else:
        print("✅ Chatbot already initialized!")
    
    # Test questions
    test_questions = [
        "What is Otic?",
        "What services does Otic offer?",
        "How can I contact Otic?"
    ]
    
    print("\n🧪 Testing with sample questions:")
    print("=" * 50)
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n{i}. Question: {question}")
        print("🤖 Answer:")
        answer = chatbot.ask(question, [])  # Empty conversation history for test questions
        print(f"   {answer}")
        print("-" * 40)
    
    # Interactive mode with memory
    print("\n💬 Interactive Mode with Memory (type 'quit' to exit):")
    print("=" * 50)
    
    conversation_history = []
    
    while True:
        try:
            user_question = input("\n❓ Your question: ")
            
            if user_question.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye!")
                break
            
            if user_question.strip():
                print("🤖 Answer:")
                
                # Add user message to history
                user_message = {"type": "user", "content": user_question}
                conversation_history.append(user_message)
                
                # Get answer with conversation context
                answer = chatbot.ask(user_question, conversation_history)
                print(f"   {answer}")
                
                # Add AI response to history
                ai_message = {"type": "ai", "content": answer}
                conversation_history.append(ai_message)
                
                # Limit history to prevent memory overflow (keep last 10 messages)
                if len(conversation_history) > 10:
                    conversation_history = conversation_history[-10:]
                    
            else:
                print("⚠️  Please enter a question!")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    test_chatbot()
