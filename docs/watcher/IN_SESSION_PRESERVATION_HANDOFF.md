# Watcher in-session preservation — TREK-19 source delivery

## Live observation update — 2026-10-28, completed session

Pipeline received this source in TREK-19 CMT-314 and Owner activated r4e. Its
first natural trial produced five snapshots, correct three/five-minute scheduling,
and ordinary completed Run **20261028-LG9N8A** with 9,865 error emissions and the
same 127-member first playset. Error concatenation is byte-identical to the final
snapshot. **Known follow-up:** partial debug rewrites triggered full-snapshot
fallback twice, duplicating sections of assembled debug; stored errors/playset
are unaffected. [Exact live trial findings](LIVE_TRIAL_20261028.md) distinguish
these results from still-unobserved whole-log clearing and the time-refresh
hypothesis. Watcher retains the debug-overlap repair. Source-delivery and
pre-activation statements below describe the earlier delivery stage.


2026-10-28. Owner's eleven design directions replace the October 27 incremental
spool and Pipeline range proposal. Watcher implementation and cmd_watch integration
are delivered in editable source. Pipeline receipt/build, L&D packaging and actual
live activation remain separate. The installed r4d application was not replaced.
See [current design](IN_SESSION_PRESERVATION_DESIGN.md).

Owner's subsequent simple-check revision removes the whole-prefix comparison.
Current source edition: `.codex-tmp/in-session-preservation-20261028/simple-check/delivery/manifest.json`.
`simple-check/verification.json` records byte-identical reassembly of the saved
genuine pair using only beginning/end checks. Syntax, scoped whitespace and
runtime logging ownership checks pass. Earlier ingestion receipts below remain
historical evidence; this small comparison change did not alter ingestion.


## Delivered behavior

The existing Watcher takes the first full error/debug snapshot three minutes after
CK3 detection and then schedules the next five minutes after each attempt. Exit
always takes a final snapshot, including an exit before the initial three minutes.
The first usable pair creates playset.json through the existing extractor. Later
clearing does not replace its ordered membership. Full snapshots are retained for
review; only session completion assembles and publishes one ingestion input.

Concatenation compares successive files independently for error and debug. Matching
source identity and small beginning/end samples of the prior prefix append only
the suffix. Each sample is at most 4 KiB; the whole prefix is not reread. A new
wipe statement changes the beginning sample. Owner's subsequent simple-check
direction removes the full comparison; retained full snapshots support later
review if more detailed checking proves useful. Shrink, changed samples or
replacement append from zero. No message-text
deduplication removes actual repeated emissions. Raw-byte copying preserves split
encoding/line boundaries across continuous snapshots. At a rewrite, an unfinished
last line is excluded from the assembled input rather than joined to a new file;
its bytes remain in the review snapshot. Final pending logs are Watcher assemblies,
identified as such in ordinary capture metadata.

No count-dependent code, predictive timing, new settings, coverage schema, parser,
model, SQL snapshot records or Pipeline ingestion API was added. TREK-9 CMT-302
withdraws CMT-294/CMT-296; TREK-19 CMT-303 records the Owner correction. No reply to
the withdrawn proposal is needed to use this delivery.

## Source and callable boundaries

| File | Change |
| --- | --- |
| `src/ck3chronicle/harvester.py` | `SessionSnapshots`, active-file copying, durable snapshots, prefix comparison, final assembly and existing pending publication |
| `src/ck3chronicle/watcher.py` | `watch_sessions` adds optional `on_session_start` and `on_snapshot` callbacks and the 180/300-second schedule |
| `src/ck3chronicle/cli.py` | Only `cmd_watch` changes: bind session acquisition, first playset and final assembly to existing processing/control |
| `src/ck3chronicle/playset.py` | Earlier prototype extractor removed; restored to its exact pre-assignment text; existing extractor reused |

