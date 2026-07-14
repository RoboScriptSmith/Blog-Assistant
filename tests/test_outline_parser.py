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


    def test_numbered_fallback_and_empty_input(self):
        self.assertEqual(parse_outline(""), {})
        numbered = "1. **Background**\n- Context\n2. Solution\n- Pattern"
        sections = extract_outline_sections(numbered)
        self.assertEqual(len(sections), 2)
        self.assertEqual(sections[0].title, "Background")
        self.assertEqual(sections[0].subsections, ["Context"])


if __name__ == "__main__":
    unittest.main()
