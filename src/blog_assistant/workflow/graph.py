"""LangGraph workflow compilation and runner utilities."""

from typing import Any, Dict, Optional
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, StateGraph

from src.blog_assistant.schemas.state import BlogState
from src.blog_assistant.services import LLMFactory
from src.blog_assistant.workflow.nodes import (
    assemble_document,
    generate_blog,
    generate_outline,
    generate_problem,
    human_feedback,
    quality_review,
    route_after_feedback,
)


def build_workflow(
    llm_factory: Optional[LLMFactory] = None,
    use_checkpointer: bool = False,
    interrupt_for_human: bool = False,
):
    """Build and compile the Blog-Assistant LangGraph StateGraph."""
    graph = StateGraph(BlogState)

    graph.add_node("generate_problem", lambda s: generate_problem(s, llm_factory=llm_factory))
    graph.add_node("generate_outline", lambda s: generate_outline(s, llm_factory=llm_factory))
    graph.add_node("human_feedback", human_feedback)
    graph.add_node("generate_blog", lambda s: generate_blog(s, llm_factory=llm_factory))
    graph.add_node("assemble_document", assemble_document)
    graph.add_node("quality_review", quality_review)

    graph.set_entry_point("generate_problem")
    graph.add_edge("generate_problem", "generate_outline")
    graph.add_edge("generate_outline", "human_feedback")
    graph.add_conditional_edges(
        "human_feedback",
        route_after_feedback,
        {"generate_outline": "generate_outline", "generate_blog": "generate_blog"},
    )
    graph.add_edge("generate_blog", "assemble_document")
    graph.add_edge("assemble_document", "quality_review")
    graph.add_edge("quality_review", END)

    compile_kwargs: Dict[str, Any] = {}
    if use_checkpointer:
        compile_kwargs["checkpointer"] = MemorySaver()
    if interrupt_for_human and use_checkpointer:
        compile_kwargs["interrupt_before"] = ["human_feedback"]

    return graph.compile(**compile_kwargs)


def run_blog_pipeline(
    topic: str,
    keywords: str = "",
    tone: str = "technical",
    audience: str = "",
    target_word_count: int = 1400,
    llm_factory: Optional[LLMFactory] = None,
) -> BlogState:
    """Execute the full blog authoring pipeline synchronously without manual interrupts."""
    compiled = build_workflow(llm_factory=llm_factory, use_checkpointer=False, interrupt_for_human=False)
    initial_state: BlogState = {
        "topic": topic,
        "keywords": keywords,
        "tone": tone,
        "audience": audience,
        "target_word_count": target_word_count,
        "human_analyst_feedback": "approve",
        "revision_count": 0,
    }
    return compiled.invoke(initial_state)


app = build_workflow(use_checkpointer=True, interrupt_for_human=True)
