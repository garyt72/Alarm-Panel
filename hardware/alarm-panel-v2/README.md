# Alarm Panel Hardware V2 Work Area

This directory is a separate KiCad work area for the hardware-v2 redesign. The project files here are unmodified copies of the committed prototype at `v1.0-prototype` / commit `7b9e85e`. They are a migration seed only: the copied THT footprints, development-board/module footprints, schematic, and PCB are not a v2 design or an approved circuit.

The original prototype remains in `hardware/alarm-panel/`; it has not been moved or edited. Prototype Gerbers and enclosure files remain in their existing locations and are not v2 manufacturing outputs.

## Project dependencies

- `fp-lib-table` resolves both footprint libraries relative to this project with `${KIPRJMOD}`.
- `sym-lib-table` and `symbols/AlarmPanel.kicad_sym` provide the copied project-local symbol library.
- `footprints/AlarmPanel_THT.pretty/` preserves footprints referenced by the seed.
- `footprints/Custom.pretty/` contains the three custom footprints referenced by the seed schematic and board, copied into the repository from the workstation-local library so this project does not depend on that absolute path.
- `3d-models/` contains the project-local STEP models referenced by the copied board. Standard KiCad 3D models still rely on the KiCad installation's configured model environment.

Keep v2 library and model paths project-relative where possible. Do not update or redirect the prototype's library tables as part of v2 work.

## Firmware and hardware interfaces

The prototype uses `esphome/alarm-panel-oled.yaml`; V2 has a separate development entry point at `esphome/alarm-panel-v2.yaml`. The V2 file currently starts as an independent copy, so its inherited GPIO and peripheral assignments are not verified for the V2 hardware. Do not flash it until those mappings have been reviewed against the V2 schematic. Prototype assignments are documented in the prototype configuration and `docs/pcb/pinout-and-ethernet.md`.

Record proposed and verified v2 connector-to-GPIO/peripheral mappings in `docs/hardware-v2/pin-mapping.md` after the schematic and selected parts establish them. Do not infer a v2 pinout from the inherited seed.

## Revision and release workflow

Use the checklist in `docs/hardware-v2/workflow-checklist.md` for each revision. Store reviewed release evidence under `releases/<revision>/` as described in `releases/README.md`. Do not reuse the prototype's Gerbers or mark an inherited file reviewed for v2.
