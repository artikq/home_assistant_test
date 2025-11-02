"""Platform for Hello World sensor integration."""
import logging

from homeassistant.components.sensor import SensorEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.typing import ConfigType, DiscoveryInfoType

_LOGGER = logging.getLogger(__name__)


async def async_setup_platform(
    hass: HomeAssistant,
    config: ConfigType,
    async_add_entities: AddEntitiesCallback,
    discovery_info: DiscoveryInfoType | None = None,
) -> None:
    """Set up the Hello World sensor platform."""
    _LOGGER.info("Setting up Hello World sensor platform")
    async_add_entities([HelloWorldSensor()], True)


class HelloWorldSensor(SensorEntity):
    """Representation of a Hello World Sensor."""

    def __init__(self):
        """Initialize the sensor."""
        self._attr_name = "Hello World"
        self._attr_unique_id = "hello_world_sensor"
        self._state = "Hello World!"

    @property
    def state(self):
        """Return the state of the sensor."""
        return self._state

    @property
    def icon(self):
        """Return the icon to use in the frontend."""
        return "mdi:hand-wave"

    async def async_update(self):
        """Fetch new state data for the sensor."""
        _LOGGER.debug("Hello World sensor updated")
        # In a real sensor, you would fetch data here
        self._state = "Hello World!"
