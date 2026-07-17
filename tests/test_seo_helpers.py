import unittest

from src.blog_assistant.tools.seo_helpers import (
    generate_meta_description,
    slugify,
    suggest_tags,
)


class TestSEOHelpers(unittest.TestCase):
    def test_slugify_and_tags(self):
        self.assertEqual(slugify("LangGraph in Production: 2026 Guide!"), "langgraph-in-production-2026-guide")
        self.assertEqual(slugify("!!!"), "untitled-post")
        self.assertEqual(suggest_tags(["AI Agents", "ai agents", "FastAPI"]), ["ai-agents", "fastapi"])

    def test_meta_description_word_boundary(self):
        text = "# Title\n" + ("word " * 50)
        meta = generate_meta_description(text, max_chars=40)
        self.assertTrue(meta.endswith("..."))
        self.assertLessEqual(len(meta), 40)


if __name__ == "__main__":
    unittest.main()
