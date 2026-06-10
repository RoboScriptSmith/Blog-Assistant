"""Typed state definitions for the LangGraph blog generation workflow."""

from dataclasses import dataclass, field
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


@dataclass
class OutlineSection:
    """Normalized representation of a Table of Contents section."""

    index: int
    title: str
    notes: str = ""
    subsections: List[str] = field(default_factory=list)


@dataclass
class SEOReport:
    """SEO keyword density and heading coverage summary."""

    total_words: int
    keyword_counts: Dict[str, int]
    keyword_densities: Dict[str, float]
    in_target_range: Dict[str, bool]
    headings_with_keywords: int
    score: float
