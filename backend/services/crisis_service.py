"""
Crisis detection service.

Scans user messages for indicators of suicidal ideation, self-harm, or
danger to others and returns structured crisis metadata.
"""

import re

# Keyword sets for detection tiers
_CRISIS_PATTERNS = [
    r"\bsuicid",
    r"\bkill\s+(my)?self\b",
    r"\bend\s+(my\s+)?life\b",
    r"\bwant\s+to\s+die\b",
    r"\bdon'?t\s+want\s+to\s+(be\s+)?alive\b",
    r"\bself.?harm\b",
    r"\bcut(ting)?\s+(my)?self\b",
    r"\boverdose\b",
    r"\bhurt\s+(my)?self\b",
    r"\bno\s+reason\s+to\s+(live|go\s+on)\b",
    r"\bgoodbye\s+(forever|cruel\s+world)\b",
    r"\bnobody\s+(would\s+)?(care|miss)\s+(if\s+I\s+(died|was\s+gone))\b",
]

_COMPILED = [re.compile(p, re.IGNORECASE) for p in _CRISIS_PATTERNS]

CRISIS_RESOURCES = """
---
🆘 **If you're in crisis, please reach out immediately:**

- **988 Suicide & Crisis Lifeline** — Call or text **988** (US, 24/7)
- **Crisis Text Line** — Text **HOME** to **741741**
- **International resources** — https://www.iasp.info/resources/Crisis_Centres/

You don't have to face this alone. These counselors are trained to help.
---
"""


def detect_crisis(text: str) -> bool:
    """Return True if the text contains crisis indicators."""
    return any(pattern.search(text) for pattern in _COMPILED)


def append_crisis_resources(reply: str) -> str:
    """Append crisis resources to the bot's reply."""
    return reply + "\n\n" + CRISIS_RESOURCES
