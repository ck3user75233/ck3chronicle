# Reporting — report and query the stored diagnostics

Owner clarification incorporated 11 November 2026. **TREK-20 / Task 10F.**

Build reports and queries from the diagnostic definitions, template structure,
slot values, counts and provenance already stored in SQLite. Use the public
handler to retrieve those records. Processing lineage is descriptive metadata.
The stored diagnostic representation is sufficient for rendering and querying.

## Available receiving application

Pipeline delivered the receiving application on **TREK-20 CMT-405** and received
v74 on **TREK-17 CMT-403**. Read the
[application handoff](../task10/PIPELINE_V74_RECEIVING_HANDOFF.md) for exact pins.

- Interpreter: `C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-v74-20261110\installed\runtime\python.exe`
- Configuration: `C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-v74-20261110\acceptance-r2\paths.toml`
- Genuine stored Runs: `20261110-G2Z7O9`, `20261110-QXFZGF`, `20261110-RG18N5`.

QXFZGF includes 12 present-NULL PARAM records. RG18N5 includes four native review
emissions. The handoff identifies the stored evidence and ordinary report checks.
The [v74 delivery](../LEARNER_V74_DELIVERY_20261110.md) provides development reference
examples for the field meanings.

## Deliver

1. Make `report-single` and affected query/preset/export tools use the definitions
   and values returned by `read_diagnostics`. Replace the fixed-package guard and
   runtime model-package reads with stored-data operations. Derive template display
   and diagnostic selection from the stored representation and supported query
   semantics. Keep source-context lookup within its existing reporting feature.
2. Preserve stored PARAM, KEY, ID and VALUE roles, present NULL versus absence,
   raw blank spelling, native text and source spans in filtering and presentation.
3. Verify the reports against the genuine stored Runs above through the supplied
   handler application. Reconcile messages, counts, field presentation, syntax
   selection and review evidence with the retrieved records. Record observed results
   and any concrete remaining issue.
4. Deliver source/resources, a worked report and updated command documentation on
   TREK-20 for Pipeline receipt. Record named v74 consumption on TREK-17. L&D uses
   the worked example in the final manual and installed acceptance.

5. Owner addition, 11 November: make the recent single-/multi-Run reports and
   source-mod addendums reusable through CLI/scripts and supporting JSON templates.
   Accept mod names as inputs, display native review-shard results alongside
   classified messages with their separate counts, and organize/document the
   standalone reporting tools in a dedicated README.

   Owner ranking clarification, 11 November: use top 5 diagnostics overall,
   top 3 error-producing mods (whole mod), top 20 error-producing files by
   occurrence count and top 5 syntax-producing files. Selected files expose
   their complete recorded inventory, so follow-up can address the whole file.
   Build on Data Intelligence's recent error reports.

Refresh TREK-20, TREK-9 and their later delivery comments before receiving inputs.
Use the [common coordination instructions](WORKING_AGREEMENT.md) for checkpoints
and separate delivery/receipt records. Implementation can begin with CMT-405 now.
