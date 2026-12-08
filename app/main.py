from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.llm import generate_response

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

    try:
        answer = generate_response(request.message)

        return ChatResponse(
            answer=answer,
            conversation_id=request.conversation_id
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail="Failed to generate response"
        )
