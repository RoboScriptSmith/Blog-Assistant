"""SEO metadata helpers: URL slugification and meta description extraction."""

import re
from typing import List


def slugify(title: str, max_length: int = 80) -> str:
    """Convert a blog title into a clean URL slug."""
    clean = re.sub(r"[^a-z0-9\s-]", "", (title or "").lower())
    slug = re.sub(r"[\s_-]+", "-", clean).strip("-")
    if max_length > 0 and len(slug) > max_length:
        slug = slug[:max_length].rstrip("-")
    return slug or "untitled-post"


def generate_meta_description(markdown_text: str, max_chars: int = 155) -> str:
    """Extract a clean plain-text meta description from the opening paragraph."""
    lines = [
        line.strip()
        for line in (markdown_text or "").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    plain = re.sub(r"[*_`\[\]()]+", "", " ".join(lines))
    plain = re.sub(r"\s+", " ", plain).strip()
    if len(plain) <= max_chars:
        return plain
    trimmed = plain[: max_chars - 3].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return f"{trimmed}..." 



def suggest_tags(keywords: List[str], limit: int = 5) -> List[str]:
    """Normalize unique lowercase tags from a keyword list."""
    seen = set()
    tags: List[str] = []
    for kw in keywords:
        norm = re.sub(r"\s+", "-", kw.strip().lower())
        if norm and norm not in seen:
            seen.add(norm)
            tags.append(norm)
        if len(tags) >= limit:
            break
    return tags
