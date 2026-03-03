from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    anthropic_api_key: str
    database_url: str = "sqlite:///./mentalhealth.db"
    secret_key: str = "change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24  # 24 hours
    rate_limit_per_minute: int = 20
    model: str = "claude-opus-4-6"
    max_tokens: int = 1024
    cors_origins: list[str] = ["http://localhost:5173", "http://localhost:3000"]


settings = Settings()
