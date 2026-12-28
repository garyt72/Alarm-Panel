---
name: esphome-firmware
description: "Use when reviewing or editing this alarm panel's ESPHome YAML, GPIO mappings, ESP32 boot behavior, Wi-Fi/Ethernet, entities, automations, OTA, or firmware-to-PCB compatibility."
---
# ESPHome Firmware

1. Identify the target config: `esphome/alarm-panel-oled.yaml` is V1; `esphome/alarm-panel-v2.yaml` is the separate V2 development entry point. Inspect the live file, its packages/substitutions, selected board/framework, and matching KiCad revision before pin or behavior guidance.
2. For V2, consult the [revision status](../../../hardware/alarm-panel-v2/docs/README.md) and treat GPIO/peripheral assignments as unconfirmed until checked against the reviewed schematic and selected ESP32/module. Track confirmed assignments in [the V2 pin-mapping record](../../../hardware/alarm-panel-v2/docs/pin-mapping.md).
3. Build an explicit GPIO-to-function map. Check the exact chip and carrier/module for strapping behavior, input-only and pull-up capabilities, peripheral routing, voltage/current limits, external circuitry, startup states, and interactions with the connected load. Separate ESP32-family facts from board-specific circuitry. Ask a focused question if the exact MCU, board revision, or external circuit cannot be established and it affects safety.
4. Review active polarity, restore modes, boot transients, debounce/filter timing, alarm arming, siren outputs, Ethernet/Wi-Fi transitions, and network/security behavior against the requested change. Preserve unrelated automations and entity IDs; do not weaken network security or silently alter alarm/siren behavior.
5. For long or noisy field wiring, discuss filtering, biasing, ESD and grounding only when relevant; do not prescribe component values without electrical context.
6. Preserve `!secret` references. Never inspect, print, copy into documentation, or change secret values unless explicitly requested and safe.
7. Record the installed ESPHome version and validate using the [repository validation instructions](../../../esphome/README.md). Compare the local version with the user's production ESPHome version; they are not synchronized automatically. `esphome config` parses the YAML and validates ESPHome's component schemas, so a separate generic YAML syntax validator is redundant. Use a YAML linter only when style checking is requested; account for ESPHome tags such as `!secret`, and do not treat a lint pass as ESPHome validation.
8. Distinguish YAML parsing, ESPHome schema, remote-resource/network, and hardware-compatibility results. Report the exact failure and tool version; do not retry or change unrelated settings to hide a deterministic schema error. Never use `--show-secrets`.
9. For pin reviews, report a concise table with GPIO, configured role, capability/boot concern, and recommendation. Lead with actionable findings and cite the target YAML section or concrete GPIO/component.

## Project references

- V1 pinout and behavior: `esphome/alarm-panel-oled.yaml` and `hardware/alarm-panel-v1/docs/pinout-and-ethernet.md`.
- V2 mapping status and hardware boundaries: `hardware/alarm-panel-v2/docs/pin-mapping.md` and [V2 preparation](../../../hardware/alarm-panel-v2/docs/README.md).
- Resolve conflicting runtime, schematic, board and measurement evidence using [the source-of-truth guide](../../../docs/project-source-of-truth.md).
