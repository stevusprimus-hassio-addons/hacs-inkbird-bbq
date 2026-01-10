"""The INKBIRD Bluetooth integration."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform

from .const import CONF_DEVICE_DATA, CONF_DEVICE_TYPE
from .coordinator import INKBIRDBBQActiveBluetoothProcessorCoordinator

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant

type INKBIRDBBQConfigEntry = ConfigEntry[INKBIRDBBQActiveBluetoothProcessorCoordinator]

PLATFORMS: list[Platform] = [Platform.SENSOR]


async def async_setup_entry(hass: HomeAssistant, entry: INKBIRDBBQConfigEntry) -> bool:
    """Set up INKBIRD BLE device from a config entry."""
    if entry.unique_id is None:
        return False
    device_type: str | None = entry.data.get(CONF_DEVICE_TYPE)
    device_data: dict[str, Any] | None = entry.data.get(CONF_DEVICE_DATA)
    coordinator = INKBIRDBBQActiveBluetoothProcessorCoordinator(
        hass, entry, device_type, device_data
    )
    await coordinator.async_init()
    entry.runtime_data = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    # only start after all platforms have had a chance to subscribe
    entry.async_on_unload(coordinator.async_start())
    return True


async def async_unload_entry(hass: HomeAssistant, entry: INKBIRDBBQConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
