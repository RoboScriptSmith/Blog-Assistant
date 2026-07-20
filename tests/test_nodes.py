import unittest
from unittest.mock import MagicMock

from src.blog_assistant.exceptions import InvalidInputError
from src.blog_assistant.workflow.nodes import (
    assemble_document,
    generate_blog,
    generate_outline,
    generate_problem,
    route_after_feedback,
)


class TestWorkflowNodes(unittest.TestCase):
    def test_problem_outline_draft_and_assemble(self):
        mock_llm = MagicMock()
        mock_llm.invoke_text.side_effect = [
            "Scaling agents requires clear orchestration.",
            "## Intro\n- Overview\n## Solution\n- Pattern",
            "Intro paragraph content.",
            "Solution paragraph content.",
        ]

        prob = generate_problem({"topic": "LangGraph Agents"}, llm_factory=mock_llm)
        outline = generate_outline({"topic": "LangGraph Agents", "problem": prob["problem"]}, llm_factory=mock_llm)
        self.assertEqual(list(outline["sections"].keys()), ["Intro", "Solution"])

        draft = generate_blog({"topic": "LangGraph Agents", "sections": outline["sections"]}, llm_factory=mock_llm)
        doc = assemble_document({"topic": "LangGraph Agents", "problem": prob["problem"], "blog_info": draft["blog_info"], "keywords": "LangGraph"})
        self.assertIn("# LangGraph Agents", doc["final_markdown"])
        self.assertIn("*Tags: LangGraph*", doc["final_markdown"])


    def test_empty_topic_raises_and_revision_cap_routes_forward(self):
        with self.assertRaises(InvalidInputError):
            generate_problem({"topic": "   "})

        self.assertEqual(route_after_feedback({"human_analyst_feedback": "revise", "revision_count": 1}), "generate_outline")
        self.assertEqual(route_after_feedback({"human_analyst_feedback": "revise", "revision_count": 3}), "generate_blog")
        self.assertEqual(route_after_feedback({"human_analyst_feedback": "approve", "revision_count": 0}), "generate_blog")


if __name__ == "__main__":
    unittest.main()
