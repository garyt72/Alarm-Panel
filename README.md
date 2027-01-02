# Alarm Panel

ESPHome-based ESP32 alarm controller replacement.

## Repository Layout

```
.
|-- hardware/
|   |-- alarm-panel-v1/
|   |   |-- KiCAD/
|   |   |   |-- Alarm Panel.kicad_pro
|   |   |   |-- fp-lib-table
|   |   |   |-- sym-lib-table
|   |   |   |-- Alarm Panel.kicad_sch
|   |   |   |-- Alarm Panel.kicad_pcb
|   |   |   |-- footprints/
|   |   |   `-- symbols/
|   |   |-- docs/
|   |   `-- enclosure/
|   |       `-- 3d-printing/
|   |-- alarm-panel-v2/
|   |   |-- KiCAD/
|   |   |   |-- Alarm Panel V2.kicad_pro
|   |   |   |-- Alarm Panel V2.kicad_sch
|   |   |   |-- Alarm Panel V2.kicad_pcb
|   |   |   |-- footprints/
|   |   |   |-- symbols/
|   |   |   `-- 3d-models/
|   |   |-- docs/
|   |   |-- enclosure/          # copied V1 placeholder; not validated for V2
|   |   `-- releases/
|-- tools/
|   `-- pcb/
|       |-- project_paths.py
|       `-- *.py
|-- docs/
|   `-- project-source-of-truth.md
|-- esphome/
|   |-- alarm-panel-oled.yaml       # prototype firmware
|   |-- alarm-panel-v2.yaml         # hardware V2 development firmware
|   `-- secrets.yaml
`-- .gitignore
```

## Getting Started

1. The tracked [esphome/secrets.yaml](esphome/secrets.yaml) contains placeholder values; replace them locally before connecting the device to real networks or users.
2. The prototype configuration is [esphome/alarm-panel-oled.yaml](esphome/alarm-panel-oled.yaml); hardware V2 has a separate development configuration at [esphome/alarm-panel-v2.yaml](esphome/alarm-panel-v2.yaml).
3. Compile or upload the prototype with ESPHome, for example:

	```bash
	esphome run esphome/alarm-panel-oled.yaml
	```
   The V2 configuration is an independent copy with distinct development metadata. Its inherited GPIO and peripheral assignments are unverified for V2; review them against the V2 schematic before compiling for deployment or flashing hardware.

## Notes

- See [docs/project-source-of-truth.md](docs/project-source-of-truth.md) for which files govern runtime behavior, electrical intent, physical layout, and conflict resolution.
- `esphome/` holds separate prototype and hardware V2 ESPHome configurations plus shared secrets references. The V2 config currently contains inherited prototype behavior and unverified hardware mappings.
- `esphome/README.md` documents the local ESPHome validation environment and the command for checking both configurations.
- `hardware/alarm-panel-v1/KiCAD/` holds the prototype KiCad project and its project-local footprint and symbol libraries.
- `hardware/alarm-panel-v2/KiCAD/` is a separate KiCad work area seeded from the preserved prototype. Its initial design files are inherited references, not a completed or validated v2 design.
- `hardware/alarm-panel-v1/docs/` contains V1 design notes, pin maps, validation checklists, and reference images.
- `hardware/alarm-panel-v2/docs/` records V2 revision boundaries, pin-mapping status, and the review/release workflow.
- `hardware/alarm-panel-v2/enclosure/` is a copied V1 placeholder only; it is not confirmed to fit or suit V2.
- `tools/pcb/` holds scripts that generate, inspect, or update the KiCad design.
- `hardware/alarm-panel-v1/enclosure/3d-printing/` holds the V1 enclosure models; historical versions are kept under `legacy/`.
- `esphome/secrets.yaml` is a tracked placeholder template. Never replace its placeholders with real credentials in a commit.
- Root-level `secrets.yaml` files are ignored by git for local ESPHome configurations.

## Hardware Notes

The prototype config is based on the ideaspark ESP32 0.96in OLED board used for the alarm-panel-oled device. It uses an SSD1306 128x64 OLED on I2C GPIO21/GPIO22 and keeps the alarm-zone inputs and outputs mapped around that layout. The independent V2 config currently inherits those prototype assignments; none are confirmed for V2.

If you add the W5500 Ethernet module, the four relocated zone inputs must use external pull-up resistors to 3.3V because GPIO34, GPIO35, GPIO36, and GPIO39 do not provide internal pull-ups. A 10 kΩ resistor is the normal starting point, with 4.7 kΩ recommended for longer or noisier runs.

See [hardware/alarm-panel-v1/docs/pinout-and-ethernet.md](hardware/alarm-panel-v1/docs/pinout-and-ethernet.md) for the existing pin-out, the pin-by-pin W5500 migration plan, the updated pin-out, and the resistor guidance.

For PCB work based on the perfboard prototype photos, see [hardware/alarm-panel-v1/docs/pcb-design-brief.md](hardware/alarm-panel-v1/docs/pcb-design-brief.md).

For a human-readable top-down board mockup, see [hardware/alarm-panel-v1/docs/pcb-top-down-mockup.md](hardware/alarm-panel-v1/docs/pcb-top-down-mockup.md).

For the schematic-to-footprint handoff plan, see [hardware/alarm-panel-v1/docs/pcb-schematic-block-plan.md](hardware/alarm-panel-v1/docs/pcb-schematic-block-plan.md).

For the current outstanding design, routing, validation, and JLCPCB release items, see [hardware/alarm-panel-v1/docs/pcb-completion-checklist.md](hardware/alarm-panel-v1/docs/pcb-completion-checklist.md).

Open [hardware/alarm-panel-v1/KiCAD/Alarm Panel.kicad_pro](hardware/alarm-panel-v1/KiCAD/Alarm%20Panel.kicad_pro) in KiCad to load the schematic, board, and project-local footprint library together. The schematic is at [hardware/alarm-panel-v1/KiCAD/Alarm Panel.kicad_sch](hardware/alarm-panel-v1/KiCAD/Alarm%20Panel.kicad_sch).

The prototype board is [hardware/alarm-panel-v1/KiCAD/Alarm Panel.kicad_pcb](hardware/alarm-panel-v1/KiCAD/Alarm%20Panel.kicad_pcb); use [tools/pcb/resize_board_for_rj45_notch.py](tools/pcb/resize_board_for_rj45_notch.py) to adjust its outline while preserving manual placements. It contains the 110 x 80 mm outline, mounting holes, RJ45 notch, connector row, ESP32/W5500 footprints, and preliminary routing. The high-current 12V/siren tracks are sized to 1.1 mm using the documented 1 oz copper and 10°C rise assumptions. The replacement case will be designed around the finalized prototype PCB; see [hardware/alarm-panel-v1/docs/pcb-completion-checklist.md](hardware/alarm-panel-v1/docs/pcb-completion-checklist.md) for remaining prototype electrical and manufacturing checks.

The hardware-v2 project is a separate, unmodified seed copied from the prototype baseline. It does not represent a new electrical design. See [hardware/alarm-panel-v2/docs/README.md](hardware/alarm-panel-v2/docs/README.md) before opening or modifying that project.
