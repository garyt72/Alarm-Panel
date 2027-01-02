# Alarm Panel Hardware V2 Work Area

The `KiCAD/` directory is a separate KiCad work area for the hardware-v2 redesign, originally seeded from the committed prototype at `v1.0-prototype` / commit `7b9e85e`. The schematic and PCB have since been edited for V2. They remain work in progress, not an approved circuit or validated manufacturing design. Open `KiCAD/Alarm Panel V2.kicad_pro` to load the project.

The original prototype remains in `hardware/alarm-panel-v1/KiCAD/`; it has not been edited. Prototype Gerbers are under that project, and its enclosure is in `hardware/alarm-panel-v1/enclosure/`. `enclosure/` in this directory is a copied V1 placeholder, not a V2 design or validated manufacturing output.

## Project dependencies

- `KiCAD/fp-lib-table` resolves both footprint libraries relative to this project with `${KIPRJMOD}`.
- `KiCAD/sym-lib-table` and `KiCAD/symbols/AlarmPanel.kicad_sym` provide the copied project-local symbol library.
- `KiCAD/footprints/AlarmPanel_THT.pretty/` preserves footprints referenced by the seed.
- `KiCAD/footprints/Custom.pretty/` contains the three custom footprints referenced by the seed schematic and board, copied into the repository from the workstation-local library so this project does not depend on that absolute path.
- `KiCAD/3d-models/` contains the project-local STEP models referenced by the copied board. Standard KiCad 3D models still rely on the KiCad installation's configured model environment.

Keep v2 library and model paths project-relative where possible. Do not update or redirect the prototype's library tables as part of v2 work.

## Firmware and hardware interfaces

The prototype uses `esphome/alarm-panel-oled.yaml`; V2 has a separate development entry point at `esphome/alarm-panel-v2.yaml`. The V2 file currently starts as an independent copy, so its inherited GPIO and peripheral assignments are not verified for the V2 hardware. Do not flash it until those mappings have been reviewed against the V2 schematic. Prototype assignments are documented in the prototype configuration and `../alarm-panel-v1/docs/pinout-and-ethernet.md`.

Record proposed and verified v2 connector-to-GPIO/peripheral mappings in `docs/pin-mapping.md` after the schematic and selected parts establish them. Do not infer a v2 pinout from the inherited seed.

## Revision and release workflow

Use the checklist in `docs/workflow-checklist.md` for each revision. Store reviewed release evidence under `releases/<revision>/` as described in `releases/README.md`. Do not reuse the prototype's Gerbers or mark an inherited file reviewed for v2.
