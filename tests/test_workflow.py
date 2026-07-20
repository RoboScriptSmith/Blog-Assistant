import unittest
from unittest.mock import MagicMock

from src.blog_assistant.workflow.graph import run_blog_pipeline


class TestWorkflowIntegration(unittest.TestCase):
    def test_end_to_end_pipeline_with_mock_llm(self):
        mock_llm = MagicMock()
        mock_llm.invoke_text.side_effect = [
            "Teams face complexity scaling LLM pipelines.",
            "## Introduction\n- Why it matters\n## Architecture\n- StateGraph flow",
            "LLM pipelines benefit from explicit state machines.",
            "StateGraph coordinates nodes cleanly with clear edges.",
        ]

        res = run_blog_pipeline(
            topic="Stateful AI Agents",
            keywords="StateGraph, LLM",
            tone="technical",
            llm_factory=mock_llm,
        )
        self.assertIn("# Stateful AI Agents", res["final_markdown"])
        self.assertIn("word_count", res["readability_report"])
        self.assertEqual(res["seo_report"]["keyword_counts"]["StateGraph"], 2)


if __name__ == "__main__":
    unittest.main()
