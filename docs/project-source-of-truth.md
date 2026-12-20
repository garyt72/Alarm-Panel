# Project Source of Truth

Use the files below according to the question being answered. No single file describes runtime behavior, electrical intent, and physical hardware equally well.

## Runtime Firmware

- `esphome/alarm-panel-oled.yaml` is authoritative for the configuration ESPHome builds: board and framework selection, GPIO-to-entity mapping, component settings, automations, and network behavior.
- Follow included packages and substitutions when the configuration uses them. Keep secrets as `!secret` references; secret values are not design documentation and must not be exposed.

## Electrical Design and Physical Board

- `hardware/alarm-panel/Alarm Panel.kicad_sch` is the current schematic design intent, including symbols, pin numbers, and named nets.
- `hardware/alarm-panel/Alarm Panel.kicad_pcb` is authoritative for the saved board's footprints, pad assignments, copper, placement, and outline. Check it alongside the schematic when tracing a physical connection; do not assume the schematic and board are synchronized.
- `hardware/alarm-panel/Alarm Panel.kicad_pro` and the project-local footprint and symbol libraries define project settings and library content. Verify the exact component and module revision before applying datasheet limits or mechanical dimensions.
- For a prototype's as-built behavior, use measurements and observations for that exact board revision. If those conflict with the KiCad design, report the discrepancy and identify which artifact needs reconciliation; do not silently substitute one for the other.

## Supporting References

- `docs/pcb/` contains design briefs, pinout summaries, checklists, mockups, and reference images. These explain intent and constraints but may lag behind the saved firmware or KiCad files. Cross-check pin maps and implementation details against the relevant live source.
- `tools/pcb/` contains scripts that generate or modify design files. A script is not the authority for the current design state; inspect its effects and the saved outputs before running it.
- `README.md` describes repository organization and setup, not detailed electrical connectivity or current runtime behavior.

## Resolving Conflicts

1. Establish whether the question concerns firmware behavior, schematic intent, saved PCB implementation, or measured hardware.
2. Read the corresponding current source file and its directly related artifact. For connectivity questions, compare the schematic, board pad nets, and firmware mapping.
3. If current sources disagree, state the conflict with the relevant files and avoid claiming the design is verified until it is reconciled. Use exact part datasheets for component ratings and user-confirmed measurements for the specific prototype's as-built facts.
4. After an approved change, update dependent summaries in `docs/pcb/` so they do not continue to describe the old state.