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
    temp = max(0.0, min(2.0, float(os.getenv("BLOG_TEMPERATURE", "0.6"))))
    tokens = max(64, int(os.getenv("BLOG_MAX_TOKENS", "2048")))
    revisions = max(1, int(os.getenv("BLOG_MAX_REVISIONS", "3")))
    return Settings(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name=os.getenv("BLOG_MODEL_NAME", "llama-3.3-70b-versatile"),
        temperature=temp,
        max_tokens=tokens,
        max_revision_loops=revisions,
        brand_context_path=os.getenv("BRAND_CONTEXT_PATH", "data/brand_context.md"),
        export_dir=os.getenv("EXPORT_DIR", "exports"),
        log_level=os.getenv("LOG_LEVEL", "INFO").upper(),
    )
