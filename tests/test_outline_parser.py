import unittest

from src.blog_assistant.tools.outline_parser import (
    extract_outline_sections,
    parse_markdown_outline,
    parse_outline,
    parse_roman_outline,
)


class TestOutlineParser(unittest.TestCase):
    def test_parse_roman_outline(self):
        text = "I. Introduction\nOverview notes\nII. Architecture\nSystem design"
        parsed = parse_roman_outline(text)
        self.assertEqual(list(parsed.keys()), ["I. Introduction", "II. Architecture"])
        self.assertEqual(parsed["I. Introduction"], "Overview notes")

    def test_parse_markdown_outline(self):
        text = "## Intro\n- Hook\n## Implementation\n- Code"
        parsed = parse_markdown_outline(text)
        self.assertEqual(list(parsed.keys()), ["Intro", "Implementation"])


if __name__ == "__main__":
    unittest.main()
