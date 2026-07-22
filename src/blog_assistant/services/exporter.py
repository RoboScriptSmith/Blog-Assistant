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


    @staticmethod
    def to_html(title: str, content: str) -> str:
        """Wrap blog content in a minimal semantic HTML5 document."""
        paragraphs = []
        for block in (content or "").split("\n\n"):
            stripped = block.strip()
            if not stripped:
                continue
            if stripped.startswith("# "):
                paragraphs.append(f"<h1>{html.escape(stripped[2:].strip())}</h1>")
            elif stripped.startswith("## "):
                paragraphs.append(f"<h2>{html.escape(stripped[3:].strip())}</h2>")
            elif stripped.startswith("### "):
                paragraphs.append(f"<h3>{html.escape(stripped[4:].strip())}</h3>")
            else:
                paragraphs.append(f"<p>{html.escape(stripped)}</p>")
        body_html = "\n    ".join(paragraphs)
        return (
            "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
            f"  <meta charset=\"UTF-8\" />\n  <title>{html.escape(title)}</title>\n"
            "</head>\n<body>\n  <article>\n    "
            f"{body_html}\n  </article>\n</body>\n</html>\n"
        )


    @staticmethod
    def to_json(
        title: str,
        content: str,
        seo_report: Optional[Dict[str, object]] = None,
        readability_report: Optional[Dict[str, object]] = None,
    ) -> str:
        """Serialize article and quality analytics as formatted JSON."""
        payload = {
            "title": title,
            "slug": slugify(title),
            "meta_description": generate_meta_description(content),
            "content": content,
            "seo": seo_report or {},
            "readability": readability_report or {},
        }
        return json.dumps(payload, indent=2)


    @classmethod
    def export_to_file(
        cls,
        output_dir: str,
        title: str,
        content: str,
        fmt: str = "md",
        keywords: Optional[List[str]] = None,
    ) -> str:
        """Write formatted article to output_dir using a safe slug filename."""
        normalized = (fmt or "md").strip().lower()
        if normalized not in ("md", "html", "json"):
            raise ExportError(f"Unsupported export format: {fmt}")
        os.makedirs(output_dir, exist_ok=True)
        filename = f"{slugify(title)}.{normalized}"
        out_path = os.path.join(output_dir, filename)
        if normalized == "md":
            rendered = cls.to_markdown(title, content, keywords=keywords)
        elif normalized == "html":
            rendered = cls.to_html(title, content)
        else:
            rendered = cls.to_json(title, content)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(rendered)
        return out_path
