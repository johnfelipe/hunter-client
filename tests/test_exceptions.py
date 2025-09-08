"""Tests for exception classes."""

from hunter_client.exceptions import HunterAPIError


class TestExceptions:
    """Test cases for exception classes."""

    def test_hunter_api_error_with_status_code(self) -> None:
        """Test HunterAPIError with status code."""
        error = HunterAPIError('API key is invalid', status_code=401)
        assert error.message == 'API key is invalid'
        assert error.status_code == 401
        assert str(error) == 'HunterAPIError(401): API key is invalid'

    def test_hunter_api_error_without_status_code(self) -> None:
        """Test HunterAPIError without status code."""
        error = HunterAPIError('Connection timeout')
        assert error.message == 'Connection timeout'
        assert error.status_code is None
        assert str(error) == 'HunterAPIError: Connection timeout'

    def test_hunter_api_error_inheritance(self) -> None:
        """Test that HunterAPIError inherits from Exception."""
        error = HunterAPIError('Test error')
        assert isinstance(error, Exception)
