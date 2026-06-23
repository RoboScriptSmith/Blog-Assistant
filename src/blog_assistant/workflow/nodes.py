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
