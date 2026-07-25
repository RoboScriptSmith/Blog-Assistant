# Blog-Assistant

A production-ready AI technical blog authoring, SEO analysis, and multi-format publishing platform powered by **LangGraph**, **Groq (`ChatGroq`)**, **FastAPI**, and **Streamlit**.

## Key Features

- **Stateful LangGraph Pipeline**: Problem framing, outline generation, human-in-the-loop revision checkpoint (with configurable loop guard), section drafting, and automated quality review.
- **Editorial Tone Presets**: Built-in `technical`, `executive`, `tutorial`, and `conversational` presets with configurable target word counts.
- **SEO & Readability Analytics**: Automated keyword density checks, heading coverage, Flesch reading ease score, and reading time estimation.
- **Multi-Format Publishing**: Export posts as YAML-frontmatter Markdown, semantic HTML5, or JSON bundles.
- **Multiple Interfaces**: FastAPI REST service, Streamlit studio UI, LangGraph Cloud/CLI config, and standalone CLI (`blog-assistant`).

## Project Structure

```text
├── data/brand_context.md
├── docs/
│   ├── API.md
│   └── ARCHITECTURE.md
├── src/blog_assistant/
│   ├── api/          # FastAPI app & v1 routes
│   ├── prompts/      # Prompt templates & tone presets
│   ├── schemas/      # BlogState & Pydantic API contracts
│   ├── services/     # LLMFactory, ContextLoader, BlogExporter
│   ├── tools/        # Outline parser, keyword analyzer, readability
│   ├── ui/           # Streamlit authoring studio
│   ├── workflow/     # LangGraph StateGraph & nodes
│   └── cli.py        # CLI runner
└── tests/            # Unit & ASGI integration tests
```

## Quick Start

1. Copy `.env.example` to `.env` and set `GROQ_API_KEY`.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the API: `python -m src.blog_assistant.cli serve`
4. Launch Streamlit UI: `streamlit run src/blog_assistant/ui/streamlit_app.py`
5. Run tests: `python -m unittest discover -s tests -v`
