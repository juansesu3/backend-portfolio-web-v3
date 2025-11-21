from fastapi import APIRouter, HTTPException
from app.models.chat import ChatRequest, ChatResponse
from app.services.chat_service import handle_chat

router = APIRouter()


@router.post("/message", response_model=ChatResponse)
async def send_message(payload: ChatRequest):
    try:
        response = await handle_chat(payload)
        return response
    except Exception as e:
        # Aquí luego podemos meter logging
        raise HTTPException(status_code=500, detail=str(e))
