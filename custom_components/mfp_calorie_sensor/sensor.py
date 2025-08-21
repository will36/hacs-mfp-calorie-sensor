from __future__ import annotations
from homeassistant.components.sensor import SensorEntity
from homeassistant.core import HomeAssistant
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([MFPCaloriesSensor(coordinator)])

class MFPCaloriesSensor(CoordinatorEntity, SensorEntity):
    _attr_name = "MyFitnessPal Calories (Today)"
    _attr_icon = "mdi:food"
    _attr_native_unit_of_measurement = "kcal"
    _attr_unique_id = "mfp_calories_today"

    @property
    def native_value(self):
        return self.coordinator.data.get("calories")

    @property
    def extra_state_attributes(self):
        return {
            "date": self.coordinator.data.get("date"),
            "timezone": self.coordinator.data.get("timezone"),
            "source": "myfitnesspal",
        }
