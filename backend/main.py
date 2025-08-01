from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from rag_module import chatbot

app = FastAPI()

# Allow CORS for local frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY_PATH = "api_key.txt"

class APIKeyRequest(BaseModel):
    api_key: str

@app.get("/api/api-key")
def get_api_key():
    if os.path.exists(API_KEY_PATH):
        with open(API_KEY_PATH, "r") as f:
            return {"api_key": f.read().strip()}
    return {"api_key": None}

@app.post("/api/api-key")
def set_api_key(req: APIKeyRequest):
    with open(API_KEY_PATH, "w") as f:
        f.write(req.api_key)
    chatbot.initialize()
    return {"message": "API key updated"}

@app.delete("/api/api-key")
def delete_api_key():
    if os.path.exists(API_KEY_PATH):
        os.remove(API_KEY_PATH)
        chatbot.initialize()
        return {"message": "API key removed"}
    raise HTTPException(status_code=404, detail="API key not found")

@app.get("/api/status")
def status():
    return {"status": "OK"}

class AskRequest(BaseModel):
    question: str
    conversation_history: list = []

@app.post("/api/ask")
def ask(req: AskRequest):
    return {"answer": chatbot.ask(req.question, req.conversation_history)}
