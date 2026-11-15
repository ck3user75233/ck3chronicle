# Complete capture from the CLI

## Current source — 10 November 2026

`watch-complete` now protects the current configured error/debug pair directly
and submits ordinary Pipeline ingestion. CK3 must be closed. It never selects an
unfinished session or reads/merges snapshots. Direct genuine paired CLI ingestion
passed without warnings; installed receiving remains Pipeline/L&D work.

See [early-playset/exit-capture delivery](EARLY_PLAYSET_EXIT_CAPTURE.md) for source,
contract and verification. Historical snapshot/merge descriptions below are
superseded; their known defects are deferred with the snapshot feature, not fixed.
Existing snapshots, captures and Runs are preserved.

**Operational completion, 1 November 08:55 HKT:** Owner's ordinary ingestion of
the separately protected current pair completed as `20261101-MVYDSJ`. Public
Run/playset reads confirm 126 members; the current configured error/debug logs
match the stored capture exactly. Watcher, observer and handler are running.
Receipt: `.codex-tmp/watcher-restart-20261101/current-log-confirmed.json`.
The selector defect below remains unresolved; this completion does not validate
mixing an older session's snapshots with a later game's logs.

**1 November finding:** the command's automatic latest-unfinished-session
selection can combine logs from different games. The operational attempt found
an October 29 saved session and newer logs from a different observed CK3 process.
Handler access denied submission; the mixed capture was moved out of pending,
and the original session restored to its 22 snapshots. Do not package/use this
selection unchanged. Current-session logs were preserved separately under
`.codex-tmp/watcher-restart-20261101/current-session-snapshot/`, awaiting ordinary
Owner-session ingestion via `.codex-tmp/Ingest-Last-Session.ps1`. No Run from this
attempt has been claimed. The earlier same-session verification below did not
exercise this mismatch.

With CK3 closed, run:

```powershell
.\.venv\Scripts\python.exe -B -m ck3chronicle.cli --config 'PATH\TO\paths.toml' watch-complete
```

This runs directly; the background watcher does not need to be running. It takes
the current configured CK3 logs, adds a final snapshot to the latest unfinished
session for that log root, and calls the existing finalizer. The original first
playset is retained. If there is no unfinished session, it captures the current
log pair normally. It then calls the existing handler ingestion API and prints
its result. Duplicate handling belongs to Pipeline.

The change is limited to `cli.py` and an optional `session_directory` argument on
`harvester.SessionSnapshots`. Automatic watcher behavior is unchanged. The prior
startup-recovery delivery CMT-323/324 was withdrawn at the Owner's direction;
its source, test and documentation were removed.

Verification used a disposable copy of the genuine 29 October session and the
actual current CK3 logs: 22 saved snapshots plus one final snapshot, 125 ordered
playset members preserved, disposable Run `20261029-ABOHE4`. Public handler
resubmission returned the same Run; original snapshots and live logs were unchanged.
Receipt: `.codex-tmp/watch-complete-20261029/genuine-85358e57/verification.json`.
CLI help, imports, syntax and runtime logging ownership checks passed. The
no-snapshot branch reuses ordinary paired capture; it was not separately exercised.

Pipeline: package these two source changes against r4e. The task-only diff is
`.codex-tmp/watch-complete-20261029/source.patch`. Installed r4e has not been changed,
and no operational ingestion was performed. The command needs the normal handler
control access; the managed session previously received WinError 5 on production.
