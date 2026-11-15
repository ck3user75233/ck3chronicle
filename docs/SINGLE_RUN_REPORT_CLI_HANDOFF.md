# Single-run report CLI — 4 November 2026

Historical delivery. The 11 November owner correction replaces new builds with
top 5 diagnostics, 3 whole mods, 20 files and 5 syntax files; full file inventories
and native review remain available together. See
[the current source handoff](task10/REPORTING_FILE_FOCUS_HANDOFF.md).

Owner requested the reusable single-run template as a product CLI command and
in the user guide. `report-single [RUN_ID|latest]` now owns the packaged version
under `src/ck3chronicle/reporting/single_run`. Root CLI registration adds ordinary
foreground logging; no watcher, ingestion, schema or handler-admission changes.

The report preserves top-20 diagnostics and top-five syntax files, exact
locations/templates and current providers, then appends consolidation by file.
Notes are optional escaped plain text. One command writes self-contained HTML,
compact agent JSON and retained evidence; `--render-only` requires no handler or
source rereads. Package data includes the HTML template and syntax selector JSON.
The old `tools/Build-SingleRunReport.ps1` route remains for compatibility with the
running r4e runtime and is not the new packaged CLI.

User-facing documentation:

- [Command reference](user/CLI_REFERENCE.md#single-run-report)
- [Everyday workflow](user/WORKFLOWS.md#create-a-single-run-triage-report)
- [Manual index](user/README.md#find-a-task-quickly)

## Verification and observations

The live handler correctly rejected the development application's differing
runtime identity. No admission checks were bypassed, no live services restarted,
and no production installation or database was changed.

Full CLI verification used an isolated copy of the genuine stored fixture at
`.codex-tmp/in-session-preservation-20261028/genuine-b5237aa4`, including its durable
review shard. That fixture's earlier verification records real protected input
provenance and byte equality. No new ingestion, fabricated diagnostic history,
mock client or injected failure was used. Public reporting access returned Run
`20261027-QATD60`; latest and explicit selection both built successfully, with
20 diagnostic groups, five syntax files and 149 consolidated files. Only one run
was present in this verification database; multiple-run selection/ties are not
new acceptance evidence from this check.

Commentary-only re-render and existing-output refusal passed. Source validation
found two real missing Workshop roots; the report now preserves candidates and
discloses incomplete validation instead of aborting or claiming winners. The
validation copy deliberately omitted optional protected captures while retaining
durable review evidence, exercising the documented coverage disclosure.

Browser checks verified main/appendix ranking counts, each file's diagnostic sum,
all selected case IDs, links, filtering and mobile overflow. The isolated handler
exited normally and the database SHA-256 was unchanged. Evidence:
`.codex-tmp/report-single-cli-verification-r2-20261104/verification.json` and
`browser-check/browser-verification.json`. An initial check failed on incomplete
source coverage; its isolated handler was subsequently stopped through the public
control command. The repair and successful rerun are recorded separately.

Wheel build and resource inventory verified the command, stages, HTML and JSON
assets under `.codex-tmp/report-single-wheel-20261104`. The runtime logging
ownership check passed. Syntax rules remain pinned to stored model revision
`789219fdbd81c8dab950bc93`; other models require a deliberate rule review.
The wheel was also installed into a disposable target: its CLI help and offline
re-render passed, including the two real missing-source issue disclosures in
compact JSON. Receipt: `.codex-tmp/report-single-wheel-20261104/verification.json`.
This installed check made no live handler requests.

## Receiving boundary

This is source/CLI/documentation delivery, not activation of a replacement runtime
or a new distribution release. Pipeline/L&D must include these files and package
data in their normal application/manual delivery. A matching handler/application
is required for live queries; the running installed r4e does not gain this command
from source edits. No production cutover is requested or performed here.


## Owner-requested empty-key syntax inventory — 2026-11-07

Both the packaged single-run analyzer and checkout helper include the persistent
reader's `Failed to read key reference: : ,` formulation in the report's syntax
selection. This does not reclassify every persistent-reader or named-key failure.
The report retains unlocated cases outside the file ranking. Genuine EXI6SX,
SUXSTE and 7ZSIDW records verify 1,257 added units (418/417/422), with the owner's
pasted five blocks matching 410 units in 7ZSIDW. Reanalysis and complete three-run
verification evidence: `.codex-tmp/three-runs-EXI6SX-7ZSIDW-20261107/`.
No stored model, database or installed runtime modification was made.
