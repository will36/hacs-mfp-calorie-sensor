from __future__ import annotations
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResult

from .const import (
    DOMAIN,
    CONF_USERNAME,
    CONF_PASSWORD,
    CONF_TIMEZONE,
    CONF_SCAN_INTERVAL,
    DEFAULT_TIMEZONE,
    DEFAULT_SCAN_INTERVAL,
)

STEP_USER_DATA_SCHEMA = vol.Schema({
    vol.Required(CONF_USERNAME): str,
    vol.Required(CONF_PASSWORD): str,
    vol.Optional(CONF_TIMEZONE, default=DEFAULT_TIMEZONE): str,
    vol.Optional(CONF_SCAN_INTERVAL, default=DEFAULT_SCAN_INTERVAL): int,
})

class ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None) -> FlowResult:
        if user_input is None:
            return self.async_show_form(step_id="user", data_schema=STEP_USER_DATA_SCHEMA)

        # Try a quick login to validate creds (optional, best-effort)
        errors = {}
        try:
            await self.hass.async_add_executor_job(self._validate_login, user_input[CONF_USERNAME], user_input[CONF_PASSWORD])
        except Exception:
            errors["base"] = "auth"

        if errors:
            return self.async_show_form(step_id="user", data_schema=STEP_USER_DATA_SCHEMA, errors=errors)

        await self.async_set_unique_id(user_input[CONF_USERNAME].lower())
        self._abort_if_unique_id_configured()

        return self.async_create_entry(title="MyFitnessPal", data=user_input)

    def _validate_login(self, username: str, password: str) -> None:
        import myfitnesspal
        client = myfitnesspal.Client(username, password)
        # simple call to assert login works
        client.get_date(2001, 1, 1)

    async def async_step_import(self, user_input=None):
        return await self.async_step_user(user_input)
