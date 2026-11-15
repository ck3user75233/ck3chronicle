# TREK-19 — early playset and one exit capture

10 November 2026. Watcher source delivery; **Pipeline early-provenance receiving
is still required before this combination is ready for installation**. Governing
scope: [Owner continuation](../task10-deliverables/WATCHER_EXIT_CAPTURE_20261110.md).
The immutable source, task-only patch and evidence pins are in
`.codex-tmp/watcher-exit-20261110/delivery/manifest.json`.

The Owner reports destructive overwriting appears to have stopped. This is the
basis for simplifying capture, not a guarantee about future CK3 behavior. Exit
capture preserves only the content remaining at exit; it cannot recover content
CK3 removed earlier. No overwrite investigation or count-based gate is added.

## Acquisition and operator behavior

`watcher.watch_sessions` schedules `on_playset` once, 180 seconds after the
process is first observed. The first eligible polling iteration attempts capture;
the actual time is recorded. Attachment to an already running process starts that
observation interval at attachment, not at an invented launch observation.

`harvester.SessionCapture` uses the existing protected debug copy and extractor.
It does not read error.log during play. Early evidence is retained under
`ROOT_CK3CHRONICLE/session-playsets/<session_id>/early/`, including debug.log,
evidence.json and the capture attempt record. The process PID/image/creation
identity and observation time bind the evidence to this in-memory session. The
guard checks the actual process before and after extraction. There is no periodic
retry, historical session selection or automatic restart recovery.

At observed exit, the same session calls `spool_logs` once: error.log first, final
debug.log second, optional existing crash evidence, completed metadata/playset,
then ordinary pending publication. `WatcherProcessing.on_capture` submits the
ordinary public HandlerClient ingestion request. Existing ingestion deduplication
and retention triggers are unchanged. No acquisition deduplication is introduced.

Without usable early evidence, extract from the protected exit debug.log and
retain its actual exit-capture time. A debug file known to predate the observed
process, a missing/unreadable debug file, or absence of mount emissions cannot
establish the playset. Preserve error.log, record `playset_capture_failure` and
retain unavailable context. Missing descriptors still preserve their mounted
members with the extractor's existing warnings. Short-session and failure paths
are implementation behavior, not claims of exhaustive observed verification.

A process replacement resets the session. The previous session's early evidence
stays retained, but is never attached to the replacement's logs. No exit copy of
potentially replaced live logs is attempted. Stopping the Watcher during play does
not manufacture a CK3 exit or ingest the partial session. Restart does not reload
an earlier in-memory session; this limitation is explicit.

`watch-complete` now directly protects the current configured error/debug pair
and submits ingestion, with CK3 closed:

```powershell
.\.venv\Scripts\python.exe -B -m ck3chronicle.cli --config 'PATH\TO\paths.toml' watch-complete
```

It never scans `session-snapshots` or merges unfinished sessions. The previous
latest-unfinished selector is removed from this exposed command. Historical
snapshots, captures and Runs are untouched. `SessionSnapshots` remains deferred
implementation outside the launch workflow; its partial-debug-overlap and merge
defects are **deferred with that feature, not fixed**. Existing capture/ingest and
error-only `watch --once` commands retain their separate documented purposes.

## Writer and Pipeline receiving contract

The playset JSON retains its existing v1 fields and member structure. For early
context, its error hash is the final protected error.log hash, its debug hash is
the genuine early debug hash, and `captured_at` is the genuine early capture time.
The pair identity uses those two hashes. No exit timestamp is substituted.

The pending capture additionally retains:

```text
error.log                         final diagnostic input
debug.log                         final debug, when available
playset.json                      unchanged v1 structure
capture-metadata.json             actual exit capture time and process
playset-source/debug.log           exact early source
playset-source/evidence.json       early source facts, members, warnings and stat
```

Capture metadata adds `session_id`, `session_observed_at`, and, when early
evidence was attached, this explicit `playset_source` object:

```text
kind: early_session
session_id: same as capture metadata
process: same PID/image/started_ns object as capture metadata
observed_at: same as session_observed_at
captured_at: actual early capture time
debug_log: playset-source/debug.log
debug_log_sha256: hash of that protected source
```

`evidence.json` repeats those facts and adds the original debug path, source stat,
ordered members and warnings. The completed writer verifies the copied early
debug hash. `write_playset_template` accepts an optional explicit `debug_path`;
ordinary callers still hash `directory/debug.log`. The spool completion callback
also runs when final debug is unavailable, allowing retained early context or a
diagnostic-only failure record. Generated JSON/early attachments are not counted
as newly copied live log files in `PendingCapture.file_stats`.

