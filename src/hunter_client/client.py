"""Hunter.io API client implementation."""

from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from hunter_client.exceptions import HunterAPIError
from hunter_client.models import (
    DomainSearchResponse,
    EmailFinderResponse,
    EmailVerifierResponse,
)


class HunterClient:
    """Client for interacting with Hunter.io API."""

    BASE_URL = 'https://api.hunter.io/v2'
    DEFAULT_TIMEOUT = 30

    def __init__(self, api_key: str, timeout: int | None = None) -> None:
        """Initialize the Hunter.io client.

        Args:
            api_key: Hunter.io API key.
            timeout: Request timeout in seconds.
        """
        self.api_key = api_key
        self.timeout = timeout or self.DEFAULT_TIMEOUT
        self.session = self._create_session()

    def _create_session(self) -> requests.Session:
        """Create a requests session with retry strategy.

        Returns:
            Configured requests session.
        """
        session = requests.Session()
        retry = Retry(
            total=3,
            backoff_factor=0.3,
            status_forcelist=[500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry)
        session.mount('http://', adapter)
        session.mount('https://', adapter)
        return session

    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: dict[str, Any] | None = None,
        json_data: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Make a request to the Hunter.io API.

        Args:
            method: HTTP method.
            endpoint: API endpoint.
            params: Query parameters.
            json_data: JSON data for request body.

        Returns:
            API response data.

        Raises:
            HunterAPIError: If the API request fails.
        """
        url = f'{self.BASE_URL}/{endpoint}'
        
        # Add API key to params
        if params is None:
            params = {}
        params['api_key'] = self.api_key

        try:
            response = self.session.request(
                method=method,
                url=url,
                params=params,
                json=json_data,
                timeout=self.timeout,
            )
            response.raise_for_status()
        except requests.exceptions.RequestException as exc:
            status_code = getattr(exc.response, 'status_code', None)
            raise HunterAPIError(
                message=str(exc),
                status_code=status_code,
            ) from exc

        try:
            response_data = response.json()
        except ValueError as exc:
            raise HunterAPIError(
                message='Invalid JSON response from API',
                status_code=response.status_code,
            ) from exc

        # Check for API errors in response
        if 'errors' in response_data:
            error_message = response_data['errors'][0].get(
                'details',
                'Unknown API error',
            )
            raise HunterAPIError(
                message=error_message,
                status_code=response.status_code,
            )

        return response_data

    def domain_search(
        self,
        domain: str,
        limit: int | None = None,
        offset: int | None = None,
        type_filter: str | None = None,
        seniority: list[str] | None = None,
        department: list[str] | None = None,
    ) -> DomainSearchResponse:
        """Search for email addresses associated with a domain.

        Args:
            domain: The domain to search.
            limit: Maximum number of results to return.
            offset: Number of results to skip.
            type_filter: Filter by email type ('personal' or 'generic').
            seniority: Filter by seniority levels.
            department: Filter by departments.

        Returns:
            Domain search response with email addresses.

        Raises:
            HunterAPIError: If the API request fails.
        """
        params: dict[str, Any] = {'domain': domain}
        
        if limit is not None:
            params['limit'] = limit
        if offset is not None:
            params['offset'] = offset
        if type_filter is not None:
            params['type'] = type_filter
        if seniority:
            params['seniority'] = ','.join(seniority)
        if department:
            params['department'] = ','.join(department)

        response_data = self._make_request('GET', 'domain-search', params=params)
        return DomainSearchResponse(**response_data['data'])

    def email_finder(
        self,
        domain: str,
        first_name: str | None = None,
        last_name: str | None = None,
        full_name: str | None = None,
    ) -> EmailFinderResponse:
        """Find email address for a person at a company.

        Args:
            domain: The company domain.
            first_name: Person's first name.
            last_name: Person's last name.
            full_name: Person's full name (alternative to first/last name).

        Returns:
            Email finder response with the found email.

        Raises:
            HunterAPIError: If the API request fails.
            ValueError: If neither full_name nor both first_name and last_name are provided.
        """
        if not full_name and not (first_name and last_name):
            raise ValueError(
                'Either full_name or both first_name and last_name must be provided',
            )

        params: dict[str, Any] = {'domain': domain}
        
        if full_name:
            params['full_name'] = full_name
        else:
            params['first_name'] = first_name
            params['last_name'] = last_name

        response_data = self._make_request('GET', 'email-finder', params=params)
        return EmailFinderResponse(**response_data['data'])

    def email_verifier(self, email: str) -> EmailVerifierResponse:
        """Verify if an email address is valid and deliverable.

        Args:
            email: The email address to verify.

        Returns:
            Email verification response with validation details.

        Raises:
            HunterAPIError: If the API request fails.
        """
        params = {'email': email}
        response_data = self._make_request('GET', 'email-verifier', params=params)
        return EmailVerifierResponse(**response_data['data'])

    def close(self) -> None:
        """Close the client session."""
        self.session.close()

    def __enter__(self) -> 'HunterClient':
        """Enter the context manager."""
        return self

    def __exit__(self, *args: Any) -> None:
        """Exit the context manager."""
        self.close()
