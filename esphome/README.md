# ESPHome Validation

The two ESPHome entry points are `alarm-panel-oled.yaml` (prototype) and `alarm-panel-v2.yaml` (V2 development). The local validation environment uses an unpinned ESPHome installation.

## Set up and update the local environment

From the repository root in PowerShell:

```powershell
py -3.13 -m venv esphome\.venv
.\esphome\.venv\Scripts\python.exe -m pip install -r esphome\requirements-validation.txt
```

The `.venv` and ESPHome download/cache data are ignored by Git. Upgrade the local validator when your Home Assistant ESPHome instance is updated:

```powershell
.\esphome\.venv\Scripts\python.exe -m pip install --upgrade -r esphome\requirements-validation.txt
```

The local environment is independent of Home Assistant and does not update or synchronize automatically. The upgrade command installs the latest available release, which might differ from production. Compare the version printed by the validator with the production ESPHome version; use an explicitly selected version locally if you need an exact match.

## Validate both configurations

From the repository root:

```powershell
.\esphome\.venv\Scripts\python.exe tools\esphome\validate_configs.py
```

The script reports the ESPHome version installed alongside the Python interpreter running it, then invokes that environment's `esphome config` separately on both files. It does not use `--show-secrets`. ESPHome config parsing includes YAML syntax and ESPHome schema validation, so a separate generic YAML syntax checker is not needed. A style linter is optional and must be configured for ESPHome's `!secret` tags; it does not replace `esphome config`.

Validation may still need network access for remote font resources declared in the YAML. If a run fails, distinguish remote download errors from deterministic ESPHome schema errors and use the exact diagnostic; the script does not retry or hide failures.

Both configs currently use a 10 MHz W5500 SPI clock. Confirm the V2 setting against the eventual V2 hardware before treating it as a design decision.
