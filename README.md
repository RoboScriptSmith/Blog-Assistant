# Blog-Assistant

A production-ready AI technical blog authoring, SEO analysis, and multi-format publishing platform powered by **LangGraph**, **Groq (`ChatGroq`)**, **FastAPI**, and **Streamlit**.

## Key Features

- **Stateful LangGraph Pipeline**: Problem framing, outline generation, human-in-the-loop revision checkpoint (with configurable loop guard), section drafting, and automated quality review.
- **Editorial Tone Presets**: Built-in `technical`, `executive`, `tutorial`, and `conversational` presets with configurable target word counts.
- **SEO & Readability Analytics**: Automated keyword density checks, heading coverage, Flesch reading ease score, and reading time estimation.
- **Multi-Format Publishing**: Export posts as YAML-frontmatter Markdown, semantic HTML5, or JSON bundles.
- **Multiple Interfaces**: FastAPI REST service, Streamlit studio UI, LangGraph Cloud/CLI config, and standalone CLI (`blog-assistant`).
