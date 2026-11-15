> Current Owner direction, 2026-11-07: periodic full snapshots and concatenation
> are on hold for launch. Continue TREK-19 with early same-session playset capture
> and one error.log capture at CK3 exit, retaining TREK-18 reliability. Follow the
> [current Watcher continuation](TASK10_LAUNCH_COMPLETION_20261107.md#watcher-continuation--trek-19-retaining-trek-18-reliability).
> Preserve historical evidence; this planning change does not alter installed r4e.

> Owner amendment, 2026-10-28 (TREK-19): the eleven design directions in the
> active Watcher chat supersede conflicting details below. First full snapshot
> after three minutes, then every five minutes and on exit; create first-capture
> playset.json; retain full snapshots for review; concatenate only once the session
> ends and use ordinary unchanged Pipeline ingestion. No perfect-capture framework,
> new Pipeline snapshot/schema contract or count-adaptive timing is requested.
> Current implementation: [design](watcher/IN_SESSION_PRESERVATION_DESIGN.md) and
> [handoff](watcher/IN_SESSION_PRESERVATION_HANDOFF.md).

# Watcher — Preserve diagnostic and playset evidence during a CK3 session

Prepared by Advisory for Owner issuance in a **new Watcher chat**, 2026-10-27.
Checkout: `C:\Users\nateb\Documents\ck3chronicle`.
This document is self-contained; do not assume access to the preceding chats.

## Assignment and authority

Design and implement Watcher changes that protect useful CK3 log output **while
the game is running**, before clearing, truncation or replacement can destroy it.
The minimum outcome is preservation of the session's startup evidence, including
the debug-log records needed to reconstruct its actual playset. The wider goal is
to capture all, or nearly all, **error emissions actually written by CK3** during
one play session, with honest disclosure of gaps and uncertainty.

Lead the investigation, recommend a design, record its rationale and implement the
Watcher-owned parts. This is a design-and-implementation assignment, not a request
to stop after producing a proposal. Publish an early design checkpoint and seek
concrete interface agreement where needed; Advisory is not an approval gate.
Resolve routine engineering choices yourself. Escalate only material product
tradeoffs or ownership/contract changes that cannot be resolved within this scope,
with a recommendation and the precise decision needed. Continue independent work.

Owner issuance authorizes source changes, technical documentation, protected
Trekker enrollment and appropriate isolated verification within repository rules.
It does **not** authorize production replacement/restart, live configuration or
retention changes, database repair/backfill, changes to CK3/mod files, deliberate
game-log clearing, game termination, forced failures, model builds or Git/network
publication. Preserve historical captures and stored Runs. Prepare a reviewable
deployment handoff; actual live activation remains a separate Owner action.

This request expands the former exit-only preservation boundary. Do not reject
in-session capture merely because an older architecture diagram describes copying
only after exit. Preserve the other settled boundaries; identify any necessary
changes to their contracts explicitly rather than silently changing their meaning.

## Induction: read current authority and received work

Read `AGENTS.md` and applicable nested instructions, then these focused sources:

- [Plan](PROJECT_PLAN.md), [status](PROJECT_STATUS.md), [current handoff](CURRENT_HANDOFF.md)
  and [team governance](team-governance/README.md).
- [Owner intent and vocabulary](OWNER_PRODUCT_INTENT.md),
  [architecture/data lineage](ARCHITECTURE_AND_DATA_LINEAGE.md),
  [banned designs](BANNED_IDEAS.md) and [environment](DEVELOPMENT_ENVIRONMENT.md).
- [Watcher playset contract](WATCHER_ACTIVE_PLAYSET_HANDOFF.md),
  [diagnostics/control handoff](task10/WATCHER_DIAGNOSTICS_HANDOFF.md),
  [current runtime contract](task10/WATCHER_RUNTIME_HANDOFF.md) and
  [Pipeline runtime reference](task10/PIPELINE_RUNTIME_REFERENCE.md).
- [October26 manual paired-log/playset repair](task10/MANUAL_PLAYSET_REPAIR_20261026.md).
  This is the latest operational baseline recorded at prompt preparation, **r4d**,
  not the earlier r3/C13 combination. Its installation is
  `.ck3chronicle/installations/watcher-runtime-r4d-manual-playset-20261026`;
  application wheel SHA-256 is
  `2fee924bc1441c8099de04f5427aadf19b3b189a4fb187c4d704a2c607df1d50`.
  Refresh later evidence before using these pointers. Never reuse a dated PID as
  current process identity.
- [Shared handler](TASK07D_DATABASE_REQUEST_HANDLER_HANDOFF.md),
  [logging ownership](TASK07E_RUNTIME_LOGGING_HANDOFF.md),
  [Trekker pilot](TREKKER_CLI_PILOT_HANDOFF.md) and
  [working agreement](task10-deliverables/WORKING_AGREEMENT.md).

Inspect current owning source: `watcher.py`, `harvester.py`, `playset.py`,
`watcher_control.py`, and `cli.cmd_watch` under `src/ck3chronicle/`; read the
relevant configuration, ingestion and capture/publication consumers before
proposing format changes. Extend this flow instead of creating a parallel watcher.
Preserve the r4c stop/cleanup repair and r4d manual paired-log/playset repair.
The independent **exit observer** now shipped for runtime diagnostics is distinct
from the old removed Observer product; do not restore that deprecated stack.

## Trekker induction and handoffs

Use the absolute protected helper for **every** read/write:

```powershell
$pilotNode = 'C:\Program Files\nodejs\node.exe'
$pilot = 'C:\Users\nateb\Documents\ck3chronicle\tools\work_state\pilot.mjs'
& $pilotNode $pilot team-state watcher
& $pilotNode $pilot task-list
& $pilotNode $pilot task-show TREK-18
& $pilotNode $pilot task-show TREK-9
& $pilotNode $pilot task-show TREK-10
& $pilotNode $pilot task-show TREK-16
```

Canonical store:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\tooling\work-state`.
No raw CLI/SQL, alternate store or invented IDs. Read later comments as well as
descriptions: TREK-18 CMT-284/287 record a subsequently repaired control defect;
TREK-9 has later delivery/activation/restart evidence. Some tracker text predates
the r4d repair, so reconcile it with the linked technical handoffs.

At prompt preparation the list contained 18 records and no assignment for this
new in-session preservation scope. On issuance, search again by this exact title
and prompt path. If absent, create **one new real Watcher record** through
`task-create`, using the pilot's documented JSON contract. Use `team:watcher`,
`producer:watcher`, `receiver:pipeline`; record the returned ID in this document.
Do not guess the next ID or repurpose TREK-18's diagnostics assignment. Start the
issued work in progress and link its relevant existing dependencies without
making unrelated old acceptance work a prerequisite for all progress.

Use that new record for design, implementation and delivery checkpoints. Put
concrete Pipeline questions on TREK-9 with a backlink: proposed input/metadata,
affected API, precise decision and effect on your work. Pipeline receives the
Watcher delivery on the **same new producer record**. L&D receives packaging/manual
implications through named comments on TREK-10/11/16; Reporting receives any
coverage/playset interpretation contract through a named technical handoff.
One formal receiver tag is sufficient; do not create duplicate producer tasks.

Tracker comments do not wake idle teams or authorize new sibling implementation.
If a dormant team is needed, give the Owner a short resume instruction naming its
real ID/comment. If the requested change exceeds its issued scope, provide a
bounded continuation prompt rather than assuming it was commissioned. Do not ask
the Owner to relay technical evidence already available in the repository/Trekker.
Separate producer delivery, actual consumer receipt, final acceptance and activation.
Preserve historical comments; reconcile incomplete writes before any retry.

## Evidence to investigate

Read the supplied report and supporting artifacts before inferring a cause:

- [Human-readable report](../.codex-tmp/two-runs-BD7XPE-F5RW8M-20261027/report.html).
- [Capture evidence](../.codex-tmp/two-runs-BD7XPE-F5RW8M-20261027/capture-evidence.json).
- [Agent report](../.codex-tmp/two-runs-BD7XPE-F5RW8M-20261027/agent-report.json).
- [Evidence guide/limits](../.codex-tmp/two-runs-BD7XPE-F5RW8M-20261027/README.md).

Reported observations, **27 October 2026, all times HKT**:

| Observation | 20261027-BD7XPE | 20261027-F5RW8M |
| --- | --- | --- |
| Watcher-observed start | 07:38:25 | 15:33:20 |
| Protected exit capture | 08:16:19 | 17:20:05 |
| Ingestion completed | 08:18:05 | 17:21:00 |
| Retained error timestamp window | 07:38:30–08:05:48 | 15:57:53–15:59:28 |
| Protected error emission headers / recognized emissions | 100,000 / 100,000 | 100,000 / 100,000 |
| Surviving debug mod-mount emissions | 127 | 0 |
| Stored playset | 128 members including base game | Base-game entry only |

Both captures followed observed normal exits. F5RW8M's protected debug log starts:

```text
[15:57:53][D][console.cpp:1193]: console_success: All logs cleared
```

Its retained error log also starts at 15:57:53, about 24 minutes after observed
process start. Debug logging continued to at least:

```text
[17:18:39][D][application.cpp:1256]: Quit: Quit from inside game
```

The supplied investigation establishes reported in-session clearing and missing
earlier output at exit capture. It does not identify the triggering actor or
mechanism. The Owner suspects a changed CK3 logging policy; automatic clearing at
100,000 messages, repetition of that behavior, and the historical policy sequence
remain hypotheses. Neither log silence nor an old file timestamp proves game
inactivity. Distinguish error-log cessation from all logging ceasing.

Nine missing-faith messages contributed 42,093 occurrences in BD7XPE and zero in
F5RW8M; that difference cannot establish a fix across incomplete retained windows.
F5RW8M's base-game-only record is not proof of an unmodded session. Prior-run
playset candidates cannot establish this session's membership or winning mod.

Recheck the relevant supplied observations with focused read-only inspection;
record what you verified versus what the report states. Read genuine source
artifacts safely where accessible. Do not reconstruct the whole repository history
or turn this into historical reingestion. If investigating CK3/Windows behavior
externally, use primary sources and distinguish documentation from observed facts;
respect network restrictions. Protecting against loss need not wait for a complete
explanation of who issued the clear.

## Design outcomes and questions to resolve

Explain the selected approach in plain English, then document its interfaces.
Compare a small number of practical approaches, such as early protected snapshots
and incremental byte preservation; choose on coverage, durability, cost and
compatibility. These are options, not a prescribed buffering or file-layout design.

1. **Preserve startup/playset evidence early.** Start from actual CK3 lifecycle
   identity; protect debug evidence as it becomes available, including a startup
   sequence that is still being written. Avoid treating a single premature sample
   as the complete playset. Explain handling of late Watcher attachment, stale
   files from a previous process, Watcher restart mid-game and missing startup
   output. Preserve same-session membership/order and its basis even after clearing.
   No fallback to the preceding session's playset as current truth.
2. **Preserve error output throughout the session.** Address append, truncation,
   replacement/rotation and rapid truncate-and-regrow, including regrowth beyond
   the previous observed size between checks. Explain what file identity, offsets,
   byte continuity and observation timing can establish, and what they cannot.
   A size-decrease test alone is insufficient. Notifications may be hints rather
   than proof that every intervening write was observed. Treat error and debug
   discontinuities independently and preserve their association to the session.
3. **Keep session, file segment, capture and Run identities distinct.** A clear or
   reset of log timestamps does not create a new CK3 process session. Retain the
   session's process/start identity and order preserved portions without assuming
   timestamps are unique, monotonic or include a date. Keep one coherent user-facing
   session. Explain how preserved portions become the final ingestion input and
   how the existing Run/content-hash contract is honored. Do not silently turn
   each sample into a new Run or bypass ingestion deduplication.
4. **Preserve actual repeated emissions.** Eliminate overlap introduced by repeated
   copying/reading, not genuine repetition of identical messages. Address incomplete
   final lines, split encodings and multiline emissions. Do not fabricate a complete
   emission by joining unrelated fragments across a clear. If a merged input is
   proposed, retain its relation to observed source portions and name it honestly;
   it was not necessarily a file that existed whole in CK3's directory.
5. **Make coverage understandable and machine-readable.** Distinguish preserved
   observations, known gaps and unknown coverage; include late attachment, missed
   startup/playset, observed clearing and uncertain continuity where supported.
   Do not claim completeness from an exit capture, matching counts, or absence of
   a detected reset. A watcher cannot recover bytes erased before it read them,
   or emissions the game never wrote. State the residual loss window/conditions
   for the chosen design. Do not invent a numerical loss tolerance without Owner
   agreement. Missing evidence must not become “no errors,” “fixed,” or “unmodded.”
6. **Make preservation durable without runaway storage.** Bound memory and work on
   the observation path; account for sustained appends, long sessions and repeated
   clears. Avoid repeated full-file copies that cause quadratic growth. Explain
   on-disk staging, partial writes, restart recovery, final publication and handling
   of actual read/storage failures. Preserve recoverable evidence and report degraded
   coverage instead of silently dropping it. Propose space/cleanup behavior using
   existing retention/publication contracts; do not change live retention or delete
   historical data. New disk thresholds or loss-on-cap policies are explicit choices.

A startup-only improvement may be an independently useful first delivery, but it
does not finish the full-session preservation assignment. State the remaining
implementation and evidence needs if delivery is staged. Avoid claiming “all
emissions” when the mechanism can only offer a bounded best effort.

## Ownership and integration sequence

Watcher owns lifecycle detection, in-session acquisition, protected publication,
playset extraction and caller integration. Keep heavy classification and database
work off the preservation path. Pipeline owns ingestion validation/deduplication,
Run/storage/schema semantics, configuration APIs and the single serial database
writer. Use public HandlerClient interfaces; no direct runtime SQL or extra writer.

Before implementing a dependent format/API change, send Pipeline a concrete
proposal covering session/portion provenance, finalization, hash meaning,
overlap handling, coverage/playset availability and retry/idempotency. Record the
agreement or unresolved choice. Do not smuggle a changed Run contract through an
ordinary error.log filename. New schema or reporting behavior needs its owning
team's work; preserve existing accepted Runs and manual-capture behavior.

Continue Watcher investigation and independent acquisition work while an interface
answer is pending. Keep shared `cli.py` changes scoped and coordinated. L&D owns
new settings/controls/manual assembly and final Windows bundle; Pipeline builds a
fresh application artifact from received source. Preserve immutable installed
copies, model/parser/matcher pins and current cross-account reporting access.
No new trained model is implied by a capture change. Existing startup diagnostics,
graceful stop/cleanup and observer lifetime must continue to work.

The older ingestion redesign, the 22 queued historical input problems, automatic
Windows startup acceptance and CK3 1.20 model work are separate. Do not absorb them
as prerequisites or silently reopen them. Identify only concrete dependencies
introduced by this assignment. Do not modify the two reported Runs to hide the
coverage limitation.

## Verification and delivery

Derive checks from the preservation outcomes above and current repository rules.
Use genuine captured evidence in disposable storage and passive observations of
ordinary CK3 activity where authorized. Preserve source files; do not run a second
production Watcher, induce clearing, edit live logs, fabricate diagnostic histories,
inject failures or force a process exit to obtain a pass. Any additional controlled
experiment needs its own precise scope/authority. Cases without permitted evidence
remain explicitly unverified; code review is not a runtime pass. BAN-009 remains:
do not introduce a 100,000-entry-specific test, threshold branch or acceptance gate.

Show, with the available evidence, that startup playset survives later source loss;
preserved error portions have no sampling-induced omissions/duplicate counting;
genuine repeated and multiline emissions remain meaningful; session identity and
coverage survive discontinuities; final publication/ingestion retains their correct
relationship; ordinary unchanged capture/manual ingestion still works. Explain
unexercised cases rather than silently narrowing the goal to what happened to pass.
Run the applicable logging ownership check:

```powershell
.\.venv\Scripts\python.exe -B tools/check_runtime_logging.py
```

Deliver:

- `docs/watcher/IN_SESSION_PRESERVATION_DESIGN.md`: verified facts/hypotheses,
  selected approach, tradeoffs, coverage limits, interface/identity decisions,
  storage cost and concrete dependent-team actions. An early revision is the design
  checkpoint; keep it current as implementation settles.
- Owning editable-source implementation and focused verification evidence in
  ignored storage. Identify exact changed files and genuine cases, failures and
  limitations. Use existing capture metadata/provenance where possible; do not
  add an unrelated integrity/audit framework.
- `docs/watcher/IN_SESSION_PRESERVATION_HANDOFF.md`: callable/format changes,
  current component and integrated status, Pipeline receiving instructions,
  remaining L&D/Reporting work, user-facing reference contribution, and a bounded
  later activation/rollback plan. Include only necessary continuation prompts for
  work not already issued to those teams.
- Protected tracker checkpoints and producer delivery on the returned new ID;
  actual Pipeline receipt remains separate. Finish with what now works, what
  remains, who acts next and exactly what evidence supports each statement.

Do not stop at mutual suggestions that another team should design the whole
solution. Own the Watcher design and implementation, make requests actionable,
and leave a resumable handoff if a genuine external dependency remains.

## Enrollment and preparation record

Advisory prepared this prompt after reading the supplied evidence guide/capture
summary, current r4d repair handoff and protected tracker records on 2026-10-27.
This preparation did not re-run the diagnostic report, observe a new live clear,
change production or enroll/dispatch implementation. Watcher records the actual
new ID here after Owner issuance: **TREK-19** (2026-10-27, in progress).
