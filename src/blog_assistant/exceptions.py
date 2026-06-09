"""Domain exception hierarchy for Blog-Assistant."""


class BlogAssistantError(Exception):
    """Base domain exception for Blog-Assistant."""

    def __init__(self, message: str, status_code: int = 400, code: str = "blog_assistant_error"):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.code = code


class MissingCredentialsError(BlogAssistantError):
    """Raised when an LLM operation requires a missing API key."""

    def __init__(self, provider: str = "GROQ_API_KEY"):
        super().__init__(
            message=f"Missing required credential: {provider}",
            status_code=503,
            code="missing_credentials",
        )


class InvalidInputError(BlogAssistantError):
    """Raised when user-supplied topic or content fails validation."""

    def __init__(self, message: str):
        super().__init__(message=message, status_code=422, code="invalid_input")


class ExportError(BlogAssistantError):
    """Raised when exporting a generated post fails."""

    def __init__(self, message: str):
        super().__init__(message=message, status_code=400, code="export_error")
