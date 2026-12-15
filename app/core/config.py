from functools import lru_cache

from pydantic import PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "URL Shortener"
    environment: str = "development"
    debug: bool = True

    database_url: PostgresDsn
    test_database_url: PostgresDsn
    load_test_database_url: PostgresDsn
    refresh_token_expire_days: int
    access_token_expire_minutes: int
    secrete_key: str
    algorithm: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

@lru_cache()
def get_settings() -> Settings:
    return Settings()