from pydantic import BaseModel


class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None


class ChatResponse(BaseModel):
    reply: str
    conversation_id: str
    crisis_detected: bool = False


class ConversationHistoryResponse(BaseModel):
    conversation_id: str
    messages: list[ChatMessage]
