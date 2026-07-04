"""FastAPI application factory for Blog-Assistant."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.blog_assistant.config import get_settings
from src.blog_assistant.logging_config import configure_logging


def create_app() -> FastAPI:
    """Build and configure the FastAPI application instance."""
    settings = get_settings()
    configure_logging(settings.log_level)

    application = FastAPI(
        title="Blog-Assistant API",
        description="LangGraph-powered AI blog authoring, SEO audit, and export service",
        version="0.9.0",
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    return application


app = create_app()
