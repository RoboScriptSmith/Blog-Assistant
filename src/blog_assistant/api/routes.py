"""REST API route definitions for Blog-Assistant."""

from datetime import datetime, timezone
from fastapi import APIRouter

from src.blog_assistant.prompts import TONE_PRESETS
from src.blog_assistant.schemas import AnalyzeRequest
from src.blog_assistant.tools import analyze_keyword_density, analyze_readability

router = APIRouter(prefix="/api/v1", tags=["blog-assistant"])


@router.get("/health")
async def health_check():
    """Return service health and timestamp."""
    return {
        "status": "healthy",
        "service": "Blog-Assistant API",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@router.get("/presets")
async def list_tone_presets():
    """Return available editorial tone presets."""
    return {
        "presets": [
            {
                "name": p.name,
                "audience": p.audience,
                "default_word_count": p.default_word_count,
            }
            for p in TONE_PRESETS.values()
        ]
    }



@router.post("/analyze")
async def analyze_content(payload: AnalyzeRequest):
    """Audit markdown content for SEO keyword density and readability."""
    seo = analyze_keyword_density(payload.content, payload.keywords)
    readability = analyze_readability(payload.content)
    return {"seo": seo, "readability": readability}
