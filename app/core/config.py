"""Application configuration.
"""

from pydantic_settings import BaseSettings
from pydantic import PostgresDsn, ConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env."""

    DATABASE_URL: PostgresDsn = "postgresql://postgres:postgres@db:5432/QnAdb"
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000

    model_config = ConfigDict(env_file=".env")


settings = Settings()