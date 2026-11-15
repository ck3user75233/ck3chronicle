# Pipeline — finish the launch application with Reporting

Current continuation, 11 November 2026. **Resume TREK-9.**

## Received inputs

Pipeline delivered the v74 receiving application and setup interface on 10 November:

- TREK-17 **CMT-403**: v74 technical receipt.
- TREK-19 **CMT-404**: early-playset source and validator receipt.
- TREK-20 **CMT-405**: usable receiving application for Reporting.
- TREK-10 **CMT-402**: CMT-263 setup launch-mode selection and repeat preservation.

Use [the technical handoff](../task10/PIPELINE_V74_RECEIVING_HANDOFF.md) for exact
wheel/source/resource identities and genuine evidence. The wheel SHA-256 is
`be8f66e9498a712d1bbe12baa8805d4fce66673f81e20b3e0a23d0be6391892d`.
It selects v74 `af67c265afaa6deda0cce90c` with parser v1.9, matcher-v4 and
error-contract-v2 support. The early-source validator preserves the real early
playset timestamp, source and ordered members alongside the exit capture.

## Remaining delivery

Reporting's current delivery is **TREK-20 CMT-419**, notified on TREK-9 CMT-420.
Use [the file-focused reporting handoff](../task10/REPORTING_FILE_FOCUS_HANDOFF.md)
and its authenticated source package. CMT-419 supersedes CMT-415 source selection.
Reporting's named v74 consumption is complete on TREK-17 CMT-414.

1. Receive CMT-419's source/resources and worked example. Reporting reads
   diagnostic definitions and slot values already stored in SQLite through the
   public handler. The stored representation supplies reAndering and querying;
   processing lineage is descriptive metadata.
2. Build the final application combining that reporting work with the received
   v74, Watcher, setup and runtime-control changes. Authenticate installed
   source/resources and verify affected genuine report workflows using stored data.
   Verify the shared single/window report layout, defaults of 5 diagnostics,
   3 whole mods, 20 files and 5 syntax files, complete selected-file inventories,
   typed NULL values and native review evidence against the delivered genuine cases.
3. Supply L&D with the final wheel/hash, current references, observed results,
   concrete remaining issues and upgrade/rollback procedure. Retain the early
   receiving application as the reference for CMT-403/404/405.
4. Refresh the producer records before integration; record Reporting receipt on
   TREK-20 and final application delivery on TREK-9. Coordinate any concrete
   interface correction with its owning team.

L&D can use the delivered setup interface now. Its supported launcher, scheduled
startup and final installed-user acceptance are tracked on TREK-10/11/16.
Follow [common execution instructions](WORKING_AGREEMENT.md) and the
[current launch index](../TASK10_LAUNCH_COMPLETION_20261107.md).
