import os
import unittest
from unittest.mock import patch

from src.blog_assistant.config import Settings, get_settings


class TestConfig(unittest.TestCase):
    def test_defaults_and_env_override(self):
        with patch.dict(os.environ, {"BLOG_MODEL_NAME": "llama3-8b-8192", "BLOG_TEMPERATURE": "0.3"}, clear=False):
            cfg = get_settings()
            self.assertIsInstance(cfg, Settings)
            self.assertEqual(cfg.model_name, "llama3-8b-8192")
            self.assertAlmostEqual(cfg.temperature, 0.3)


    def test_numeric_bounds_clamped(self):
        with patch.dict(os.environ, {"BLOG_TEMPERATURE": "5.0", "BLOG_MAX_TOKENS": "10"}, clear=False):
            cfg = get_settings()
            self.assertEqual(cfg.temperature, 2.0)
            self.assertEqual(cfg.max_tokens, 64)


if __name__ == "__main__":
    unittest.main()
