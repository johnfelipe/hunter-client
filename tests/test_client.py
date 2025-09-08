"""Tests for Hunter.io API client."""

from unittest.mock import MagicMock, patch

import pytest
import requests

from hunter_client import HunterClient, HunterAPIError
from hunter_client.models import (
    DomainSearchResponse,
    EmailFinderResponse,
    EmailVerifierResponse,
)


class TestHunterClient:
    """Test cases for HunterClient class."""

    def test_initialization(self, api_key: str) -> None:
        """Test client initialization."""
        client = HunterClient(api_key=api_key, timeout=60)
        assert client.api_key == api_key
        assert client.timeout == 60
        assert client.session is not None

    def test_default_timeout(self, api_key: str) -> None:
        """Test default timeout value."""
        client = HunterClient(api_key=api_key)
        assert client.timeout == HunterClient.DEFAULT_TIMEOUT

    def test_make_request_success(
        self,
        hunter_client: HunterClient,
        mock_session: MagicMock,
    ) -> None:
        """Test successful API request."""
        mock_response = MagicMock()
        mock_response.json.return_value = {'data': {'test': 'value'}}
        mock_response.status_code = 200
        mock_session.request.return_value = mock_response

        result = hunter_client._make_request('GET', 'test-endpoint')
        
        assert result == {'data': {'test': 'value'}}
        mock_session.request.assert_called_once()

    def test_make_request_http_error(
        self,
        hunter_client: HunterClient,
        mock_session: MagicMock,
    ) -> None:
        """Test API request with HTTP error."""
        mock_session.request.side_effect = requests.exceptions.HTTPError(
            'HTTP Error',
        )

        with pytest.raises(HunterAPIError) as exc_info:
            hunter_client._make_request('GET', 'test-endpoint')
        
        assert 'HTTP Error' in str(exc_info.value)

    def test_make_request_invalid_json(
        self,
        hunter_client: HunterClient,
        mock_session: MagicMock,
    ) -> None:
        """Test API request with invalid JSON response."""
        mock_response = MagicMock()
        mock_response.json.side_effect = ValueError('Invalid JSON')
        mock_response.status_code = 200
        mock_session.request.return_value = mock_response

        with pytest.raises(HunterAPIError) as exc_info:
            hunter_client._make_request('GET', 'test-endpoint')
        
        assert 'Invalid JSON response' in str(exc_info.value)

    def test_make_request_api_error(
        self,
        hunter_client: HunterClient,
        mock_session: MagicMock,
    ) -> None:
        """Test API request with API error in response."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'errors': [{'details': 'API key is invalid'}],
        }
        mock_response.status_code = 401
        mock_session.request.return_value = mock_response

        with pytest.raises(HunterAPIError) as exc_info:
            hunter_client._make_request('GET', 'test-endpoint')
        
        assert 'API key is invalid' in str(exc_info.value)

    def test_domain_search(
        self,
        hunter_client: HunterClient,
        mock_session: MagicMock,
    ) -> None:
        """Test domain search endpoint."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'data': {
                'domain': 'example.com',
                'emails': [
                    {
                        'value': 'test@example.com',
                        'type': 'personal',
                        'confidence': 90,
                    },
                ],
            },
        }
        mock_response.status_code = 200
        mock_session.request.return_value = mock_response

        result = hunter_client.domain_search(
            domain='example.com',
            limit=10,
            type_filter='personal',
        )
        
        assert isinstance(result, DomainSearchResponse)
        assert result.domain == 'example.com'
        assert len(result.emails) == 1
        assert result.emails[0].value == 'test@example.com'

    def test_email_finder(
        self,
        hunter_client: HunterClient,
        mock_session: MagicMock,
    ) -> None:
        """Test email finder endpoint."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'data': {
                'email': 'john.doe@example.com',
                'score': 85,
                'domain': 'example.com',
                'first_name': 'John',
                'last_name': 'Doe',
            },
        }
        mock_response.status_code = 200
        mock_session.request.return_value = mock_response

        result = hunter_client.email_finder(
            domain='example.com',
            first_name='John',
            last_name='Doe',
        )
        
        assert isinstance(result, EmailFinderResponse)
        assert result.email == 'john.doe@example.com'
        assert result.score == 85

    def test_email_finder_with_full_name(
        self,
        hunter_client: HunterClient,
        mock_session: MagicMock,
    ) -> None:
        """Test email finder with full name."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'data': {
                'email': 'john.doe@example.com',
                'full_name': 'John Doe',
            },
        }
        mock_response.status_code = 200
        mock_session.request.return_value = mock_response

        result = hunter_client.email_finder(
            domain='example.com',
            full_name='John Doe',
        )
        
        assert result.email == 'john.doe@example.com'

    def test_email_finder_missing_params(
        self,
        hunter_client: HunterClient,
    ) -> None:
        """Test email finder with missing parameters."""
        with pytest.raises(ValueError) as exc_info:
            hunter_client.email_finder(domain='example.com')
        
        assert 'Either full_name or both first_name and last_name' in str(
            exc_info.value,
        )

    def test_email_verifier(
        self,
        hunter_client: HunterClient,
        mock_session: MagicMock,
    ) -> None:
        """Test email verifier endpoint."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            'data': {
                'result': 'deliverable',
                'score': 98,
                'email': 'test@example.com',
                'smtp_check': True,
                'mx_records': True,
            },
        }
        mock_response.status_code = 200
        mock_session.request.return_value = mock_response

        result = hunter_client.email_verifier('test@example.com')
        
        assert isinstance(result, EmailVerifierResponse)
        assert result.result == 'deliverable'
        assert result.score == 98
        assert result.email == 'test@example.com'

    def test_context_manager(self, api_key: str) -> None:
        """Test client as context manager."""
        with HunterClient(api_key=api_key) as client:
            assert isinstance(client, HunterClient)
            assert client.api_key == api_key

    def test_close(self, hunter_client: HunterClient) -> None:
        """Test closing the client session."""
        mock_session = MagicMock()
        hunter_client.session = mock_session
        hunter_client.close()
        mock_session.close.assert_called_once()
