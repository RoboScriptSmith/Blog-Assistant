# Blog-Assistant Architecture

## LangGraph Authoring Pipeline

```
generate_problem -> generate_outline -> human_feedback --(revise)--> generate_outline
                                              |
                                          (approve / max revisions)
                                              v
                                        generate_blog -> assemble_document -> quality_review -> END
```

## Module Layout
- `src/blog_assistant/workflow/`: LangGraph `StateGraph` definition and node handlers
- `src/blog_assistant/prompts/`: Structured templates and editorial tone presets
- `src/blog_assistant/tools/`: Outline parser, SEO keyword analyzer, readability scorer, and slug helpers
- `src/blog_assistant/services/`: Lazy Groq `LLMFactory`, `ContextLoader`, and multi-format `BlogExporter`
- `src/blog_assistant/api/`: FastAPI REST endpoints and Pydantic contracts
- `src/blog_assistant/ui/`: Streamlit authoring studio
