"""Predefined audience and editorial tone presets."""

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class TonePreset:
    """Editorial preset pairing audience level with writing guidance."""

    name: str
    audience: str
    tone_instruction: str
    default_word_count: int


TONE_PRESETS: Dict[str, TonePreset] = {
    "technical": TonePreset(
        name="technical",
        audience="Software engineers, architects, and DevOps teams",
        tone_instruction="Authoritative, precise, architecture-focused with concrete code or system patterns",
        default_word_count=1600,
    ),
    "executive": TonePreset(
        name="executive",
        audience="CTOs, engineering VPs, and product leaders",
        tone_instruction="Strategic, outcome-oriented, clear on ROI, risk, and adoption trade-offs",
        default_word_count=1200,
    ),
    "tutorial": TonePreset(
        name="tutorial",
        audience="Developers learning hands-on implementation",
        tone_instruction="Clear, step-by-step, practical, and easy to follow with actionable takeaways",
        default_word_count=1800,
    ),
    "conversational": TonePreset(
        name="conversational",
        audience="Broad tech-savvy readers and startup founders",
        tone_instruction="Approachable, engaging, jargon-light, and narrative-driven",
        default_word_count=1300,
    ),
}


def get_tone_preset(name: str) -> TonePreset:
    """Resolve a preset by name, falling back to 'technical'."""
    return TONE_PRESETS.get((name or "").strip().lower(), TONE_PRESETS["technical"])
