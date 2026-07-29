# Changelog

## [1.0.0] - 2026-07-29
### Added
- Modular `src/blog_assistant` package with LangGraph `StateGraph` workflow and revision guard
- Editorial tone presets (`technical`, `executive`, `tutorial`, `conversational`)
- SEO keyword analyzer, outline parser, readability scorer, and multi-format `BlogExporter` (`md`, `html`, `json`)
- FastAPI REST service, Streamlit studio UI, and `blog-assistant` CLI
- Automated `unittest` and ASGI integration test suite with GitHub Actions CI and Dockerfile
