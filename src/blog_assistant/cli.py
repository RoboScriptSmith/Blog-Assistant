"""Command-line interface for Blog-Assistant."""

import argparse
import json
import sys
from typing import List, Optional

from src.blog_assistant.prompts import TONE_PRESETS
from src.blog_assistant.exceptions import BlogAssistantError
from src.blog_assistant.services import BlogExporter
from src.blog_assistant.tools import analyze_keyword_density, analyze_readability
from src.blog_assistant.workflow import run_blog_pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="blog-assistant", description="Blog-Assistant CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("presets", help="List available editorial tone presets")

    analyze_p = sub.add_parser("analyze", help="Analyze a Markdown file for SEO and readability")
    analyze_p.add_argument("file", help="Path to Markdown file")
    analyze_p.add_argument("--keywords", default="", help="Comma-separated target keywords")

    serve_p = sub.add_parser("serve", help="Run the FastAPI backend server")
    serve_p.add_argument("--host", default="0.0.0.0")
    serve_p.add_argument("--port", type=int, default=8000)
    gen_p = sub.add_parser("generate", help="Generate and export a new blog post")
    gen_p.add_argument("topic", help="Article topic")
    gen_p.add_argument("--keywords", default="", help="Comma-separated keywords")
    gen_p.add_argument("--tone", default="technical", choices=list(TONE_PRESETS.keys()))
    gen_p.add_argument("--out-dir", default="exports")
    gen_p.add_argument("--format", default="md", choices=["md", "html", "json"])
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "presets":
        for preset in TONE_PRESETS.values():
            print(f"{preset.name}: {preset.audience} ({preset.default_word_count} words)")
        return 0

    if args.command == "analyze":
        with open(args.file, "r", encoding="utf-8") as f:
            text = f.read()
        kws = [k.strip() for k in args.keywords.split(",") if k.strip()]
        report = {
            "seo": analyze_keyword_density(text, kws),
            "readability": analyze_readability(text),
        }
        print(json.dumps(report, indent=2))
        return 0

    if args.command == "generate":
        try:
            result = run_blog_pipeline(topic=args.topic, keywords=args.keywords, tone=args.tone)
        except BlogAssistantError as exc:
            print(f"Error [{exc.code}]: {exc.message}", file=sys.stderr)
            return 2
        kw_list = [k.strip() for k in args.keywords.split(",") if k.strip()]
        out_path = BlogExporter.export_to_file(
            output_dir=args.out_dir,
            title=args.topic,
            content=result.get("final_markdown", ""),
            fmt=args.format,
            keywords=kw_list,
        )
        print(f"Exported article to: {out_path}")
        return 0

    if args.command == "serve":
        import uvicorn
        uvicorn.run("src.blog_assistant.api.app:app", host=args.host, port=args.port, reload=False)
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
