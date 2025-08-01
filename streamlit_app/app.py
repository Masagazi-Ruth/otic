import streamlit as st
import requests

API_URL = "http://localhost:8000/api"

st.set_page_config(
    page_title="Otic RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Otic RAG Chatbot (Streamlit Demo)")

# Check backend status
try:
    status_resp = requests.get(f"{API_URL}/status", timeout=5)
    if status_resp.status_code == 200:
        st.success("✅ Backend connected successfully")
    else:
        st.error("❌ Backend connection failed")
except:
    st.error("❌ Cannot connect to backend. Make sure it's running on http://localhost:8000")

st.sidebar.header("🔑 API Key Management")

# API Key management
if st.sidebar.button("Get Current API Key"):
    try:
        resp = requests.get(f"{API_URL}/api-key")
        if resp.status_code == 200:
            api_data = resp.json()
            current_key = api_data.get("api_key")
            if current_key:
                st.sidebar.success(f"Current API Key: {current_key[:10]}...")
            else:
                st.sidebar.info("No API key set")
        else:
            st.sidebar.error("Error fetching API key")
    except Exception as e:
        st.sidebar.error(f"Error: {str(e)}")

new_key = st.sidebar.text_input("Set new API Key", type="password", placeholder="Enter your Google Gemini API key")
if st.sidebar.button("Set API Key"):
    if new_key.strip():
        try:
            resp = requests.post(f"{API_URL}/api-key", json={"api_key": new_key})
            if resp.status_code == 200:
                st.sidebar.success("✅ API key updated successfully!")
            else:
                st.sidebar.error(f"Error: {resp.text}")
        except Exception as e:
            st.sidebar.error(f"Error: {str(e)}")
    else:
        st.sidebar.warning("Please enter an API key")

if st.sidebar.button("Remove API Key"):
    try:
        resp = requests.delete(f"{API_URL}/api-key")
        if resp.status_code == 200:
            st.sidebar.success("✅ API key removed successfully!")
        else:
            st.sidebar.error(f"Error: {resp.text}")
    except Exception as e:
        st.sidebar.error(f"Error: {str(e)}")

st.header("Ask the Chatbot")
question = st.text_input("Your question:")
if st.button("Ask"):
    if question.strip():
        try:
            with st.spinner("Getting answer..."):
                resp = requests.post(f"{API_URL}/ask", json={"question": question})
                if resp.status_code == 200:
                    answer = resp.json().get("answer", "No answer received")
                    st.success("Answer:")
                    st.write(answer)
                else:
                    st.error(f"Error: {resp.status_code} - {resp.text}")
        except Exception as e:
            st.error(f"Error connecting to backend: {str(e)}")
    else:
        st.warning("Please enter a question!")
