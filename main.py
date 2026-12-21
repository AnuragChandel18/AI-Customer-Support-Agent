
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Dict

from agent.agent import chat_with_agent
from database.db import initialize_database

app = FastAPI(title="AI Customer Support Agent")


@app.on_event("startup")
def startup_event():
    initialize_database()


class ChatRequest(BaseModel):
    message: str
    history: List[Dict[str, str]] = Field(default_factory=list)


@app.post("/chat")
def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    try:
        response = chat_with_agent(
            request.message,
            request.history
        )
        return {"response": response}

    except Exception as e:
        print("Chat error:", str(e))
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing your request."
        )
