---
name: kicad-pcb-design
description: "Use when editing or reviewing this alarm panel's KiCad schematic, PCB layout, footprints, symbols, library tables, routing, clearances, or mechanical fit."
---
# KiCad PCB Design

1. Confirm whether the target is `hardware/alarm-panel-v1/KiCAD/` (preserved prototype) or `hardware/alarm-panel-v2/KiCAD/`. Check the [V2 status record](../../../hardware/alarm-panel-v2/docs/README.md), read the current saved project, and inspect Git status before modifying it.
2. Inspect only the relevant schematic, PCB geometry, project settings, libraries, and references. The saved design takes precedence over old tool output and scripts; preserve user-edited placement, routing, labels, connector order, and orientation unless asked otherwise.
3. If a desired placement or clearance is uncertain, ask for a rough user placement before extensive iteration and explain the required space and reason.
4. Before changing connectivity or footprints, cross-check schematic symbol pin numbers, footprint pad numbers, board nets, and the affected netlist. Check the exact component/module mechanical drawing and datasheet. Do not infer missing dimensions or pinouts.
5. Preserve project dependencies and `${KIPRJMOD}` paths. Be alert that the V1 footprint table contains a workstation-specific `Custom.pretty` path; do not rewrite the V1 project as an incidental V2 change. The V2 seed has its own local custom footprints and library table.
6. Do not run fresh-board generators, resizing, label-regeneration, or other modifying scripts on the live project until their target and effects on saved user edits are understood. Existing `tools/pcb/` scripts target V1 unless deliberately adapted.
7. Consider power-entry protection, return paths, switching-current loops, local decoupling, signal integrity, antenna clearance, boot strapping, field wiring and ESD only in relation to evidenced circuit requirements. Do not prescribe trace widths, vias, copper pours, or thermal performance without the actual load, stackup, design rules, manufacturer options and available geometry.
8. Preserve applicable design intent while distinguishing v1-specific assumptions from v2 requirements. V1's 2-layer, 1.6 mm, 1 oz copper, 10 °C trace-rise and JLCPCB assumptions are not automatically V2 specifications.
9. After edits, run the narrowest relevant check; use ERC for schematic changes, DRC for board/footprint/geometry changes, and a netlist or connectivity comparison when nets change. Use the project's KiCad CLI and `pcbnew` Python environment when available. Consult [design validation](../design-validation/SKILL.md) for evidence and reporting.

## Project references

- [Project source authority](../../../docs/project-source-of-truth.md)
- V1 KiCad project and local libraries: `hardware/alarm-panel-v1/KiCAD/`
-- V1 constraints: `hardware/alarm-panel-v1/docs/`
- V2 project status and dependencies: `hardware/alarm-panel-v2/README.md`
-- V2 review and release checklist: `hardware/alarm-panel-v2/docs/workflow-checklist.md`
