"""Readability and structural metrics for generated blog posts."""

import math
import re
from typing import Dict


def count_words(text: str) -> int:
    """Return word count for markdown text."""
    return len(re.findall(r"[A-Za-z0-9'-]+", text or ""))


def count_sentences(text: str) -> int:
    """Count non-empty sentences split by terminal punctuation."""
    parts = [s.strip() for s in re.split(r"[.!?]+", text or "") if s.strip()]
    return len(parts)


def estimate_reading_time_minutes(word_count: int, wpm: int = 200) -> int:
    """Estimate reading time in whole minutes (minimum 1 when words > 0)."""
    if word_count <= 0:
        return 0
    return max(1, math.ceil(word_count / max(1, wpm)))



def count_syllables(word: str) -> int:
    """Approximate English syllable count for a single word."""
    clean = re.sub(r"[^a-z]", "", (word or "").lower())
    if not clean:
        return 0
    if len(clean) <= 3:
        return 1
    clean = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", clean)
    clean = re.sub(r"^y", "", clean)
    vowels = re.findall(r"[aeiouy]{1,2}", clean)
    return max(1, len(vowels))
