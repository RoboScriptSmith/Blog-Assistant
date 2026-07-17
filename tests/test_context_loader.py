import os
import tempfile
import unittest

from src.blog_assistant.services.context_loader import ContextLoader


class TestContextLoader(unittest.TestCase):
    def test_missing_file_returns_empty_and_truncates_safely(self):
        self.assertEqual(ContextLoader("nonexistent_file_xyz.md").load(), "")

        with tempfile.TemporaryDirectory() as tmp:
            fp = os.path.join(tmp, "ctx.md")
            with open(fp, "w", encoding="utf-8") as f:
                f.write("Alpha Beta Gamma Delta Epsilon")
            loaded = ContextLoader(fp).load(max_chars=16)
            self.assertTrue(loaded.endswith("..."))
            self.assertLessEqual(len(loaded), 19)


if __name__ == "__main__":
    unittest.main()
