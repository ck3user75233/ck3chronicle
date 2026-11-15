# Watcher — early playset and single capture at CK3 exit

Current receiving reference, 11 November 2026. **TREK-19 / TREK-18.**

The Owner's capture design remains: preserve the playset once about three minutes
after the process is first observed, bind it to that session, and capture error.log
once at observed exit. Short sessions use available same-session exit debug evidence.
Unavailable playset context is reported explicitly while diagnostic capture proceeds.
Existing health, progress, observer and graceful-stop behavior remains part of the
application. Stored snapshots, captures and Runs are retained.

Source delivery is **TREK-19 CMT-397**. Pipeline received the source and early-time
validation on **CMT-404**. **TREK-18 CMT-395** records control-repair receipt;
**TREK-10 CMT-393** supplies the supported-launcher recovery reference to L&D.

Use [the Watcher handoff](../watcher/EARLY_PLAYSET_EXIT_CAPTURE.md) for source pins,
provenance fields and evidence, and [Pipeline's receipt](../task10/PIPELINE_V74_RECEIVING_HANDOFF.md)
for the completed validator and installed receiving results.

Watcher now supplies concrete receiving repairs and technical clarification as
needed. L&D integrates launcher recovery and verifies the final installed route.
A complete natural exit-to-Run observation remains part of final acceptance.
Record new observations and receipts on the existing records using the
[common coordination instructions](WORKING_AGREEMENT.md).
