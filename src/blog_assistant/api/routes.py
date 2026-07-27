"""REST API route definitions for Blog-Assistant."""

from datetime import datetime, timezone
from fastapi import APIRouter

from src.blog_assistant.prompts import TONE_PRESETS
from src.blog_assistant.schemas import (
    AnalyzeRequest,
    ExportRequest,
    GenerateBlogRequest,
    GenerateBlogResponse,
    OutlineRequest,
)
from src.blog_assistant.services import BlogExporter
from src.blog_assistant.tools import (
    analyze_keyword_density,
    analyze_readability,
    generate_meta_description,
    slugify,
)
from src.blog_assistant.workflow import generate_outline, generate_problem, run_blog_pipeline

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
    return {
        "seo": seo,
        "readability": readability,
        "meta_description": generate_meta_description(payload.content),
    }



@router.post("/outline")
async def create_outline(payload: OutlineRequest):
    """Generate a problem statement and structured Table of Contents."""
    keywords_str = ", ".join(payload.keywords)
    prob = generate_problem({"topic": payload.topic})
    outline = generate_outline({
        "topic": payload.topic,
        "keywords": keywords_str,
        "tone": payload.tone,
        "audience": payload.audience or "",
        "problem": prob.get("problem", ""),
    })
    return {
        "topic": payload.topic,
        "problem": prob.get("problem", ""),
        "outline": outline.get("frame", ""),
        "sections": list((outline.get("sections") or {}).keys()),
    }


@router.post("/generate", response_model=GenerateBlogResponse)
async def generate_blog_post(payload: GenerateBlogRequest):
    """Run the full LangGraph workflow and return drafted article with analytics."""
    result = run_blog_pipeline(
        topic=payload.topic,
        keywords=", ".join(payload.keywords),
        tone=payload.tone,
        audience=payload.audience or "",
        target_word_count=payload.target_word_count,
    )
    return GenerateBlogResponse(
        topic=payload.topic,
        slug=slugify(payload.topic),
        problem=result.get("problem", ""),
        outline=result.get("frame", ""),
        markdown=result.get("final_markdown", ""),
        seo=result.get("seo_report", {}),
        readability=result.get("readability_report", {}),
    )



@router.post("/export")
async def export_article(payload: ExportRequest):
    """Render an article into Markdown frontmatter, HTML, or JSON."""
    if payload.format == "md":
        rendered = BlogExporter.to_markdown(
            payload.title, payload.content, keywords=payload.keywords, tone=payload.tone
        )
    elif payload.format == "html":
        rendered = BlogExporter.to_html(payload.title, payload.content)
    else:
        rendered = BlogExporter.to_json(payload.title, payload.content)
    return {
        "format": payload.format,
        "filename": f"{slugify(payload.title)}.{payload.format}",
        "content": rendered,
    }
