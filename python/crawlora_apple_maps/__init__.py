"""Typed Apple Maps client for the Crawlora hosted API."""

from .platform import AppleMapsClient, AsyncAppleMapsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = AppleMapsClient
AsyncClient = AsyncAppleMapsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Apple Maps'
PLATFORM = 'apple-maps'
CONTRACT_REVISION = 'sha256:b09330d63a20a02a60996fc3c6e808c73056cd4d6ece48529ffca4103b3cbb72'

__all__ = [
    "AppleMapsClient", "AsyncAppleMapsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
