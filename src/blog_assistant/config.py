"""Application configuration loaded from environment variables."""

from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Immutable runtime configuration for Blog-Assistant."""

    groq_api_key: str | None = None
    model_name: str = "llama-3.3-70b-versatile"
    temperature: float = 0.6
    max_tokens: int = 2048
    max_revision_loops: int = 3
    brand_context_path: str = "data/brand_context.md"
    export_dir: str = "exports"
    log_level: str = "INFO"


def get_settings() -> Settings:
    """Build a fresh Settings instance from the current environment."""
    return Settings(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name=os.getenv("BLOG_MODEL_NAME", "llama-3.3-70b-versatile"),
        temperature=float(os.getenv("BLOG_TEMPERATURE", "0.6")),
        max_tokens=int(os.getenv("BLOG_MAX_TOKENS", "2048")),
        max_revision_loops=int(os.getenv("BLOG_MAX_REVISIONS", "3")),
        brand_context_path=os.getenv("BRAND_CONTEXT_PATH", "data/brand_context.md"),
        export_dir=os.getenv("EXPORT_DIR", "exports"),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )
