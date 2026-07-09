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
        tone = st.selectbox("Tone Preset", list(TONE_PRESETS.keys()))
        audience = st.text_input("Custom Audience (optional)")
        word_count = st.slider("Target Word Count", min_value=600, max_value=3500, value=1400, step=100)
        generate_btn = st.button("Generate Article", type="primary")

    if generate_btn and not topic.strip():
        st.warning("Please enter a blog topic before generating.")
    elif generate_btn and topic.strip():
        with st.spinner("Generating structured article..."):
            result = run_blog_pipeline(topic=topic.strip(), keywords=keywords, tone=tone, audience=audience, target_word_count=word_count)
        st.subheader("Outline")
        st.markdown(result.get("frame", ""))
        st.subheader("Drafted Article")
        st.markdown(result.get("final_markdown", ""))


if __name__ == "__main__":
    render_app()
