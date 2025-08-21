from __future__ import annotations
import logging
from datetime import timedelta
from typing import Any

import pytz
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import (
    DOMAIN,
    CONF_USERNAME,
    CONF_PASSWORD,
    CONF_TIMEZONE,
    DEFAULT_TIMEZONE,
    DEFAULT_SCAN_INTERVAL,
)

_LOGGER = logging.getLogger(__name__)

class MFPCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    def __init__(self, hass: HomeAssistant, entry):
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=entry.options.get("scan_interval", entry.data.get("scan_interval", DEFAULT_SCAN_INTERVAL))),
        )
        self._username = entry.data[CONF_USERNAME]
        self._password = entry.data[CONF_PASSWORD]
        self._tzname = entry.options.get(CONF_TIMEZONE, entry.data.get(CONF_TIMEZONE, DEFAULT_TIMEZONE))

    async def _async_update_data(self) -> dict[str, Any]:
        return await self.hass.async_add_executor_job(self._blocking_fetch)

    def _blocking_fetch(self) -> dict[str, Any]:
        import datetime as dt
        import myfitnesspal

        tz = pytz.timezone(self._tzname or DEFAULT_TIMEZONE)
        today = dt.datetime.now(tz).date()

        client = myfitnesspal.Client(self._username, self._password)
        day = client.get_date(today.year, today.month, today.day)

        calories = None
        try:
            calories = day.totals.get("calories")
        except Exception:
            calories = None

        if calories is None:
            total = 0
            for meal in getattr(day, "meals", []):
                for entry in getattr(meal, "entries", []):
                    try:
                        info = getattr(entry, "nutrition_information", {})
                        total += int(info.get("calories", 0) or 0)
                    except Exception:
                        pass
            calories = total

        try:
            calories = int(round(float(calories or 0)))
        except Exception:
            calories = 0

        return {
            "calories": calories,
            "date": today.isoformat(),
            "timezone": self._tzname,
        }
