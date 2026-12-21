---
name: circuit-design
description: "Use when creating or reviewing alarm-panel schematics, circuit blocks, power or signal interfaces, protection, IC/module integration, or selecting components from datasheets."
---
# Circuit Design

Use this workflow for electrical intent and part selection. Check the [V2 status record](../../../docs/hardware-v2/README.md) before treating a copied project artifact as a design decision.

1. Identify the target revision and review its live schematic, related PCB, project-local symbols/footprints, and the relevant project notes. Use [the source-of-truth guide](../../../docs/project-source-of-truth.md) to resolve artifact roles.
2. Separate confirmed requirements from proposals and unknowns. Establish exact topology, components, electrical interfaces, rails, limits, and pin assignments from reviewed design evidence rather than inheriting them from V1.
3. For each selected part, use the exact manufacturer part number and current datasheet. Check operating conditions, absolute maximums versus guaranteed limits, package/pinout, thermal and power dissipation, tolerances, availability, and relevant external components. Cite evidence and identify missing data; do not make up specifications or values.
4. Trace each affected signal and power path through symbol pin numbers, schematic nets, footprint pads, PCB connectivity, and firmware role where applicable. Treat MCU GPIO as logic I/O, not a load driver; verify the actual driver stage, voltage compatibility, current paths and returns, protection, startup and fault states, and interface requirements in the context of the circuit.
5. Record an unresolved decision as TBD with the evidence needed to resolve it. Update the appropriate revision documentation only after the decision is supported and approved.
6. For schematic changes, run ERC and inspect the schematic-to-PCB/netlist implications. Use [design validation](../design-validation/SKILL.md) for the applicable verification and release evidence.

## Project references

- V1 schematic and board: `hardware/alarm-panel/Alarm Panel.kicad_sch` and `hardware/alarm-panel/Alarm Panel.kicad_pcb`.
- V2 seed and status: `hardware/alarm-panel-v2/` and [the V2 preparation record](../../../docs/hardware-v2/README.md).
- V1 constraints and circuit context: `docs/pcb/pcb-design-brief.md` and `docs/pcb/pcb-completion-checklist.md`. Treat their THT/module details, 1 oz copper assumption, 10 °C trace-rise target, and JLCPCB baseline as V1 context unless separately approved for V2.
- For field wiring, consider filtering, biasing, ESD and grounding in context; do not prescribe values without electrical and physical evidence.
