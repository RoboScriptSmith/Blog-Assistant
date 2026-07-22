"""SEO keyword frequency and density analysis utilities."""

import re
from typing import Dict, List


def tokenize_words(text: str) -> List[str]:
    """Extract lowercase word tokens from markdown/plain text."""
    return re.findall(r"[A-Za-z0-9'-]+", (text or "").lower())


def count_keywords(text: str, keywords: List[str]) -> Dict[str, int]:
    """Count case-insensitive occurrences for each target keyword or phrase."""
    lowered = (text or "").lower()
    counts: Dict[str, int] = {}
    for kw in keywords:
        clean = kw.strip().lower()
        if not clean:
            continue
        pattern = re.compile(rf"(?<!\w){re.escape(clean)}(?!\w)")
        counts[kw.strip()] = len(pattern.findall(lowered))
    return counts



def analyze_keyword_density(
    text: str,
    keywords: List[str],
    min_pct: float = 0.5,
    max_pct: float = 2.5,
) -> Dict[str, object]:
    """Compute keyword densities and check whether each sits in target SEO range."""
    total_words = len(tokenize_words(text))
    counts = count_keywords(text, keywords)
    densities: Dict[str, float] = {}
    in_range: Dict[str, bool] = {}

    for kw, cnt in counts.items():
        kw_words = max(1, len(tokenize_words(kw)))
        pct = round(((cnt * kw_words) / total_words) * 100, 2) if total_words > 0 else 0.0
        densities[kw] = pct
        in_range[kw] = min_pct <= pct <= max_pct

    return {
        "total_words": total_words,
        "keyword_counts": counts,
        "keyword_densities": densities,
        "in_target_range": in_range,
    }



def count_headings_with_keywords(text: str, keywords: List[str]) -> int:
    """Count how many Markdown headings include at least one target keyword."""
    headings = re.findall(r"^#{1,3}\s+(.+)$", text or "", flags=re.MULTILINE)
    clean_kws = [k.strip().lower() for k in keywords if k.strip()]
    hits = 0
    for h in headings:
        h_low = h.lower()
        if any(kw in h_low for kw in clean_kws):
            hits += 1
    return hits
