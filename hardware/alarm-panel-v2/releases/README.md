# V2 Release Evidence

Keep manufacturing and verification artifacts separate from the prototype's Gerbers. Create a subdirectory for each explicitly identified v2 PCB revision and retain the evidence used to approve that revision:

```text
releases/<revision>/
|-- schematic-review/
|-- erc/
|-- drc/
|-- bom/
|-- fabrication/
|-- assembly/
`-- bring-up/
```

Include the KiCad-generated outputs and review notes appropriate to each stage, along with the source board/schematic revision they came from. Record open or waived findings rather than treating an absent report as a pass. Do not populate a release directory with prototype outputs.
