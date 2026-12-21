# Hardware V2 Revision Checklist

Use one copy of this checklist per PCB revision or record the same fields in a revision log. A blank or unchecked item is not a pass. Keep reports and review evidence with the matching revision under `hardware/alarm-panel-v2/releases/<revision>/`.

## Revision record

- PCB/schematic revision: TBD
- Source commit: TBD
- Reviewer and review date: TBD
- Open issues or deviations: TBD

## Schematic review and ERC

- [ ] Confirm schematic symbols, pin numbers, power intent, and named nets against selected component documentation.
- [ ] Review the schematic-to-PCB synchronization and intended footprint assignments.
- [ ] Run ERC; retain the report and disposition every finding.
- [ ] Record schematic reviewer, revision, date, and unresolved items.

## PCB review and DRC

- [ ] Review placement, routing, board outline, clearances, and mechanical constraints against the approved schematic and board requirements.
- [ ] Run DRC; retain the report and disposition every finding.
- [ ] Confirm no unintended unconnected items remain and document any intentional exceptions.
- [ ] Refill zones and confirm the saved board corresponds to the reviewed schematic revision.

## BOM and manufacturing package

- [ ] Export the BOM from the reviewed revision; verify designators, quantities, values, footprints, and selected orderable parts against approved sources.
- [ ] Record unresolved substitutions, sourcing constraints, and no-fit items; do not invent part numbers.
- [ ] Generate fabrication outputs from the reviewed board and inspect the complete package before release.
- [ ] Record manufacturer options, output date, and source revision; retain fabrication files and review notes.

## Assembly and bring-up

- [ ] Record assembly instructions, polarity/orientation checks, and assembly inspection results.
- [ ] Record the assembled board revision and any deviations from the BOM or fabrication package.
- [ ] Define and perform staged bring-up checks appropriate to the approved circuit; record equipment, conditions, measurements, and outcomes.
- [ ] Verify firmware configuration and GPIO/peripheral mapping against the reviewed schematic and assembled board; update [pin-mapping.md](./pin-mapping.md) with evidence.
- [ ] Record failures, fixes, retests, and remaining risks before declaring the revision complete.

## Release status

- [ ] Schematic review complete
- [ ] ERC reviewed
- [ ] PCB review complete
- [ ] DRC reviewed
- [ ] BOM reviewed
- [ ] Fabrication package reviewed
- [ ] Assembly documented
- [ ] Bring-up documented
- [ ] Release artifacts archived under the matching revision directory
