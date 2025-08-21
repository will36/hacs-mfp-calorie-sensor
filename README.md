# MyFitnessPal Calorie Sensor (HACS)
A Home Assistant custom integration that logs into **MyFitnessPal** and publishes **today's total calories** as a sensor.

> **Disclaimer**: Uses an unofficial library that screen-scrapes MFP. It may break without notice and could violate MFP ToS. Proceed at your own risk.

## Install (HACS)
1. Push this repo to GitHub (public or private).
2. In Home Assistant, open **HACS → Integrations → ⋮ → Custom repositories**.
3. Add your repo URL and set category to **Integration**.
4. Install **MyFitnessPal Calorie Sensor** from HACS and **Restart** HA when prompted.
5. Go to **Settings → Devices & Services → + Add Integration → MyFitnessPal Calorie Sensor** and enter credentials.

## Entities
- `sensor.myfitnesspal_calories_today` — integer kcal for your locale day.

## Options
- **Timezone** (default `Australia/Brisbane`)
- **Update interval** (default 15 minutes)

## Security
Credentials are stored in HA's encrypted storage (Config Entries). Avoid accounts with MFA (or use app passwords if available).

## Troubleshooting
- If login fails, verify credentials/MFA.
- If values are 0, ensure you've logged any foods for the day.
- Check HA logs for `mfp_calorie_sensor` messages.
