"""Multi-format exporter (Markdown, HTML, JSON) for generated blog posts."""

from datetime import datetime, timezone
import html
import json
import os
from typing import Dict, List, Optional

from src.blog_assistant.exceptions import ExportError
from src.blog_assistant.tools import generate_meta_description, slugify, suggest_tags


class BlogExporter:
    """Formats and writes generated blog artifacts to disk."""

    @staticmethod
    def to_markdown(
        title: str,
        content: str,
        keywords: Optional[List[str]] = None,
        tone: str = "technical",
    ) -> str:
        """Render Markdown with YAML frontmatter."""
        tags = suggest_tags(keywords or [])
        meta = generate_meta_description(content)
        date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        frontmatter = [
            "---",
            f'title: "{title.replace(chr(34), chr(39))}"',
            f'slug: "{slugify(title)}"',
            f'date: "{date_str}"',
            f'tone: "{tone}"',
            f'description: "{meta.replace(chr(34), chr(39))}"',
            f"tags: {json.dumps(tags)}",
            "---",
            "",
        ]
        return "\n".join(frontmatter) + content.lstrip()
