import unittest

from src.blog_assistant.tools.keyword_analyzer import (
    analyze_keyword_density,
    count_headings_with_keywords,
    count_keywords,
)


class TestKeywordAnalyzer(unittest.TestCase):
    def test_keyword_counts_and_density(self):
        text = "LangGraph powers stateful agents. LangGraph workflows simplify orchestration across agents."
        report = analyze_keyword_density(text, ["LangGraph", "agents"], min_pct=5.0, max_pct=30.0)
        self.assertEqual(report["keyword_counts"]["LangGraph"], 2)
        self.assertEqual(report["keyword_counts"]["agents"], 2)
        self.assertTrue(report["in_target_range"]["LangGraph"])


    def test_phrase_matching_and_heading_coverage(self):
        text = "# Building AI Agents\nAI agents coordinate tool calls.\n## Deploying AI Agents\nScale safely."
        counts = count_keywords(text, ["AI agents"])
        self.assertEqual(counts["AI agents"], 3)
        self.assertEqual(count_headings_with_keywords(text, ["AI agents"]), 2)


    def test_hyphenated_keyword_density(self):
        text = "Zero-trust architectures enforce zero-trust verification."
        rep = analyze_keyword_density(text, ["zero-trust"], min_pct=10.0, max_pct=50.0)
        self.assertEqual(rep["keyword_counts"]["zero-trust"], 2)


if __name__ == "__main__":
    unittest.main()
