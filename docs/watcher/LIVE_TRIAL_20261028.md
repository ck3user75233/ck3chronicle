# Ordinary r4e session — 28 October 2026

Owner reported the revised Watcher running and opened CK3 for an ordinary trial.
Pipeline's source/build receipt is TREK-19 CMT-314. Its older interrupted-switch
notes are superseded for current Watcher state by these fresh observations; this
note does not replace Pipeline's full activation/reporting verification.

Public Watcher status confirms the running creation-bound r4e worker, installation
`watcher-runtime-r4e-snapshots-20261028`, with advancing progress. It observes the
same CK3 identity returned by a fresh process probe. No worker was started/stopped
by this observation. Historical process identities are retained only as evidence.

CK3 was detected at **10:18:21.715906 HKT**. The first full snapshot was taken at
**10:21:21.793927 HKT**, **180.078021 seconds** later. It contains error.log
(326,397 bytes), debug.log (2,672,522 bytes), snapshot.json with no file failures,
and playset.json with **127 ordered members including the base game**. Debug
starts with the 10:18:21 log-system initialization record; error starts at 10:18:25.

Session directory:
`.ck3chronicle/wip/runtime/session-snapshots/522b6bb0da116a1564198f4688c25407/`.
Passive status/snapshot observations and first-capture summary:
`.codex-tmp/in-session-preservation-20261028/live-trial/`.
Only the installed Watcher writes the live session snapshots. This observation
reads its protected output and public status, without altering CK3 logs or Runs.

Owner reports further observations suggesting **a time-based refresh in addition
to the count-based refresh**. This remains an observational hypothesis. The first
snapshot does not establish a new wipe or its trigger. Later saved snapshots can
be reviewed for changed beginnings/clear markers, marker times, elapsed session
time and preceding captured emission counts. No predictive timing or extra
runtime validation has been added.

Verified so far: actual running r4e, natural start detection, three-minute capture,
paired startup evidence and first-capture playset. The five-minute interval,
natural wipe handling, final concatenation and resulting Run still await this
session's ordinary progress/exit. No forced clearing, termination or extra Watcher.


## Completed session and first review — 10:40–10:44 HKT

Watcher observed exit at **10:40:08.433 HKT**, took a fifth/final snapshot at
**10:40:08.460**, and published one capture at **10:40:08.599**. Public reporting
queries confirm ordinary ingestion completed at **10:40:21.580**, Run
**20261028-LG9N8A**, with **9,865 recognized error emissions** and **127 playset
members exactly matching the first snapshot**, including member order/metadata.
The session spans about 21 minutes 47 seconds. No snapshot file failures.

| Snapshot | HKT capture time | Error emission headers | Newly appended error headers |
| --- | --- | ---: | ---: |
| 1 | 10:21:21 | 2,826 | 2,826 |
| 2 | 10:26:23 | 7,186 | 4,360 |
| 3 | 10:31:23 | 8,205 | 1,019 |
| 4 | 10:36:24 | 9,243 | 1,038 |
| 5 — exit | 10:40:08 | 9,865 | 622 |

Every saved error snapshot is an exact prefix of its successor. The assembled
error.log is byte-identical to the exit snapshot (2,325,728 bytes); the stored Run
hash and recognized-emission count match this input. This validates ordinary
append handling without sampling duplication in this session, including its
actual repeated and multiline content. Retrospective full comparison here is
review of saved snapshots, not additional runtime prefix checking.

### New finding: partial debug rewrites and overlapping fallback copies

No saved error/debug snapshot contains an `All logs cleared` marker. Both logs
retain their original startup beginning. Error grew by append throughout the
saved sequence. Debug changed within its existing content between snapshots 2→3
and 3→4, with unchanged source file identity. The first differing byte is
3,384,266 for 2→3 and 4,430,917 for 3→4; the earlier prefix remains identical.

Exact-line occurrence comparison finds 747 earlier debug line occurrences fewer
in snapshot 3 than snapshot 2 (65 river-ambience and 682 GUI-animation lines),
and 150 fewer in snapshot 4 than snapshot 3 (127 river-ambience, including one
unfinished trailing line, and 23 GUI-animation lines). These observations establish
changed retained content, not why it changed or which timer/policy caused it.
A sequence diff is also saved for inspection; repeated-line alignment is not
used as proof of an engine mechanism.

The small end check correctly detected changed content. **Watcher's fallback
then appended the full debug snapshot twice**, duplicating unchanged sections.
The final assembled debug is 15,635,056 bytes versus 7,175,462 bytes in the exit
snapshot. Its mount records repeat three times (378 versus the original 126).
This is a known debug-concatenation overlap issue, not a successful no-overlap
result for debug. First-capture playset reuse kept stored membership at 127;
classification reads error.log, whose input and stored counts are unaffected.

The five original snapshots retain the evidence needed to investigate/refine this
case. Watcher owns the follow-up: distinguish partial debug rewrites from a full
reset when selecting append ranges, without restoring whole-prefix checking to
the capture path or removing genuine repeated emissions. No corrective code or
live restart was made during this review. Do not modify the accepted Run or its
published paired files to hide the overlap.

**Time-based refresh is not established by this session.** The observed partial
debug rewrites are distinct from the full clearing discussed earlier. This run
provides no whole-log wipe marker or error reset from which to infer a timer.

Evidence under `.codex-tmp/in-session-preservation-20261028/live-trial/`:
`session-review.json` (counts, ranges and saved-file comparison),
`debug-rewrite-summary.json` (line-occurrence differences and duplicate mount
records), `stored-run.json` (public get_run/read_playset results), and
`completed-session.json` (cross-checked result). The ordinary installed Watcher
performed publication and ingestion; the review used reads only.
