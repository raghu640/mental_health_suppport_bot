import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import anthropic
from pathlib import Path

from backend.config import settings
from backend.db.database import get_db
from backend.db.models import User, Conversation, Message
from backend.middleware.auth import get_current_user
from backend.models.chat import ChatRequest, ChatResponse, ConversationHistoryResponse, ChatMessage
from backend.services.crisis_service import detect_crisis, append_crisis_resources
from backend.services.llm_service import _SYSTEM_PROMPT

router = APIRouter(prefix="/chat", tags=["chat"])

_anthropic = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key)


def _get_or_create_conversation(
    conversation_id: str | None,
    user: User,
    db: Session,
) -> Conversation:
    if conversation_id:
        conv = db.query(Conversation).filter(
            Conversation.id == conversation_id,
            Conversation.user_id == user.id,
        ).first()
        if not conv:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")
        return conv

    conv = Conversation(user_id=user.id)
    db.add(conv)
    db.flush()
    return conv


def _load_history(conversation: Conversation) -> list[dict]:
    return [{"role": m.role, "content": m.content} for m in conversation.messages]


@router.post("", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    conv = _get_or_create_conversation(body.conversation_id, user, db)
    history = _load_history(conv)

    crisis_in_input = detect_crisis(body.message)

    # Build messages for API call
    api_messages = [{"role": m["role"], "content": m["content"]} for m in history]
    api_messages.append({"role": "user", "content": body.message})

    async with _anthropic.messages.stream(
        model=settings.model,
        max_tokens=settings.max_tokens,
        system=_SYSTEM_PROMPT,
        thinking={"type": "adaptive"},
        messages=api_messages,
    ) as stream:
        final = await stream.get_final_message()

    reply = next(
        (block.text for block in final.content if block.type == "text"),
        "I'm here with you. Would you like to tell me more?",
    )

    crisis_detected = crisis_in_input or detect_crisis(reply)

    if crisis_in_input and "988" not in reply:
        reply = append_crisis_resources(reply)

    # Persist messages
    user_msg = Message(conversation_id=conv.id, role="user", content=body.message, crisis_flagged=crisis_in_input)
    bot_msg = Message(conversation_id=conv.id, role="assistant", content=reply, crisis_flagged=crisis_detected)
    db.add_all([user_msg, bot_msg])

    if crisis_detected:
        conv.crisis_flagged = True

    db.commit()

    return ChatResponse(
        reply=reply,
        conversation_id=conv.id,
        crisis_detected=crisis_detected,
    )


@router.get("/stream")
async def chat_stream(
    message: str,
    conversation_id: str | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """SSE endpoint that streams the Claude response token by token."""
    conv = _get_or_create_conversation(conversation_id, user, db)
    history = _load_history(conv)

    crisis_in_input = detect_crisis(message)
    api_messages = [{"role": m["role"], "content": m["content"]} for m in history]
    api_messages.append({"role": "user", "content": message})

    async def event_generator():
        collected = []
        async with _anthropic.messages.stream(
            model=settings.model,
            max_tokens=settings.max_tokens,
            system=_SYSTEM_PROMPT,
            thinking={"type": "adaptive"},
            messages=api_messages,
        ) as stream:
            async for text in stream.text_stream:
                collected.append(text)
                yield f"data: {text}\n\n"

        full_reply = "".join(collected)
        crisis_detected = crisis_in_input or detect_crisis(full_reply)

        if crisis_in_input and "988" not in full_reply:
            resources = "\n\n🆘 **If you're in crisis:** Call or text **988** | Text HOME to **741741**"
            yield f"data: {resources}\n\n"
            full_reply += resources

        user_msg = Message(conversation_id=conv.id, role="user", content=message, crisis_flagged=crisis_in_input)
        bot_msg = Message(conversation_id=conv.id, role="assistant", content=full_reply, crisis_flagged=crisis_detected)
        db.add_all([user_msg, bot_msg])
        if crisis_detected:
            conv.crisis_flagged = True
        db.commit()

        yield f"data: [DONE]\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")


@router.get("/{conversation_id}/history", response_model=ConversationHistoryResponse)
async def get_history(
    conversation_id: str,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    conv = db.query(Conversation).filter(
        Conversation.id == conversation_id,
        Conversation.user_id == user.id,
    ).first()
    if not conv:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Conversation not found")

    return ConversationHistoryResponse(
        conversation_id=conv.id,
        messages=[ChatMessage(role=m.role, content=m.content) for m in conv.messages],
    )


@router.get("", response_model=list[dict])
async def list_conversations(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    convs = db.query(Conversation).filter(Conversation.user_id == user.id).order_by(Conversation.updated_at.desc()).all()
    return [{"id": c.id, "created_at": str(c.created_at), "crisis_flagged": c.crisis_flagged} for c in convs]
