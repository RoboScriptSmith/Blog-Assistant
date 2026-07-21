import unittest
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


if __name__ == "__main__":
    unittest.main()
