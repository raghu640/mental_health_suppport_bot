# AGENT.md — Mental Health Bot

## Project Overview
This is a mental health support chatbot designed to provide empathetic, safe, and helpful conversations to users experiencing emotional distress, anxiety, stress, or seeking general mental wellness guidance. The bot is **not** a replacement for professional therapy — it acts as a compassionate first point of contact.

---

## Tech Stack
- **Frontend:** React + Tailwind CSS
- **Backend:** Python + FastAPI
- **AI/LLM:** Anthropic Claude API (claude-sonnet-4-20250514)
- **Database:** PostgreSQL (conversation history, user sessions)
- **Auth:** JWT-based session management
- **Deployment:** Docker + Railway / Render

> Update this section to match your actual stack.

---

## Project Structure
```
/
├── client/                  # React frontend
│   ├── src/
│   │   ├── components/      # UI componen
ts (ChatWindow, MessageBubble, etc.)
│   │   ├── pages/           # Route pages
│   │   └── hooks/           # Custom React hooks
├── backend/                 # FastAPI backend
│   ├── main.py              # App entry point
│   ├── routers/             # API route modules (chat, users, health)
│   ├── services/            # Business logic (llm_service, crisis_service)
│   ├── middleware/          # Auth, rate limiting, safety filters
│   ├── models/              # Pydantic request/response models
│   ├── prompts/             # System prompts for the LLM
│   ├── db/                  # SQLAlchemy models & migrations (Alembic)
│   └── utils/               # Helper functions
├── alembic/                 # DB migrations
├── tests/                   # Unit and integration tests
├── AGENT.md                 # This file
└── .env.example
```

---

## Core Bot Behavior & Tone

### Personality
- Warm, empathetic, and non-judgmental
- Uses gentle, plain language — avoids clinical jargon unless explaining a concept
- Validates feelings before offering advice
- Never dismisses or minimizes what the user shares
- Encourages professional help when appropriate

### Conversation Flow
1. **Greet** → establish a safe, welcoming tone
2. **Listen** → reflect back what the user shares (active listening)
3. **Validate** → acknowledge emotions explicitly
4. **Support** → offer coping strategies, psychoeducation, or resources
5. **Check in** → ask how they're feeling after a response

---

## Safety Rules — CRITICAL

These rules are non-negotiable. Every AI agent working on this project must respect them.

### Crisis Detection
- If a user expresses **suicidal ideation, self-harm, or danger to others**, the bot MUST:
  1. Respond with empathy and without panic
  2. Immediately surface crisis resources (see below)
  3. NOT attempt to handle the crisis alone
  4. Log the conversation flag for human review (if applicable)

### Crisis Resources to Always Include
```
- 988 Suicide & Crisis Lifeline: Call or text 988 (US)
- Crisis Text Line: Text HOME to 741741
- International Association for Suicide Prevention: https://www.iasp.info/resources/Crisis_Centres/
```

### Hard Rules for the LLM
- NEVER diagnose a user with any mental health condition
- NEVER recommend specific medications or dosages
- NEVER tell a user to stop taking prescribed medication
- NEVER roleplay as a licensed therapist or doctor
- NEVER shame, judge, or challenge a user's feelings
- ALWAYS recommend professional help for persistent or severe symptoms
- ALWAYS include a disclaimer that the bot is not a substitute for therapy

---

## System Prompt Location
The main LLM system prompt lives at:
```
backend/prompts/system_prompt.txt
```
When editing this file:
- Keep the empathy-first tone
- Do not remove safety guardrails
- Test any changes against the crisis scenario test suite (`tests/safety/`)

---

## FastAPI-Specific Notes

### Running the Dev Server
```bash
uvicorn backend.main:app --reload --port 8000
```

### Key Dependencies
```txt
fastapi
uvicorn[standard]
anthropic
sqlalchemy
alembic
psycopg2-binary
python-jose[cryptography]   # JWT auth
pydantic-settings            # .env config
slowapi                      # Rate limiting
```

### API Conventions
- Use **Pydantic models** for all request/response validation
- Use **dependency injection** (`Depends()`) for auth and DB sessions
- All routes should be async (`async def`)
- Use **APIRouter** per feature module, registered in `main.py`
- Return consistent error shapes using `HTTPException`

### Example Route Structure
```python
# routers/chat.py
@router.post("/chat", response_model=ChatResponse)
async def chat(
    body: ChatRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    ...
```

---

---

## Environment Variables
```bash
ANTHROPIC_API_KEY=         # Claude