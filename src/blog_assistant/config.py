"""Application configuration loaded from environment variables."""

from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Immutable runtime configuration for Blog-Assistant."""

    groq_api_key: str | None = os.getenv("GROQ_API_KEY")
    model_name: str = os.getenv("BLOG_MODEL_NAME", "llama-3.3-70b-versatile")
    log_level: str = os.getenv("LOG_LEVEL", "INFO").upper()


def get_settings() -> Settings:
    """Build a fresh Settings instance from the current environment."""
    return Settings(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name=os.getenv("BLOG_MODEL_NAME", "llama-3.3-70b-versatile"),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )
