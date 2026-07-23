import json
import os
import tempfile
import unittest

from src.blog_assistant.exceptions import ExportError
from src.blog_assistant.services.exporter import BlogExporter


class TestBlogExporter(unittest.TestCase):
    def test_markdown_html_json_formats(self):
        md = BlogExporter.to_markdown("Test Post", "# Test Post\n\nBody text.", keywords=["AI"])
        self.assertIn('slug: "test-post"', md)
        self.assertIn('tags: ["ai"]', md)

        html_out = BlogExporter.to_html("Test Post", "# Test Post\n\nBody text.")
        self.assertIn("<h1>Test Post</h1>", html_out)
        self.assertIn("<p>Body text.</p>", html_out)

        parsed = json.loads(BlogExporter.to_json("Test Post", "Body text."))
        self.assertEqual(parsed["slug"], "test-post")


    def test_export_to_file_and_invalid_format(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = BlogExporter.export_to_file(tmp, "My Guide!", "# My Guide!\n\nHello", fmt="md")
            self.assertTrue(os.path.exists(path))
            self.assertTrue(path.endswith("my-guide.md"))

            with self.assertRaises(ExportError):
                BlogExporter.export_to_file(tmp, "My Guide", "Hello", fmt="docx")


    def test_html_export_escapes_script_tags(self):
        rendered = BlogExporter.to_html("<script>x</script>", "<script>alert(1)</script>")
        self.assertNotIn("<script>", rendered)
        self.assertIn("&lt;script&gt;", rendered)


if __name__ == "__main__":
    unittest.main()
