"""SEO keyword frequency and density analysis utilities."""

import re
from typing import Dict, List


def tokenize_words(text: str) -> List[str]:
    """Extract lowercase word tokens from markdown/plain text."""
    return re.findall(r"[A-Za-z0-9']+", (text or "").lower())


def count_keywords(text: str, keywords: List[str]) -> Dict[str, int]:
    """Count case-insensitive occurrences for each target keyword or phrase."""
    lowered = (text or "").lower()
    counts: Dict[str, int] = {}
    for kw in keywords:
        clean = kw.strip().lower()
        if not clean:
            continue
        pattern = re.compile(rf"\b{re.escape(clean)}\b")
        counts[kw.strip()] = len(pattern.findall(lowered))
    return counts
