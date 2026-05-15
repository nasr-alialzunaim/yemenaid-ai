from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "YemenAid AI"
    app_env: str = "development"
    database_url: str = "sqlite:///./yemenaid_ai.db"
    openai_api_key: str = ""
    use_openai: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()
