"""Prompt templates and editorial tone presets."""

from src.blog_assistant.prompts.templates import (
    OUTLINE_PROMPT,
    PROBLEM_STATEMENT_PROMPT,
    SECTION_DRAFT_PROMPT,
)
from src.blog_assistant.prompts.tone_presets import TONE_PRESETS, TonePreset, get_tone_preset

__all__ = [
    "OUTLINE_PROMPT",
    "PROBLEM_STATEMENT_PROMPT",
    "SECTION_DRAFT_PROMPT",
    "TONE_PRESETS",
    "TonePreset",
    "get_tone_preset",
]
