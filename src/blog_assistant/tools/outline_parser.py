"""Outline parser supporting Roman numeral and Markdown heading structures."""

import re
from typing import Dict, List
from src.blog_assistant.schemas.state import OutlineSection

ROMAN_HEADING_RE = re.compile(r"^((?:X{0,3})(?:IX|IV|V?I{0,3}))\.\s+(.+)$", re.MULTILINE)
MARKDOWN_H2_RE = re.compile(r"^##\s+(.+)$", re.MULTILINE)
NUMBERED_HEADING_RE = re.compile(r"^(\d+)\.\s+(.+)$", re.MULTILINE)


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


def parse_numbered_outline(text: str) -> Dict[str, str]:
    """Split an outline with numeric headings (e.g. `1. Intro`) into {title: notes}."""
    matches = list(NUMBERED_HEADING_RE.finditer(text or ""))
    if not matches:
        return {}
    sections: Dict[str, str] = {}
    for idx, match in enumerate(matches):
        title = match.group(2).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        sections[title] = text[start:end].strip()
    return sections


def parse_markdown_outline(text: str) -> Dict[str, str]:
    """Split an outline with Markdown `##` headings into {title: notes}."""
    matches = list(MARKDOWN_H2_RE.finditer(text or ""))
    if not matches:
        return {}
    sections: Dict[str, str] = {}
    for idx, match in enumerate(matches):
        title = match.group(1).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        sections[title] = text[start:end].strip()
    return sections



def clean_section_title(title: str) -> str:
    """Normalize whitespace and strip markdown bold/hash decorators."""
    cleaned = re.sub(r"^[#\s]+", "", title or "").strip()
    cleaned = cleaned.strip("*").strip()
    return re.sub(r"\s+", " ", cleaned)


def parse_outline(text: str) -> Dict[str, str]:
    """Parse outline headings automatically (Markdown H2 -> Roman -> Numbered)."""
    if not text or not text.strip():
        return {}
    raw = (
        parse_markdown_outline(text)
        or parse_roman_outline(text)
        or parse_numbered_outline(text)
    )
    return {clean_section_title(k): v for k, v in raw.items() if clean_section_title(k)}



def extract_outline_sections(text: str) -> List[OutlineSection]:
    """Return ordered OutlineSection objects with extracted bullet subsections."""
    parsed = parse_outline(text)
    result: List[OutlineSection] = []
    for idx, (title, body) in enumerate(parsed.items(), start=1):
        subsections = [
            line.lstrip("-* ").strip()
            for line in body.splitlines()
            if line.strip().startswith(("-", "*"))
        ]
        result.append(OutlineSection(index=idx, title=title, notes=body, subsections=subsections))
    return result
