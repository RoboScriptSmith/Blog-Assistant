"""Lazy LLM client factory for Groq chat models."""

from typing import Any, Optional
from src.blog_assistant.config import Settings, get_settings
from src.blog_assistant.exceptions import MissingCredentialsError


class LLMFactory:
    """Creates ChatGroq instances lazily so offline tests never require API keys."""

    def __init__(self, settings: Optional[Settings] = None):
        self.settings = settings or get_settings()
        self._client: Any = None

    def get_client(self) -> Any:
        """Return a cached ChatGroq client, validating credentials first."""
        if self._client is not None:
            return self._client

    def invoke_text(self, messages: list) -> str:
        """Invoke the configured LLM and return stripped string content."""
        client = self.get_client()
        response = client.invoke(messages)
        content = getattr(response, "content", "")
        return str(content).strip()
        if not self.settings.groq_api_key:
            raise MissingCredentialsError("GROQ_API_KEY")
        from langchain_groq import ChatGroq

        self._client = ChatGroq(
            model=self.settings.model_name,
            temperature=self.settings.temperature,
            max_tokens=self.settings.max_tokens,
            api_key=self.settings.groq_api_key,
        )
        return self._client
