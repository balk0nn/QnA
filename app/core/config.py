"""Application configuration.
"""

from pydantic import BaseSettings, PostgresDsn


class Settings(BaseSettings):
    """Application settings loaded from environment variables or .env."""

    DATABASE_URL: PostgresDsn = "postgresql://postgres:postgres@db:5432/QnAdb"
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000

    class Config:

        env_file = ".env"


settings = Settings()