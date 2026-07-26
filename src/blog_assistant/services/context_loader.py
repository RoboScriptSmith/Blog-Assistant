"""Lazy loader for brand/domain context files."""

import os
from functools import lru_cache
from typing import Optional


class ContextLoader:
    """Safely loads and slices markdown/text reference context from disk."""

    def __init__(self, path: str = "data/brand_context.md"):
        self.path = path

    def load(self, max_chars: Optional[int] = None) -> str:
        """Load context file content, optionally truncated cleanly."""
        if not self.path or not os.path.exists(self.path):
            return ""
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                text = f.read().strip()
        except OSError:
            return ""
        if max_chars is not None and max_chars > 0 and len(text) > max_chars:
            return text[:max_chars].rsplit(" ", 1)[0] + "..."
        return text


@lru_cache(maxsize=8)
def load_cached_context(path: str, max_chars: Optional[int] = None) -> str:
    """Cached helper for repeated context lookups."""
    return ContextLoader(path).load(max_chars=max_chars)
