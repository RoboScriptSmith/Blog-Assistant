"""LangGraph workflow nodes for Blog-Assistant."""

from typing import Any, Dict, Optional
from langchain_core.messages import HumanMessage, SystemMessage

from src.blog_assistant.config import get_settings
from src.blog_assistant.exceptions import InvalidInputError
from src.blog_assistant.prompts import (
    OUTLINE_PROMPT,
    PROBLEM_STATEMENT_PROMPT,
    SECTION_DRAFT_PROMPT,
    get_tone_preset,
)
from src.blog_assistant.schemas.state import BlogState
from src.blog_assistant.services import ContextLoader, LLMFactory
from src.blog_assistant.tools import (
    analyze_keyword_density,
    analyze_readability,
    parse_outline,
)


def _get_llm(llm_factory: Optional[LLMFactory] = None) -> LLMFactory:
    return llm_factory or LLMFactory(get_settings())


def generate_problem(state: BlogState, llm_factory: Optional[LLMFactory] = None) -> Dict[str, Any]:
    """Generate a motivating problem statement for the requested topic."""
    topic = (state.get("topic") or "").strip()
    if not topic:
        raise InvalidInputError("Topic must not be empty.")
    prompt = PROBLEM_STATEMENT_PROMPT.format(topic=topic)
    problem = _get_llm(llm_factory).invoke_text([SystemMessage(content=prompt)])
    return {"problem": problem}



def generate_outline(state: BlogState, llm_factory: Optional[LLMFactory] = None) -> Dict[str, Any]:
    """Generate a structured Table of Contents tailored to audience and tone."""
    topic = (state.get("topic") or "").strip()
    if not topic:
        raise InvalidInputError("Topic must not be empty.")
    preset = get_tone_preset(state.get("tone", "technical"))
    audience = state.get("audience") or preset.audience
    prompt = OUTLINE_PROMPT.format(
        topic=topic,
        audience=audience,
        tone=preset.tone_instruction,
        keywords=state.get("keywords", ""),
        problem=state.get("problem", ""),
    )
    outline_text = _get_llm(llm_factory).invoke_text(
        [SystemMessage(content=prompt), HumanMessage(content=topic)]
    )
    parsed = parse_outline(outline_text)
    return {"frame": outline_text, "sections": parsed}



def generate_blog(state: BlogState, llm_factory: Optional[LLMFactory] = None) -> Dict[str, Any]:
    if not (state.get("topic") or state.get("frame") or "").strip():
        raise InvalidInputError("Either topic or outline frame is required.")
    """Draft each parsed outline section sequentially."""
    frame = state.get("frame", "")
    sections = state.get("sections") or parse_outline(frame)
    if not sections:
        sections = {state.get("topic", "Overview"): ""}

    settings = get_settings()
    preset = get_tone_preset(state.get("tone", "technical"))
    audience = state.get("audience") or preset.audience
    target_total = state.get("target_word_count") or preset.default_word_count
    per_section = max(120, target_total // max(1, len(sections)))
    brand_ctx = ContextLoader(settings.brand_context_path).load(max_chars=1200)

    client = _get_llm(llm_factory)
    drafted_parts = []
    for title, notes in sections.items():
        prompt = SECTION_DRAFT_PROMPT.format(
            section_title=title,
            existing_content=notes or "None",
            problem=state.get("problem", ""),
            audience=audience,
            tone=preset.tone_instruction,
            keywords=state.get("keywords", ""),
            brand_context=brand_ctx or "General engineering best practices",
            section_word_target=per_section,
        )
        body = client.invoke_text([SystemMessage(content=prompt)])
        drafted_parts.append(f"## {title}\n\n{body}")

    return {"blog_info": "\n\n".join(drafted_parts)}



def quality_review(state: BlogState) -> Dict[str, Any]:
    """Evaluate SEO keyword density and readability on the generated draft."""
    content = state.get("final_markdown") or state.get("blog_info", "")
    raw_kws = [k.strip() for k in (state.get("keywords") or "").split(",") if k.strip()]
    seo_report = analyze_keyword_density(content, raw_kws)
    readability_report = analyze_readability(content)
    return {
        "seo_report": seo_report,
        "readability_report": readability_report,
    }



def human_feedback(state: BlogState) -> Dict[str, Any]:
    """Checkpoint node incrementing revision counter during outline review."""
    current_revisions = int(state.get("revision_count") or 0)
    feedback = (state.get("human_analyst_feedback") or "").strip().lower()
    if feedback != "approve":
        current_revisions += 1
    return {"revision_count": current_revisions}


def route_after_feedback(state: BlogState) -> str:
    """Route to drafting when approved or when max revision limit is reached."""
    feedback = (state.get("human_analyst_feedback") or "").strip().lower()
    revisions = int(state.get("revision_count") or 0)
    max_rev = get_settings().max_revision_loops
    if feedback in ("approve", "yes") or revisions >= max_rev:
        return "generate_blog"
    return "generate_outline"



def assemble_document(state: BlogState) -> Dict[str, Any]:
    """Assemble the final Markdown article with H1 title and problem intro."""
    topic = (state.get("topic") or "Untitled Post").strip()
    problem = (state.get("problem") or "").strip()
    body = (state.get("blog_info") or "").strip()

    parts = [f"# {topic}"]
    if problem:
        parts.append(problem)
    if body:
        parts.append(body)
    if state.get("keywords"):
        kws = ", ".join(k.strip() for k in state["keywords"].split(",") if k.strip())
        if kws:
            parts.append(f"---\n\n*Tags: {kws}*")
    return {"final_markdown": "\n\n".join(parts).strip() + "\n"}
