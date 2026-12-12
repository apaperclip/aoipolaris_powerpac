"""
Runtime data types for polaris_powerpac.

Access pattern: entry.runtime_data.client / entry.runtime_data.coordinator
"""

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.loader import Integration

    from .api import PolarisPowerpacApiClient
    from .coordinator import PolarisPowerpacDataUpdateCoordinator


type PolarisPowerpacConfigEntry = ConfigEntry[PolarisPowerpacData]


@dataclass
class PolarisPowerpacData:
    """Runtime data stored on the config entry after a successful setup."""

    client: PolarisPowerpacApiClient
    coordinator: PolarisPowerpacDataUpdateCoordinator
    integration: Integration
