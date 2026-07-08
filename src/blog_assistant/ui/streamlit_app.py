"""Streamlit web interface for Blog-Assistant."""

from src.blog_assistant.prompts import TONE_PRESETS
from src.blog_assistant.services import BlogExporter
from src.blog_assistant.tools import slugify
from src.blog_assistant.workflow import run_blog_pipeline


def render_app() -> None:
    """Render the Streamlit authoring workspace."""
    import streamlit as st

    st.set_page_config(page_title="Blog-Assistant", layout="wide")
    st.title("Blog-Assistant: AI Technical Authoring Studio")

    with st.sidebar:
        st.header("Article Configuration")
        topic = st.text_input("Blog Topic")
        keywords = st.text_area("Target Keywords (comma-separated)")
        generate_btn = st.button("Generate Article", type="primary")

    if generate_btn and topic.strip():
        with st.spinner("Generating structured article..."):
            result = run_blog_pipeline(topic=topic.strip(), keywords=keywords)
        st.subheader("Outline")
        st.markdown(result.get("frame", ""))
        st.subheader("Drafted Article")
        st.markdown(result.get("final_markdown", ""))


if __name__ == "__main__":
    render_app()
