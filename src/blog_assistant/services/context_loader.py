"""Lazy loader for brand/domain context files."""

import os
from functools import lru_cache


class ContextLoader:
    """Safely loads and caches markdown/text reference context from disk."""

    def __init__(self, path: str = "data/brand_context.md"):
        self.path = path

    def load(self) -> str:
        """Load context file content, returning empty string if missing."""
        if not self.path or not os.path.exists(self.path):
            return ""
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return f.read().strip()
        except OSError:
            return ""


@lru_cache(maxsize=8)
def load_cached_context(path: str) -> str:
    """Cached helper for repeated context lookups."""
    return ContextLoader(path).load()
