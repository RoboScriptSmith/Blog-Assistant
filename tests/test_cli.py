import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout

from src.blog_assistant.cli import main


class TestCLI(unittest.TestCase):
    def test_presets_and_analyze_commands(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["presets"])
        self.assertEqual(code, 0)
        self.assertIn("technical:", buf.getvalue())

        with tempfile.TemporaryDirectory() as tmp:
            fp = os.path.join(tmp, "sample.md")
            with open(fp, "w", encoding="utf-8") as f:
                f.write("# LangGraph\nLangGraph orchestrates stateful workflows cleanly.")
            out_buf = io.StringIO()
            with redirect_stdout(out_buf):
                rc = main(["analyze", fp, "--keywords", "LangGraph"])
            self.assertEqual(rc, 0)
            parsed = json.loads(out_buf.getvalue())
            self.assertEqual(parsed["seo"]["keyword_counts"]["LangGraph"], 2)


if __name__ == "__main__":
    unittest.main()