Existing harvester entry points and all other CLI functions retain their previous
ASTs. `watcher_control.py` retains its exact pre-assignment text. The r4c stop/cleanup
repair, r4d manual paired capture, independent exit observer, serial HandlerClient,
WatcherProcessing and ingestion source were not changed by this delivery.

`SessionSnapshots(logs_root, runtime_root, process=..., on_first_pair=..., event_sink=...)`
uses the existing Watcher lease and lifecycle thread. `seconds_until_snapshot()`
returns the initial or resumed delay; `snapshot(trigger=..., abort_if=...)` writes
a full numbered pair; `finalize(capture_metadata=..., crash_folder=..., abort_if=...,
take_final_snapshot=True)` returns the existing `PendingCapture` type. Only that
return value reaches `WatcherProcessing.on_capture`. `on_first_pair` uses the old
callback signature `(directory, capture_id, captured_at)`.

The new watch callbacks are optional. `on_session_start(process)` returns seconds
until the next sample. `on_snapshot(process)` does acquisition only. The existing
capture callback still runs for exits; with snapshot integration it also finalizes
previous snapshots on a directly observed process replacement, without reading
the new process's logs into the old session. Stopping Watcher saves no invented
exit. Restart while the same creation-bound process runs resumes the same folder.
No creation identity means no cross-restart automatic association. Sessions ending
while Watcher is stopped retain their snapshots for later review; this change does
not invent an observed exit or ingest them automatically.

## On-disk contract and ordinary ingestion

`runtime/session-snapshots/<session-id>/` contains:

- `session.json`: log root, process identity, first detection time and final
  publication pointer, when available.
- `snapshot-00000001/`, etc.: full error.log/debug.log where readable,
  `snapshot.json` with capture time/trigger and source file identity/size/mtime;
  the first usable pair also holds the existing v1 playset.json.
- Hidden `.copying-*` directories retain unfinished or failed copies and are not
  completed snapshots. Completed stream failures are recorded in snapshot.json.
- Hidden `.assembly-*` directories contain the final logs and `concatenation.json`:
  per-stream snapshot name, source offset, output offset, appended byte length and
  any trailing fragment removed. These support the requested concatenation review.

Snapshots and metadata are flushed before publication; staging inherits runtime
ACLs through the established helper. Copy memory is bounded at 256 KiB. Start/end
checks use 4 KiB blocks. Actual file failures use existing runtime event logging.
Successful sibling log copies and prior snapshots stay recoverable.

The final `pending/<capture-id>/` is published by unchanged `spool_logs`. Its
capture-metadata.json adds `watcher_assembly` with session ID, review-directory
pointer/count, concatenation-file pointer and first-playset pointer. Existing
metadata, crash exception handling, whole-error-log content hash, playset v1 pair
hashes, deferred processing, deduplication and one-Run semantics apply unchanged.
The final playset rewrites pair hashes/time while preserving first-snapshot members.
Pipeline need not open the review directory to ingest or classify the final pair.
A recorded publication is reused on retry; the ordinary hash check also rejects
another publication of the same input if a crash interrupted pointer recording.

Review storage is outside pending and its existing expiry. Full copies intentionally
cost the sum of snapshot sizes, plus the assembled pair and pending pair. This
review phase introduces no cap or cleanup. Existing retention remains authoritative
for the final pending capture. No historical capture or Run was removed or changed.

## Verification and actual failures

All outputs are ignored local evidence under
`.codex-tmp/in-session-preservation-20261028/`.

| Check | Evidence and result |
| --- | --- |
| Repeated full snapshots and final assembly | `genuine-b5237aa4/verification.json`: three unchanged snapshots of the genuine BD7XPE pair assemble byte-identically; first playset remains unchanged with 128 ordered members; same historical process identity reopens the same staging; retry returns the same publication |
| Ordinary ingestion of assembled pair | Same receipt: genuine September 28 pair, byte-identical after assembly, public HandlerClient completed disposable Run `20261027-QATD60`, 133 members, no warnings; subsequent manual submission returned the same Run without making another copy |
| Fresh ordinary/manual paired ingestion | `manual-ea6dacc0/verification.json`: genuine September 28 pair byte-identical, 133 members, disposable Run `20261027-0A08KF`; ordinary capture deduplicated to that Run; handler stopped |
| Final source-identity comparison revision | `assembly-review.json`: genuine retained snapshots reassembled byte-identically; different genuine source files rejected as matching prefixes in both directions, without joining unrelated sessions |
| Runtime logging ownership and source checks | `delivery/checks.json`: required logging check, Python syntax and scoped whitespace pass; original harvester functions, other CLI functions and controls preserved |

