import unittest
from unittest.mock import patch
import httpx

from src.blog_assistant.api.app import app


class TestBlogAssistantAPI(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.transport = httpx.ASGITransport(app=app)

    async def test_health_and_presets(self):
        async with httpx.AsyncClient(transport=self.transport, base_url="http://test") as client:
            h = await client.get("/api/v1/health")
            self.assertEqual(h.status_code, 200)
            self.assertEqual(h.json()["status"], "healthy")
            self.assertIn("X-Process-Time", h.headers)

            p = await client.get("/api/v1/presets")
            self.assertEqual(p.status_code, 200)
            names = [item["name"] for item in p.json()["presets"]]
            self.assertIn("technical", names)

    async def test_analyze_endpoint(self):
        async with httpx.AsyncClient(transport=self.transport, base_url="http://test") as client:
            res = await client.post(
                "/api/v1/analyze",
                json={"content": "## FastAPI Guide\nFastAPI simplifies async Python APIs.", "keywords": ["FastAPI"]},
            )
            self.assertEqual(res.status_code, 200)
            self.assertEqual(res.json()["seo"]["keyword_counts"]["FastAPI"], 2)
            self.assertIn("meta_description", res.json())


    async def test_outline_generate_and_export_endpoints(self):
        async with httpx.AsyncClient(transport=self.transport, base_url="http://test") as client:
            with patch(
                "src.blog_assistant.api.routes.generate_problem",
                return_value={"problem": "Context problem"},
            ), patch(
                "src.blog_assistant.api.routes.generate_outline",
                return_value={"frame": "## Intro", "sections": {"Intro": ""}},
            ):
                out = await client.post("/api/v1/outline", json={"topic": "FastAPI Patterns", "keywords": ["FastAPI"]})
                self.assertEqual(out.status_code, 200)
                self.assertEqual(out.json()["sections"], ["Intro"])

            with patch(
                "src.blog_assistant.api.routes.run_blog_pipeline",
                return_value={
                    "problem": "Problem",
                    "frame": "## Intro",
                    "final_markdown": "# FastAPI Patterns\n\nBody",
                    "seo_report": {"total_words": 4},
                    "readability_report": {"word_count": 4},
                },
            ):
                gen = await client.post("/api/v1/generate", json={"topic": "FastAPI Patterns"})
                self.assertEqual(gen.status_code, 200)
                self.assertEqual(gen.json()["slug"], "fastapi-patterns")

            exp = await client.post(
                "/api/v1/export",
                json={"title": "FastAPI Patterns", "content": "# FastAPI Patterns\n\nBody text.", "format": "html"},
            )
            self.assertEqual(exp.status_code, 200)
            self.assertEqual(exp.json()["filename"], "fastapi-patterns.html")


    async def test_validation_rejects_blank_topic_and_invalid_export_format(self):
        async with httpx.AsyncClient(transport=self.transport, base_url="http://test") as client:
            r1 = await client.post("/api/v1/generate", json={"topic": "   "})
            self.assertEqual(r1.status_code, 422)

            r2 = await client.post(
                "/api/v1/export",
                json={"title": "Test", "content": "Valid content body", "format": "pdf"},
            )
            self.assertEqual(r2.status_code, 422)


if __name__ == "__main__":
    unittest.main()
