"""Tests for data models."""

import pytest
from hunter_client.models import (
    DomainSearchResponse,
    Email,
    EmailFinderResponse,
    EmailVerifierResponse,
    Source,
)


class TestModels:
    """Test cases for data models."""

    def test_source_model(self) -> None:
        """Test Source model."""
        source = Source(
            domain='example.com',
            uri='https://example.com/about',
            extracted_on='2024-01-01',
            still_on_page=True,
        )
        assert source.domain == 'example.com'
        assert source.uri == 'https://example.com/about'
        assert source.still_on_page is True

    def test_email_model(self) -> None:
        """Test Email model."""
        email = Email(
            value='test@example.com',
            type='personal',
            confidence=90,
            first_name='John',
            last_name='Doe',
        )
        assert email.value == 'test@example.com'
        assert email.type == 'personal'
        assert email.confidence == 90

    def test_domain_search_response(self) -> None:
        """Test DomainSearchResponse model."""
        response = DomainSearchResponse(
            domain='example.com',
            organization='Example Corp',
            emails=[
                Email(value='test1@example.com'),
                Email(value='test2@example.com'),
            ],
        )
        assert response.domain == 'example.com'
        assert response.organization == 'Example Corp'
        assert len(response.emails) == 2

    def test_email_finder_response(self) -> None:
        """Test EmailFinderResponse model."""
        response = EmailFinderResponse(
            email='john.doe@example.com',
            score=85,
            domain='example.com',
            first_name='John',
            last_name='Doe',
        )
        assert response.email == 'john.doe@example.com'
        assert response.score == 85

    def test_email_verifier_response(self) -> None:
        """Test EmailVerifierResponse model."""
        response = EmailVerifierResponse(
            result='deliverable',
            score=98,
            email='test@example.com',
            smtp_check=True,
            mx_records=True,
        )
        assert response.result == 'deliverable'
        assert response.score == 98
        assert response.smtp_check is True

    def test_model_with_none_values(self) -> None:
        """Test models with None values."""
        email = Email(value='test@example.com')
        assert email.value == 'test@example.com'
        assert email.type is None
        assert email.confidence is None
        assert email.sources == []

    def test_model_validation(self) -> None:
        """Test model validation."""
        with pytest.raises(ValueError):
            Email()  # Missing required field 'value'
