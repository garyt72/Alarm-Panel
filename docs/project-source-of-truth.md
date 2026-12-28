# Project Source of Truth

Use the files below according to the question being answered. No single file describes runtime behavior, electrical intent, and physical hardware equally well.

## Runtime Firmware

- `esphome/alarm-panel-oled.yaml` is authoritative for prototype firmware behavior and its GPIO-to-entity mapping.
- `esphome/alarm-panel-v2.yaml` is the separate hardware V2 development entry point. Its initial contents are copied from the prototype; inherited hardware-dependent settings are unverified and must be reconciled against the V2 schematic before deployment.
- Follow included packages and substitutions when the configuration uses them. Keep secrets as `!secret` references; secret values are not design documentation and must not be exposed.

## Electrical Design and Physical Board

- `hardware/alarm-panel-v1/KiCAD/` is the preserved THT/development-board prototype. Its `Alarm Panel.kicad_sch` and `Alarm Panel.kicad_pcb` describe that prototype; check both when tracing a connection and do not assume they are synchronized.
- `hardware/alarm-panel-v2/KiCAD/` is a separate work area whose initial KiCad files were copied from the prototype as a migration seed. They are not authoritative for a redesigned or validated v2 circuit until the v2 revisions are deliberately updated and reviewed.
- Each project has its own KiCad project settings and local libraries. Verify the exact component and module revision before applying datasheet limits or mechanical dimensions. Keep project library paths relative where possible; see the v2 project's README for its local dependency handling.
- For a prototype's as-built behavior, use measurements and observations for that exact board revision. If those conflict with the KiCad design, report the discrepancy and identify which artifact needs reconciliation; do not silently substitute one for the other.

## Supporting References

- `hardware/alarm-panel-v1/docs/` contains prototype design briefs, pinout summaries, checklists, mockups, and reference images. `hardware/alarm-panel-v2/docs/` contains v2 preparation and revision workflow records. These documents explain intent and process but do not supersede the relevant live firmware or KiCad revision.
- `hardware/alarm-panel-v2/enclosure/` is currently a copy of the V1 enclosure for placeholder/reference purposes only. It is not evidence of V2 fit or approval.
- `tools/pcb/` contains scripts that generate or modify design files. A script is not the authority for the current design state; inspect its effects and the saved outputs before running it.
- `README.md` describes repository organization and setup, not detailed electrical connectivity or current runtime behavior.

## Resolving Conflicts

1. Establish whether the question concerns firmware behavior, schematic intent, saved PCB implementation, or measured hardware.
2. Read the corresponding current source file and its directly related artifact. For connectivity questions, compare the schematic, board pad nets, and firmware mapping.
3. If current sources disagree, state the conflict with the relevant files and avoid claiming the design is verified until it is reconciled. Use exact part datasheets for component ratings and user-confirmed measurements for the specific prototype's as-built facts.
4. After an approved prototype change, update dependent summaries in `hardware/alarm-panel-v1/docs/`. For v2 changes, update the corresponding `hardware/alarm-panel-v2/docs/` revision and validation records.