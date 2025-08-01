import requests
from bs4 import BeautifulSoup
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain.chains import RetrievalQA
from langchain.schema import Document
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import os
import PyPDF2
from io import BytesIO

load_dotenv()

OTIC_WEBSITE = "https://www.oticgroup.net/about-us/"
PDF_SOURCE = os.getenv("PDF_SOURCE")

PROMPT_TEMPLATE = """
You are a helpful assistant for Otic organization. Answer the question based on the context provided and any conversation history.

Context: {context}

Question: {question}

Instructions:
- Answer based on the provided context and conversation history
- Be professional and friendly
- If you don't know something, say "I don't have enough information to answer that"
- Keep answers clear and concise
- If the question refers to something mentioned earlier in the conversation, acknowledge that connection
- Remember previous parts of the conversation when relevant

Be a little laid back in your tone, but still provide accurate information.
Never mention the terms document, file, context, website or PDF in your response.
Always ask if there anything else you can help with at the end of your answer.

Answer:"""

def extract_pdf_text(pdf_source):
    """Extract text from PDF file (local or URL)"""
    try:
        if pdf_source.startswith(('http://', 'https://')):
            response = requests.get(pdf_source, timeout=30)
            pdf_file = BytesIO(response.content)
        else:
            pdf_file = open(pdf_source, 'rb')
        
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        
        if not pdf_source.startswith(('http://', 'https://')):
            pdf_file.close()
        
        return text.strip()
    
    except Exception as e:
        print(f"Error reading PDF: {str(e)}")
        return ""

class RAGChatbot:
    def __init__(self):
        self.api_key_path = "api_key.txt"
        self.llm = None
        self.embeddings = None
        self.vectorstore = None
        self.qa_chain = None
        self.initialize()

    def load_api_key(self):
        if os.path.exists(self.api_key_path):
            with open(self.api_key_path, "r") as f:
                return f.read().strip()
        return None

    def initialize(self):
        api_key = self.load_api_key()
        if not api_key:
            print("No API key found. Please set one using the API.")
            return

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=api_key
        )

        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key=api_key
        )

        # Scrape website
        response = requests.get(OTIC_WEBSITE, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()
        website_text = soup.get_text()
        website_text = ' '.join(website_text.split())

        # Extract PDF text
        pdf_text = ""
        if PDF_SOURCE:
            pdf_text = extract_pdf_text(PDF_SOURCE)

        # Create documents
        documents = []
        if website_text:
            documents.append(Document(page_content=website_text, metadata={"source": "website"}))
        if pdf_text:
            documents.append(Document(page_content=pdf_text, metadata={"source": "pdf"}))

        # Split text
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        text_chunks = text_splitter.split_documents(documents)

        # Create vectorstore
        self.vectorstore = Chroma.from_documents(documents=text_chunks, embedding=self.embeddings)

        # Setup QA chain
        prompt = PromptTemplate(template=PROMPT_TEMPLATE, input_variables=["context", "question"])
        retriever = self.vectorstore.as_retriever(search_kwargs={"k": 3})
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            chain_type_kwargs={"prompt": prompt}
        )

    def ask(self, question, conversation_history=None):
        if not self.qa_chain:
            return "Chatbot not initialized. Please set an API key."
        
        try:
            # Build context from conversation history
            context_from_history = ""
            if conversation_history:
                # Get the last few exchanges for context (limit to avoid token overflow)
                recent_history = conversation_history[-6:]  # Last 6 messages (3 exchanges)
                context_parts = []
                
                for msg in recent_history:
                    if msg.get('type') == 'user':
                        context_parts.append(f"User: {msg.get('content', '')}")
                    elif msg.get('type') == 'ai':
                        context_parts.append(f"Assistant: {msg.get('content', '')}")
                
                if context_parts:
                    context_from_history = "\n".join(context_parts) + "\n\n"
            
            # Enhance the question with conversation context
            enhanced_question = question
            if context_from_history:
                enhanced_question = f"""Previous conversation context:
{context_from_history}

Current question: {question}

Please consider the conversation history when answering the current question. If the question refers to something mentioned earlier, use that context to provide a more relevant answer."""
            
            result = self.qa_chain.invoke({"query": enhanced_question})
            return result["result"]
        except Exception as e:
            return f"Error: {str(e)}"

# Global instance
chatbot = RAGChatbot()
