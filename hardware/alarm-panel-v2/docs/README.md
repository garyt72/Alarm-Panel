# Hardware V2 Preparation

## Revision boundaries

- `hardware/alarm-panel-v1/KiCAD/` is the preserved THT/development-board prototype.
- `hardware/alarm-panel-v2/KiCAD/` is a separate work area seeded from the committed prototype baseline. Its schematic and PCB have since been edited for V2, and its library tables use project-local dependencies. The design is a work in progress, not a reviewed or validated manufacturing design.
- `hardware/alarm-panel-v2/enclosure/` is currently copied from V1 as a placeholder only. It has not been checked against a V2 board or mechanical requirements.
- `v1.0-prototype` identifies the exact committed prototype baseline. Continue development on `hardware/v2-smt`; do not rewrite history or retag an existing release.

## Proposed architecture and current status

The project direction is a major redesign from the THT/development-board prototype to an integrated mixed SMT/THT PCB using individual ICs and appropriate modules rather than development boards. This is a proposal, not a completed migration or approved circuit. The current V2 KiCad project has progressed beyond its copied V1 seed.

The repository supports an ESP32 alarm panel and documents a W5500 Ethernet module and existing power/siren interfaces for V1. It does not yet establish V2 component choices, whether or how those interfaces carry forward, power topology, electrical limits, exact pinout, BOM, or board/firmware compatibility. Those remain open until selected parts, datasheets, a reviewed schematic/PCB, and verification evidence support them. Do not treat inherited V1 settings or constraints as V2 requirements.

## Architecture and migration decisions

1. Keep the existing prototype files, custom libraries, enclosure, documentation, and fabrication outputs in place as the historical reference.
2. Keep `esphome/alarm-panel-oled.yaml` as the prototype firmware and use `esphome/alarm-panel-v2.yaml` as the independent V2 development entry point. The V2 file currently starts as a copy; reconcile hardware-dependent settings before use. Extract stable shared logic into packages only if it becomes useful, rather than coupling configurations while V2 behavior is changing.
3. Keep project-specific symbols, footprints, and 3D models beside the project that uses them. Prefer `${KIPRJMOD}` paths over workstation-specific paths.
4. Treat the copied KiCad project as a migration aid. Review and replace inherited design content deliberately; do not assume the THT/module design is suitable for the integrated SMT/THT board.
5. Keep existing scripts in `tools/pcb/` targeting the prototype unless a script is deliberately extended to accept an explicit project path. Verify the selected project before running any design-modifying script.

## Firmware and pin mapping

The prototype firmware is `esphome/alarm-panel-oled.yaml`; prototype pinout notes are in `../../alarm-panel-v1/docs/pinout-and-ethernet.md`. Those files describe the existing prototype only. The V2 entry point is `esphome/alarm-panel-v2.yaml`, but its inherited pin mapping remains unassigned for V2 until captured and reviewed against the V2 schematic. Track it in [pin-mapping.md](./pin-mapping.md); do not infer assignments from the copied seed.

## Review and release

Use [workflow-checklist.md](./workflow-checklist.md) for schematic review, ERC, PCB DRC, BOM, fabrication, assembly, and bring-up for each revision. Retain the associated evidence in `hardware/alarm-panel-v2/releases/<revision>/` following that folder's [README](../releases/README.md).
