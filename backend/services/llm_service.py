"""
LLM service — wraps the Anthropic Claude API.

Uses claude-opus-4-6 with adaptive thinking and streaming.
"""

import anthropic
from pathlib import Path

from backend.config import settings
from backend.services.crisis_service import detect_crisis, append_crisis_resources

_client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key)

_SYSTEM_PROMPT = (
    Path(__file__).parent.parent / "prompts" / "system_prompt.txt"
).read_text()


def _build_messages(history: list[dict], user_message: str) -> list[dict]:
    """Combine stored history with the new user message."""
    messages = [{"role": m["role"], "content": m["content"]} for m in history]
    messages.append({"role": "user", "content": user_message})
    return messages


async def get_reply(
    user_message: str,
    history: list[dict] | None = None,
) -> tuple[str, bool]:
    """
    Call Claude and return (reply_text, crisis_detected).

    Uses streaming + get_final_message() to prevent timeout on long responses.
    Adaptive thinking is enabled via thinking={type: adaptive}.
    """
    history = history or []
    messages = _build_messages(history, user_message)

    crisis_in_input = detect_crisis(user_message)

    async with _client.messages.stream(
        model=settings.model,
        max_tokens=settings.max_tokens,
        system=_SYSTEM_PROMPT,
        thinking={"type": "adaptive"},
        messages=messages,
    ) as stream:
        final = await stream.get_final_message()

    reply = next(
        (block.text for block in final.content if block.type == "text"),
        "I'm here with you. Could you tell me more about what you're experiencing?",
    )

    crisis_in_reply = detect_crisis(reply)
    crisis_detected = crisis_in_input or crisis_in_reply

    if crisis_in_input and CRISIS_RESOURCES_MARKER not in reply:
        reply = append_crisis_resources(reply)

    return reply, crisis_detected


CRISIS_RESOURCES_MARKER = "988 Suicide"
