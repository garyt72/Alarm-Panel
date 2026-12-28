---
name: design-validation
description: "Use when running or interpreting KiCad ERC/DRC, schematic-to-PCB netlists, ESPHome config checks, BOM reviews, fabrication release checks, assembly inspection, or bring-up verification."
---
# Design Validation

Choose checks from the change and target revision; do not claim a check that was not run.

1. Confirm the exact source revision and saved artifacts under review. Record command/tool version, inputs, and generated report locations.
2. For schematic edits, run ERC and review every finding, exclusion and waiver. For board or footprint edits, refill zones as appropriate, run DRC, and inspect unrouted or unintended connectivity. For electrical changes, compare a generated netlist and the schematic/PCB pad nets. Use the project's KiCad CLI and `pcbnew` Python environment when available.
3. For firmware edits, validate the specific ESPHome YAML with the installed version. Separate YAML/schema acceptance from confirmation that pin behavior, startup and electrical interfaces suit the actual hardware.
4. Review BOM fields and orderable parts against approved datasheets and the reviewed design; mark unknown selections or substitutions as unresolved rather than filling gaps by assumption.
5. Check fabrication outputs against the exact released board revision and declared manufacturer options. Retain reports, output date, source revision, review decisions and open findings in that revision's release evidence.
6. For assembly and bring-up evidence, follow the approved revision checklist and record the board revision, procedure, results, deviations, and unresolved issues. Do not infer physical validation from CAD or configuration checks.
7. Lead reviews with actionable findings ordered by risk/severity. Cite the affected file/component/net, evidence and next action; distinguish pass, fail, waived, not run, and blocked states.

## Limits

- A clean ERC/DRC does not establish correct electrical operation, firmware compatibility, safe thermal performance, or manufacturability by itself.
- A placement-only board cannot be described as routed or electrically verified.
- V1 reports and fabrication outputs do not validate V2; see the [V2 status record](../../../hardware/alarm-panel-v2/docs/README.md).
- The V1 checklist contains project-specific starting assumptions. Confirm current design and manufacturer data before treating any as a release criterion.

## Project references

- [Revision checklist](../../../hardware/alarm-panel-v2/docs/workflow-checklist.md)
- [Release evidence structure](../../../hardware/alarm-panel-v2/releases/README.md)
- [V1 PCB checklist](../../../hardware/alarm-panel-v1/docs/pcb-completion-checklist.md)
- [ESPHome firmware workflow](../esphome-firmware/SKILL.md)
