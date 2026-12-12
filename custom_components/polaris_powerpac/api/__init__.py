"""
API package for polaris_powerpac.

Exception hierarchy:
    PolarisPowerpacApiClientError (base)
    ├── PolarisPowerpacApiClientCommunicationError (network/timeout)
    │   └── PolarisPowerpacApiClientRateLimitError (429, carries retry_after)
    └── PolarisPowerpacApiClientAuthenticationError (401/403)

The coordinator maps them onto ConfigEntryAuthFailed and UpdateFailed; nothing else
in the integration imports this package.
"""

from .client import (
    FAN_SPEEDS,
    PolarisPowerpacApiClient,
    PolarisPowerpacApiClientAuthenticationError,
    PolarisPowerpacApiClientCommunicationError,
    PolarisPowerpacApiClientError,
    PolarisPowerpacApiClientRateLimitError,
)

__all__ = [
    "FAN_SPEEDS",
    "PolarisPowerpacApiClient",
    "PolarisPowerpacApiClientAuthenticationError",
    "PolarisPowerpacApiClientCommunicationError",
    "PolarisPowerpacApiClientError",
    "PolarisPowerpacApiClientRateLimitError",
]
