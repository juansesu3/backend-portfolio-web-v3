from pydantic import BaseModel, Field
from typing import Literal, List, Optional

Role = Literal["user", "assistant", "system"]
QuestionId = Literal["fit", "skills", "cases", "workflow"]


class ChatMessage(BaseModel):
    role: Role
    content: str = Field(..., min_length=1)


class ChatRequest(BaseModel):
    session_id: str | None = None
    question_id: Optional[QuestionId] = None
    messages: List[ChatMessage] = Field(..., min_length=1)


class ChatResponse(BaseModel):
    session_id: str
    answer: str