**Current integration gap, CMT-392/CMT-394:** Pipeline's `_read_playset` still
requires playset time to equal exit time and hashes only the final debug.log.
It rejects this truthful early context, while preserving the diagnostic Run and
warning. Watcher has not edited Pipeline's validator or SQLite schema. Pipeline
must receive/implement the explicit early-source branch: authenticate fixed,
confined regular source/evidence files, matching session/process/observation facts,
early timestamp and debug hash, and unchanged final error hash/pair identity.
The ordinary exit/manual branch retains its existing validation. Confirm the
precise accepted contract on TREK-9, then rerun public `read_playset` equality.
Do not install this producer alone and call unavailable early context accepted.

The existing raw-log expiry removes top-level error/debug files. Early source
attachments and `session-playsets` are retained evidence; this change introduces
no cleanup policy. Pipeline should account for their preservation when receiving.

## TREK-18 reliability and L&D receiving

CMT-287's `watcher_control.py` is byte-identical to the supplied repair:
`c9e4530d3c57f48b133e341ec9bff0d78da209cd6352d4ab2640863cdb3ec9ac`.
The independent observer, actual progress, cleanup order and handler lifetime
are retained. Version2 stop requires the instance cleanup event and creation-bound
exit0, even when final status publication is unavailable. The source check below
receives the ordinary behavior; persistent denial is not newly fault-tested.

CMT-332's reference is
`tools/environment/start_r4e_runtime.py::reconcile_status`; CMT-393 delivers it to
L&D on TREK-10. On unavailable Watcher/observer status, acquire that component's
actual `WatcherLease`, re-read status, and archive only an empty/all-NUL record of
at most 65,536 bytes. Re-observe before normal startup. Held leases, valid/nonzero
or oversized records remain protected; archive failure stops startup. Preserve
the actual damaged bytes in a unique retained destination. Handler behavior is
unchanged. L&D owns integration into its supported launcher and installed-route
verification, including stop/retry inhibition. This local reference is not itself
a new packaged launcher. Its exact source and genuine damaged-file checks are
pinned in the delivery manifest.

## Verification and limits

Use the delivery manifest and linked JSON results for final source correspondence.
Genuine October28 first/exit source files from session
`522b6bb0da116a1564198f4688c25407` are unmodified. Static acquisition checks retain
127 ordered members and distinct early/final debug hashes, one protected exit
input and one disposable public-handler Run. This does not simulate a lifecycle:
historical identity is explicitly retained test input and new acquisition times
are genuine verification times. Early context storage currently fails the
Pipeline timestamp check described above; it is not an acceptance pass.

Direct manual CLI capture/ingestion passed without warnings in a separate
disposable database. Ordinary source idle Watcher/observer stop returned exit0
and cleanup confirmation; the same handler survived, served a genuine Run read,
and then stopped explicitly. The copied database remained unchanged. These are
managed-environment checks, not Windows sign-in or independent-console acceptance.

`natural/verification.json` records an actual new-source attachment to CK3
PID49944/creation1794314483248778900, early capture after **180.228474 seconds**,
136 ordered members, one protected early debug, no error copy and no snapshot
directory. The disposable Watcher then stopped with cleanup confirmation/exit0
while the same CK3 process continued. This verifies early capture and graceful
stop during actual play; no natural exit or Run was observed in that bounded check. Historical CMT-319/321
also retain the genuine 180.078-second first-capture and 127-member/one-Run evidence
for r4e; that is prior implementation evidence, not a new-source timing pass.
Short sessions, replacement/restart, missing or failing extraction, persistent
publication denial and a complete new natural start-to-exit lifecycle remain
unverified unless a named receipt explicitly records them. No faults were injected.

Failed checker attempts and actual publication errors remain in ignored evidence.
The first checker used a Windows default encoding; corrected to explicit UTF-8.
The first idle checker incorrectly equated the venv launcher PID with its actual
Python worker; corrected to recorded runtime identity and creation-bound worker
handles. Both errors were checker defects, not product repairs. A later static
rerun stopped when real CK3 started; manual execution was correctly withheld.
One actual WinError5 on pending-directory publication retained incomplete staging
and produced no Run; no retry/recovery behavior was added or hidden.

Pipeline next receives the source/contract and builds the coherent application.
L&D receives that application and this reference, integrates launcher recovery,
and verifies the installed route. Live switching is a separate prepared operation;
no production configuration, database, model selection or installed runtime was
changed by this source delivery.
