"""FastAPI application factory for Blog-Assistant."""

import time
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from src.blog_assistant.exceptions import BlogAssistantError
from fastapi.middleware.cors import CORSMiddleware

from src.blog_assistant.api.routes import router as v1_router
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
    @application.middleware("http")
    async def add_timing_header(request: Request, call_next):
        t0 = time.perf_counter()
        response = await call_next(request)
        response.headers["X-Process-Time"] = f"{(time.perf_counter() - t0) * 1000:.2f}ms"
        return response

    @application.exception_handler(BlogAssistantError)
    async def domain_error_handler(request: Request, exc: BlogAssistantError):
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": exc.code, "detail": exc.message},
        )

    application.include_router(v1_router)

    @application.get("/")
    async def root():
        return {"name": "Blog-Assistant API", "docs": "/docs", "health": "/api/v1/health"}

    return application


app = create_app()
