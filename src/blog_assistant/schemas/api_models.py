"""Pydantic request and response contracts for Blog-Assistant REST API."""

from typing import Dict, List, Literal, Optional
from pydantic import BaseModel, Field, field_validator


class GenerateBlogRequest(BaseModel):
    """Payload for generating a complete blog post."""

    topic: str = Field(..., min_length=3, max_length=240)
    keywords: List[str] = Field(default_factory=list)
    tone: Literal["technical", "executive", "tutorial", "conversational"] = "technical"
    audience: Optional[str] = Field(default=None, max_length=200)
    target_word_count: int = Field(default=1400, ge=300, le=5000)

    @field_validator("topic")
    @classmethod
    def topic_not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Topic must not be blank")
        return v.strip()


class GenerateBlogResponse(BaseModel):
    """Serialized response from the blog generation workflow."""

    topic: str
    slug: str
    problem: str
    outline: str
    markdown: str
    seo: Dict[str, object]
    readability: Dict[str, object]



class OutlineRequest(BaseModel):
    """Payload to generate only a Table of Contents outline."""

    topic: str = Field(..., min_length=3, max_length=240)
    keywords: List[str] = Field(default_factory=list)
    tone: Literal["technical", "executive", "tutorial", "conversational"] = "technical"
    audience: Optional[str] = None


class AnalyzeRequest(BaseModel):
    """Payload to audit existing markdown content for SEO and readability."""

    content: str = Field(..., min_length=10)
    keywords: List[str] = Field(default_factory=list)

    @field_validator("content")
    @classmethod
    def content_not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Content must not be blank")
        return v


class ExportRequest(BaseModel):
    """Payload to render an article into md, html, or json."""

    title: str = Field(..., min_length=2, max_length=240)
    content: str = Field(..., min_length=10)
    format: Literal["md", "html", "json"] = "md"
    keywords: List[str] = Field(default_factory=list)
    tone: str = "technical"
