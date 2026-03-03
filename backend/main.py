from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

from backend.config import settings
from backend.db.database import engine
from backend.db import models
from backend.routers import chat, users, health

# Create all DB tables on startup
models.Base.metadata.create_all(bind=engine)

limiter = Limiter(key_func=get_remote_address, default_limits=[f"{settings.rate_limit_per_minute}/minute"])

app = FastAPI(
    title="Mental Health Support Bot",
    description="An empathetic AI companion for mental wellness conversations.",
    version="1.0.0",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(users.router)
app.include_router(chat.router)


@app.get("/")
async def root():
    return {
        "message": "Mental Health Support Bot API",
        "docs": "/docs",
        "health": "/health",
    }
