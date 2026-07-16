import unittest

from src.blog_assistant.tools.readability import (
    analyze_readability,
    count_words,
    estimate_reading_time_minutes,
    flesch_reading_ease,
)


class TestReadability(unittest.TestCase):
    def test_basic_metrics(self):
        sample = "## Overview\nShort clear sentences work well. Readers understand direct prose quickly."
        summary = analyze_readability(sample)
        self.assertGreater(summary["word_count"], 8)
        self.assertEqual(summary["heading_count"], 1)
        self.assertEqual(summary["reading_time_minutes"], 1)
        self.assertGreater(summary["flesch_reading_ease"], 0.0)


    def test_empty_and_punctuation_only_safe(self):
        self.assertEqual(count_words(""), 0)
        self.assertEqual(estimate_reading_time_minutes(0), 0)
        self.assertEqual(flesch_reading_ease("... !!! ???"), 0.0)


if __name__ == "__main__":
    unittest.main()
