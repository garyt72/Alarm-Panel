---
name: hardware-revision-management
description: "Use when changing or documenting prototype/V2 boundaries, hardware revisions, firmware compatibility, pin-map records, migration decisions, release evidence, or version-control handling for this alarm panel."
---
# Hardware Revision Management

1. Read [the source-of-truth guide](../../../docs/project-source-of-truth.md) and [the V2 preparation record](../../../hardware/alarm-panel-v2/docs/README.md). Identify the exact board, schematic, firmware config and evidence for the requested revision.
2. Treat `hardware/alarm-panel-v1/KiCAD/` and `esphome/alarm-panel-oled.yaml` as the preserved V1 prototype. Use the linked V2 preparation record as the canonical status for `hardware/alarm-panel-v2/KiCAD/` and `esphome/alarm-panel-v2.yaml`.
3. Keep implemented facts, proposed architecture, assumptions and unresolved decisions visibly separate. The integrated mixed SMT/THT design is a proposed direction; do not claim V2 parts, electrical interfaces, mappings, BOM or bring-up are approved until evidence is recorded.
4. When a hardware/firmware boundary changes, reconcile the reviewed schematic, board pad/net assignments, ESPHome mapping, connector/interface record and physical test evidence. Record unresolved rows as TBD in `hardware/alarm-panel-v2/docs/pin-mapping.md`.
5. Add revision-specific validation and manufacturing evidence under `hardware/alarm-panel-v2/releases/<revision>/` using `hardware/alarm-panel-v2/docs/workflow-checklist.md`. Never reuse prototype Gerbers or mark copied files as reviewed V2 output.
6. Preserve existing work and history. Before changing branches, tags, commits, or remote state, inspect current refs/status and obtain explicit authorization for the consequential operation. Never force-push or rewrite history as part of routine revision management.

## Project references

- [Revision and architecture status](../../../hardware/alarm-panel-v2/docs/README.md)
- [V2 pin-map record](../../../hardware/alarm-panel-v2/docs/pin-mapping.md)
- [Validation checklist](../../../hardware/alarm-panel-v2/docs/workflow-checklist.md)
- [V2 KiCad project notes](../../../hardware/alarm-panel-v2/README.md)
- [Source authority and conflict resolution](../../../docs/project-source-of-truth.md)
