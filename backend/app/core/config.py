from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Cross-Border Fashion Research Agent"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    database_url: str = "postgresql+psycopg://postgres:postgres@127.0.0.1:55432/agent_ecommercial"
    llm_provider: str = "mock"
    search_provider: str = "mock"
    qwen_model: str = "qwen-plus"
    dashscope_api_key: str | None = None
    serpapi_engine: str = "google"
    serpapi_api_key: str | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