An initial verifier wrongly expected manual-copy files after duplicate rejection;
Pipeline correctly returns before copying an already known hash. Failed receipt
`genuine-b92bdf8a/verification.json` is retained; the assertion was corrected.
The fresh manual check encountered a real WinError 5 at the unchanged ordinary
publisher's rename. Complete files/template remained in staging. After inspecting
files and inherited Modify ACLs, a retry of that exact isolated rename succeeded;
manual ingestion then passed. The cause of that denial was not established. No
failure was injected and no automatic retry policy was added to the old publisher.

Byte equality checks include all repeated and multiline content in those genuine
files. They are static-file checks. Natural live append, wipe/regrow/replacement,
3/5-minute scheduling, early CK3 crash, actual Watcher restart, boundary trimming,
and a new installed lifecycle have not been exercised. Passive process inspection
found CK3 absent; no second production Watcher or fabricated lifecycle was used.
The first-template implementation survives later debug replacement by retaining
and reusing that saved JSON; this path has code review, not a newly observed live
clear. These unexercised cases are not claimed as runtime passes.

## Receiving, manual contribution and later activation

Pipeline: resume TREK-9, read this source delivery and CMT-302, and record actual
receipt on the same producer TREK-19. Receive the three owning source changes
against current r4d, verify ordinary capture_directory ingestion with the supplied
disposable evidence, and build a fresh application artifact through your existing
build process. Preserve current model/parser/matcher pins and cross-account access.
No new parser/schema work or unrelated queued-input work is a prerequisite.

L&D: named notices on TREK-10/11/16 supersede the earlier partial-source notices.
Receive Pipeline's fresh artifact, then include this behavior in packaging and
reference assembly. Existing settings and controls are unchanged. The proposed
user-facing reference text is:

> While CK3 is running, Watcher saves full log snapshots after three minutes and
> then every five minutes. It creates the playset from the first capture. When CK3
> closes, it saves a final snapshot and combines the newly captured content into
> one input for processing. Full snapshots remain under session-snapshots for
> review. Closing CK3 before three minutes still triggers the final capture.

Reporting technical handoff: first-snapshot membership is the session's captured
mount order. A later cleared debug file does not replace it. No preceding Run's
playset is substituted. Existing no-mount evidence does not establish an unmodded
session. One assembled input maps through normal deduplication to one Run; there
are no per-snapshot database records or new coverage-display requirements. No
Reporting implementation continuation is requested.

The following is a bounded continuation only if the teams need fresh issuance:
“Resume Pipeline TREK-9 to receive TREK-19 ordinary-capture source, record receipt
there and build a fresh artifact preserving r4d repairs/pins. Then resume L&D
TREK-10/11/16 to receive that artifact and update bundle/manual for fixed 3/5-minute
snapshots and final assembly. No model build, ingestion/schema redesign, production
activation or unrelated acceptance campaign is commissioned.”

Later activation is a separate Owner action: receive the exact built artifact,
retain immutable r4d as rollback, wait for CK3 to be closed, use the existing
cooperative maintenance/stop route, then activate the received installation with
existing configuration/access. Observe an ordinary session's first snapshot,
intervals, final publication and public Run/playset before claiming live success.
Do not clear logs or force exits for verification. Rollback uses the same ordinary
stop/maintenance route and reselects retained r4d, preserving snapshot directories,
pending captures and Runs. No database downgrade, deletion or backfill is needed.
