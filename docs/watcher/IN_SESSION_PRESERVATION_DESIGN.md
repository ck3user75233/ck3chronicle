# In-session snapshots and concatenation — TREK-19

Owner revised the design on 2026-10-28. This revision supersedes the earlier
incremental-spool/Pipeline range proposal. TREK-9 CMT-302 withdraws that request.
Implementation and verification status: see [handoff](IN_SESSION_PRESERVATION_HANDOFF.md).

## Owner decisions and observed evidence

CK3 has a 100,000-message cap. Owner confirms its former behavior was to stop
logging there; current behavior clears logs and continues without restating
startup metadata. A separate time-triggered wipe remains unknown. No count-based
branch, predictive timing, special test category or acceptance gate is introduced.
Perfect capture and perfect classification are not requirements. No completeness
framework or process for messages missed between intervals is part of this work.

The supplied report and genuine protected pairs were inspected read-only. The
October 27 F5RW8M debug file starts with the 15:57:53 All logs cleared record,
has no mount records and continues through 17:18:43. BD7XPE retains 127 mounts.
Hashes, retained windows and lifecycle metadata matched the report; the inspection
is recorded in `.codex-tmp/in-session-preservation-20261027/observations.json`.
This inspection did not observe another live wipe or establish a time trigger.
The reported Runs remain untouched. Missing startup mounts do not prove an
unmodded session; disappearance of a message across these windows is not a fix.

## Selected design

The existing lifecycle watcher schedules a full error/debug snapshot three
minutes after detecting CK3, then every five minutes. Exit bypasses the timer:
Watcher takes a final snapshot even when CK3 exits before the first three minutes.
Only completed sessions are submitted for ingestion. No second Watcher is added.

Full snapshots remain on disk for review. Watcher compares and concatenates them
once the session ends. The first snapshot supplies playset.json, using the existing
mount extractor and descriptor resolution. Its ordered membership is retained;
a later cleared debug log cannot replace it with a base-only extraction. Final
publication rewrites only the pair hashes and capture time for the assembled pair.
If the first attempt lacks a usable pair, ordinary failure reporting applies and
the first subsequent usable pair supplies the template.

This chooses easy inspection over the lower storage cost of an incremental spool.
Keeping only early snapshots would not meet the requested periodic preservation.
Immediate startup sampling and per-poll incremental capture are superseded.

## Concatenation and identity

A session is keyed by log root and process PID/name/creation identity. Snapshot
sequence numbers order copies; CK3 timestamp text never orders or deduplicates
emissions. A clear does not create another session or Run. Restart against the
same process resumes that session's saved snapshots and first playset. Attachment
to an already running process uses the same delay and only that session's evidence;
no preceding session's playset is substituted. A new process identity starts a
separate directory. A pre-process file is not used as current startup evidence.

For each stream independently, compare its prior saved full snapshot with the next.
Check length and only the beginning/end of the prior prefix (up to 4 KiB each).
A changed beginning includes a new log-wipe statement. When these small samples
match, append bytes beyond the prior captured length; do not reread the whole prefix.
Full interval snapshots remain available for review to decide whether more detailed
checking is useful. This is the Owner's simple-check revision of 2026-10-28.
When a sample differs, the file shrinks or its source identity changes, append the new
snapshot from byte zero. This handles
regrowth larger than the old file without relying on a size-decrease test. Source file
identity is recorded with snapshots, so replacement does not silently erase a
new file merely because it repeats an earlier prefix. Repeated message text is never
removed by content-based emission deduplication.

Copy and compose raw bytes. Continuous snapshots can complete split lines and
encodings. At a rewrite boundary, discard an unfinished trailing line from the
assembled input before appending the new file; the original bytes remain in the
full snapshot. Existing complete multiline emissions retain their original bytes.
Watcher records append offsets and boundary edits alongside the snapshots so the
assembly can be reviewed. These are local acquisition details, not SQL records.

## Files and publication

Use `runtime/session-snapshots/<session-id>/` outside pending. Each numbered
snapshot is copied into a hidden staging directory, flushed, then renamed when
ready. Copy only the source length observed at opening, using bounded memory;
appends can continue. Check source identity, size and prefix/tail before publishing
that copy. A failed copy stays in hidden staging and is reported through existing
runtime logging. It is never admitted as a completed snapshot.

Compose once after exit, then use existing protected publication into
`runtime/pending/<capture-id>/` with ordinary error.log, debug.log, playset.json and
capture-metadata.json. Metadata identifies the session/snapshot directory and
Watcher assembly; it does not require Pipeline to interpret separate snapshots.
The ordinary whole-input SHA-256 and existing duplicate rejection apply. Retry
uses the recorded final publication. Final ingestion, heavy classification and
database work remain on the existing deferred worker and serial HandlerClient.
Manual capture, r4d paired manual ingestion and r4c stop/cleanup remain intact.

Full snapshots cost the sum of their observed sizes, plus the final assembled
pair and publication copy. Growing unchanged prefixes are intentionally retained
for this review phase. Memory is bounded by copy/comparison blocks. No disk cap,
automatic deletion or live retention change is introduced. Final pending capture
uses existing retention; snapshot review storage remains retained. A later cleanup
policy is separate Owner work. Actual read/write failures are reported and saved
copies remain recoverable; no partial directory is ingested.

## Receiving and verification

Pipeline receives ordinary source integration on TREK-19: no ingestion API,
schema, classifier, model or SQL snapshot changes. L&D receives the fixed 3/5-minute
behavior and retained-review-storage implications on TREK-10/11/16 for packaging
and manual assembly. Reporting receives the existing first-playset interpretation
through the handoff; no new coverage display is requested.

Verification uses genuine stored pairs in disposable storage and the public
handler. Byte equality after repeated snapshots checks overlap removal, including
actual repeated and multiline content. Natural live scheduling/clearing cases
without permitted observations will be recorded as unexercised, not fabricated.
No live activation, log clearing, process termination or production replacement is
authorized by this source delivery.
