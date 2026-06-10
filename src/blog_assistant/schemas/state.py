"""Typed state definitions for the LangGraph blog generation workflow."""

from typing import Dict, List, Optional, TypedDict


class BlogState(TypedDict, total=False):
    """Shared state passed across LangGraph authoring nodes."""

    topic: str
    keywords: str
    audience: str
    tone: str
    target_word_count: int
    problem: str
    frame: str
    sections: Dict[str, str]
    blog_info: str
    final_markdown: str
    human_analyst_feedback: str
    human_check: str
    revision_count: int
    seo_report: Dict[str, object]
    readability_report: Dict[str, object]
    errors: List[str]
