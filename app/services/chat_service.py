import uuid
from app.models.chat import ChatRequest, ChatResponse


async def handle_chat(request: ChatRequest) -> ChatResponse:
    # Generar o reutilizar session_id
    session_id = request.session_id or str(uuid.uuid4())

    last_user_message = request.messages[-1].content

    # Respuesta mock para probar el flujo (luego la sustituimos por LLM)
    answer = (
        "Hola, soy el asistente de Sebastián. "
        f"Recibí tu mensaje: «{last_user_message}». "
        "Pronto conectaré con el motor de IA para darte respuestas más profundas."
    )

    return ChatResponse(
        session_id=session_id,
        answer=answer,
    )
