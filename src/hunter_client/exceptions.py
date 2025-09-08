"""Exception classes for Hunter.io API client."""


class HunterAPIError(Exception):
    """Base exception for Hunter.io API errors."""

    def __init__(self, message: str, status_code: int | None = None) -> None:
        """Initialize the exception.

        Args:
            message: Error message.
            status_code: HTTP status code if applicable.
        """
        super().__init__(message)
        self.message = message
        self.status_code = status_code

    def __str__(self) -> str:
        """Return string representation of the error."""
        if self.status_code:
            return f'HunterAPIError({self.status_code}): {self.message}'
        return f'HunterAPIError: {self.message}'
