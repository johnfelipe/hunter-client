"""Pytest configuration and fixtures."""

import pytest
from unittest.mock import MagicMock
from hunter_client import HunterClient


@pytest.fixture
def api_key() -> str:
    """Provide test API key."""
    return 'test_api_key_123'


@pytest.fixture
def hunter_client(api_key: str) -> HunterClient:
    """Provide Hunter client instance."""
    return HunterClient(api_key=api_key)


@pytest.fixture
def mock_session(hunter_client: HunterClient) -> MagicMock:
    """Mock the requests session."""
    mock = MagicMock()
    hunter_client.session = mock
    return mock
