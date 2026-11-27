from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ChatRequest(BaseModel):
    message: str
    customer_id: str
    conversation_id: str | None = None
    language: str | None = None


class ChatResponse(BaseModel):
    answer: str
    conversation_id: str | None = None


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return ChatResponse(
        answer=f"Received your message: {request.message}",
        conversation_id=request.conversation_id
    )
