from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.llm import generate_response

app = FastAPI()

# Temporary conversation storage
conversations: dict[str, list[dict[str, str]]] = {}


class ChatRequest(BaseModel):
    message: str
    customer_id: str
    conversation_id: str | None = None
    language: str | None = None


class ChatResponse(BaseModel):
    answer: str
    conversation_id: str


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    conversation_id = request.conversation_id or "default"

    if conversation_id not in conversations:
        conversations[conversation_id] = []

    messages = conversations[conversation_id]

    messages.append({
        "role": "user",
        "content": request.message
    })

    try:
        answer = generate_response(messages)

        messages.append({
            "role": "assistant",
            "content": answer
        })

        return ChatResponse(
            answer=answer,
            conversation_id=conversation_id
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to generate response"
        )
