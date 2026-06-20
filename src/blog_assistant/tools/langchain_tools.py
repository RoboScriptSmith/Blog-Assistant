"""LangChain @tool wrappers exposing analysis utilities to agents."""

import json
from langchain_core.tools import tool

from src.blog_assistant.tools.keyword_analyzer import analyze_keyword_density
from src.blog_assistant.tools.readability import analyze_readability


@tool
def audit_blog_seo(markdown_text: str, comma_separated_keywords: str) -> str:
    """Audit keyword density and readability metrics for a drafted blog post."""
    kws = [k.strip() for k in comma_separated_keywords.split(",") if k.strip()]
    seo = analyze_keyword_density(markdown_text, kws)
    readability = analyze_readability(markdown_text)
    return json.dumps({"seo": seo, "readability": readability}, indent=2)
