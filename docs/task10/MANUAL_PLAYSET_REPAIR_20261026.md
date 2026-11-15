# Manual ingestion and missing-playset repair — 26 October 2026

Owner requested a standalone report for `20261025-OZGZ4E`, identified that its
available `debug.log` should supply the playset, then directed: “well you need to
fix that”. This task covers complete manual ingestion and the specific missing
playset, alongside the report. Production activation is **complete and verified**.

## Live acceptance — 26 October 2026

Owner executed the prepared command at 02:42 HKT. A fresh managed public-handler
check at 06:03 HKT passed: installed r4d application identity matches acceptance,
all 128 stored members exactly match recovered membership, and the Run identity,
counts, lineage, diagnostic records and review metadata are unchanged. Watcher
polls advanced 3492→3496 and observer iterations advanced with the accepted
instances. Active processing is zero and no fatal failure is reported. Watcher
still reports 22 retry-waiting items; this verification does not claim those
separate queued items are resolved or that a new post-activation game cycle ran.

Evidence: `activation-20261025T184225016537Z/completed.json` and
`live-managed-verification.json` in the evidence directory below. The report's
`live-playset-verification.json` records fresh stored membership and provenance.
Database backup and original runtime are retained. Do not rerun the one-use
activation command. Preparation instructions below describe the completed step.

## Confirmed defect

The installed r4c `pipeline.ingestion._protect_manual` copied only `error.log`.
The manually ingested OZGZ4E therefore stored `playset_captured=false`, although
the co-located debug log remained available. Current error.log SHA-256 exactly
matches the stored Run:
`69a39c57bd44a4ef21e1a94c9c26d1cd0054f69a12a710c1a62c279e3e5ca663`.
The existing extractor recovered 128 members without warnings. Debug SHA-256:
`08256a61fd5f86eb9f7033995e2cadf4454d3b386e56e85cb77bd9a9474b32b2`.
No historical first-bad revision has been established.

## Implementation

`harvester.protect_manual_log` protects error.log and its sibling debug.log,
uses the existing playset extractor and template writer before publication,
checks the error source remained stable through the paired copy, and preserves
secondary-evidence failures and descriptor warnings in capture metadata.
Ingestion surfaces those warnings. A missing debug log still permits useful
error-only ingestion, with an explicit warning. Ordinary duplicate behavior is
unchanged; it never silently rewrites an accepted Run.

The owner-requested completion is explicit:

```python
client.submit('complete_run_playset', {
    'run_id': '20261025-OZGZ4E',
    'capture_directory': protected_paired_capture,
})
```

This is a **control-only** operation. Reporting access remains read-only.
Preparation verifies the protected error-log hash against the existing Run,
validates playset.json and its debug hash/capture timestamp, then the existing
single database worker fills only absent membership in one transaction. Known
membership cannot be replaced; identical repeats are idempotent. The Run ID,
counts, diagnostics, processing lineage and review files remain unchanged.
`facts.playset_completion` records the completion time, protected pair path and
pair identity. The original review manifest deliberately remains the historical
processing-time snapshot, including its original absent-playset fact; current
membership is read through `read_playset`.

This explicit completion addresses the Owner's current defect instruction. It
does not authorize a historical backfill campaign, schema migration, replay,
automatic enrichment on duplicate ingestion, or replacement of known metadata.

## Genuine verification

Evidence directory: `.codex-tmp/manual-playset-fix-20261026/`.

- `verification.json`: genuine current pair ingested through the public handler
  into disposable storage; all 128 members retained, no warnings, original
  diagnostic counts reproduced, duplicate behavior preserved.
- `completion-verification.json`: the original genuine error-only capture was
  ingested into disposable storage, then completed from the genuine paired
  capture through the public handler. Diagnostics, counters, identity, lineage,
  review bytes and original manifest stayed identical. Repeat was idempotent.
- `installed-verification.json`: same genuine ingestion checks passed using the
  prepared installed replacement.
- `installed-completion-verification.json`: installed repair-path result, when
  present. No synthetic diagnostic histories or injected failures were used.
- Runtime logging ownership checker passed. Missing-debug, concurrent mutation,
  conflict/commit-failure paths are code-reviewed, not fault-injection passes.

## Prepared runtime and activation

Activated installation:
`.ck3chronicle/installations/watcher-runtime-r4d-manual-playset-20261026`.
The old r4c installation and retained wheel are unchanged. New wheel SHA-256:
`2fee924bc1441c8099de04f5427aadf19b3b189a4fb187c4d704a2c607df1d50`.
Five owning modules differ: harvester, ingestion, repository, request_handler,
database_handler. `preparation.json` pins both versions and 1,481 installed files.
The production database, selected classifier/model, configuration values and
reporting SID grant are unchanged.

Prepared command, with CK3 closed, in ordinary Owner PowerShell:

```powershell
& 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\Activate-Manual-Playset-Fix.ps1'
```

Why an ordinary Owner launch is necessary: the managed session's production
control-pipe inspection returns WinError 5, Access is denied. It cannot stop or
replace those workers or submit the write operation. No permissions are weakened
and no alternate database writer is used.

The helper authenticates artifacts and identities, requires idle CK3/workers,
gracefully stops all three old workers with creation-bound exit confirmation,
preserves a quiescent database/configuration backup, launches the replacement,
completes OZGZ4E, verifies unchanged diagnostics and running Watcher progress,
and updates the ordinary start/ingest launchers. It preserves a one-use marker
and partial evidence on failure; do not blindly repeat an interrupted activation.
Only the five-run report helper's runtime pointer is updated for subsequent
reporting calls. Other clients that pin r4c must adopt the new installation.

After Owner execution, verify public managed `get_run` / `read_playset`, the
new runtime identity and active Watcher/observer; regenerate the standalone
report's playset-status note from that result. Do not claim live activation from
the disposable checks.

## Report

`.codex-tmp/run-OZGZ4E-report-20261026/report.html` and compact `agent-report.json`
contain the standalone top 20, two qualifying syntax/parse files (seven native
emissions), every selected location, and providers for all 61 logged paths.
Provider attribution uses recovered-debug order now verified against the repaired
stored membership; the original omission remains explicit in provenance. No mod scripts were
reviewed or edited. Desktop/mobile browser and count checks passed.
