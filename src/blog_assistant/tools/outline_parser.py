"""Outline parser supporting Roman numeral and Markdown heading structures."""

import re
from typing import Dict
from src.blog_assistant.schemas.state import OutlineSection

ROMAN_HEADING_RE = re.compile(r"^((?:X{0,3})(?:IX|IV|V?I{0,3}))\.\s+(.+)$", re.MULTILINE)


def parse_roman_outline(text: str) -> Dict[str, str]:
    """Split an outline with Roman-numeral headings into {title: notes}."""
    matches = list(ROMAN_HEADING_RE.finditer(text or ""))
    if not matches:
        return {}
    sections: Dict[str, str] = {}
    for idx, match in enumerate(matches):
        title = f"{match.group(1)}. {match.group(2).strip()}"
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        sections[title] = text[start:end].strip()
    return sections
