"""Readability and structural metrics for generated blog posts."""

import math
import re
from typing import Dict


def count_words(text: str) -> int:
    """Return word count for markdown text."""
    return len(re.findall(r"[A-Za-z0-9'-]+", text or ""))


def count_sentences(text: str) -> int:
    """Count non-empty sentences split by terminal punctuation."""
    parts = [s.strip() for s in re.split(r"[.!?]+", text or "") if re.search(r"[A-Za-z0-9]", s)]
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



def flesch_reading_ease(text: str) -> float:
    """Compute Flesch Reading Ease score (0-100 scale)."""
    words = re.findall(r"[A-Za-z]+", text or "")
    sentences = count_sentences(text)
    if not words or sentences == 0:
        return 0.0
    total_syllables = sum(count_syllables(w) for w in words)
    asl = len(words) / sentences
    asw = total_syllables / len(words)
    score = 206.835 - (1.015 * asl) - (84.6 * asw)
    return round(max(0.0, min(100.0, score)), 2)



def analyze_readability(text: str) -> Dict[str, object]:
    """Return full readability and structural summary for a blog post."""
    words = count_words(text)
    sentences = count_sentences(text)
    headings = len(re.findall(r"^#{1,3}\s+.+$", text or "", flags=re.MULTILINE))
    flesch = flesch_reading_ease(text)
    if flesch >= 65:
        grade = "accessible"
    elif flesch >= 45:
        grade = "technical-standard"
    else:
        grade = "dense"
    return {
        "word_count": words,
        "sentence_count": sentences,
        "heading_count": headings,
        "reading_time_minutes": estimate_reading_time_minutes(words),
        "flesch_reading_ease": flesch,
        "readability_grade": grade,
    }
