"""Hunter.io API client library."""

from hunter_client.client import HunterClient
from hunter_client.exceptions import HunterAPIError

__version__ = '0.1.0'

__all__ = [
    'HunterClient',
    'HunterAPIError',
]
