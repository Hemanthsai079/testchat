from fastapi import APIRouter
from src.schema import ChatRequest, ChatResponse
from src.chatbot import get_response

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return {"response": get_response(request.query)}
