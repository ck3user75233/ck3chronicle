# Pipeline — Watcher runtime integration before launch

> Current continuation: [7 November deliverables, TREK-9](TASK10_LAUNCH_COMPLETION_20261107.md#pipeline-continuation--trek-9).
> Finish CMT-263 now; receive finalized TREK-17, early-playset/exit-capture Watcher
> and model-aware reporting into one application. Preserve earlier technical receipts.

Prepared for Owner issuance, 2026-10-19. **Owner: Pipeline. Resume TREK-9.**
Implement the Pipeline portion of [the prelaunch plan](WATCHER_LAUNCH_READINESS_PLAN.md).
The Owner requires reliable Watcher startup/persistence before launch; the former
“current candidate must enter production first” prerequisite is superseded.
Coordinate with the issued Watcher diagnostics and L&D startup assignments.

## Start and authority

Read root AGENTS.md, PROJECT_PLAN/PROJECT_STATUS/CURRENT_HANDOFF, team governance,
DEVELOPMENT_ENVIRONMENT, Task 07D/07E handoffs, current Pipeline/distribution and
Task 10 receiving handoffs. Read [Watcher scope](WATCHER_DIAGNOSTICS_NEXT_RC_PROMPT.md),
[startup assessment](WATCHER_WINDOWS_STARTUP_ASSESSMENT.md),
[L&D scope](LD_WATCHER_STARTUP_IMPLEMENTATION_PROMPT.md) and the plan's Trekker section.
Use protected team-state pipeline, task-list, TREK-9/10/11/16/17 and the actual
Watcher implementation ID, including later comments. Recover missing handoffs
from their records; do not ask the Owner to relay existing technical evidence.

On issuance this authorizes owning source changes, isolated application builds and
normal local verification. Preserve the operational installation, received archives
and retained immutable packages. Production stop/start/configuration/activation,
historical reingestion, retention redesign, Git/publication and fault injection
are separate. No new dependency downloads or Python/ripgrep verification campaign.

## Deliver the shared runtime contract first

Maintain `docs/task10/WATCHER_RUNTIME_HANDOFF.md` as the common interface table.
Agree concrete API/CLI names and versioned behavior with Watcher and L&D before
dependent edits; do not leave critical controls described only as future work.

1. **Identity and status.** Expose the actual Watcher/handler worker identity,
   creation time, executable and explicit configuration/runtime root as available.
   Separate absent, stale and inaccessible observations. Status/probe must not
   auto-start an absent handler or configure a runtime. Inspect HandlerClient's
   current behavior; implement the necessary owning non-starting interface rather
   than having callers inspect SQLite or private host internals.
2. **Control.** Wire Watcher's graceful background-stop interface into application
   controls. Preserve single-Watcher lease semantics and configuration identity.
   Distinguish Watcher-only stop from explicit full maintenance/handler stop.
   Existing handler-only runtime-stop is not a Watcher stop command. Define bounded
   acknowledgement, timeout and partial-failure reporting without force-kill fallback.
   Watcher owns lifecycle/cleanup semantics and stop-during-play observations.
3. **Shared handler lifetime.** Establish the actual installed launch/job/session
   boundaries. Watcher exit, console closure and its task stop must not implicitly
   kill a shared handler or another client's accepted work. Deliver a supported
   independent launch boundary where needed; justify it from actual evidence.
   Do not mandate a second handler/task or job breakaway without establishing need.
   L&D owns Windows registration; Pipeline owns application composition and child
   arguments/environment. Preserve the single sequential database writer.
4. **Diagnostic integration.** Watcher implements the external exit observer and
   Watcher progress/fault paths. Pipeline implements handler main/thread exception
   and fault-output integration and any required shared logger APIs. Coordinate
   descriptor lifetime, rotation, bounded output and exact installed locations with
   `runtime_logging.py`, the sole ordinary logging owner. Support independent
   observer launch and PID/creation-time binding. Do not create a parallel logger,
   ingestion owner or recovery supervisor. Do not restore removed logging_observer.
5. **Exit and maintenance contract.** Supply L&D distinct intentional-stop,
   unexpected-failure and invalid-configuration outcomes. Explain how a synchronous
   launcher preserves them and how intentional stop suppresses pending recovery.
   Order full maintenance: inhibit automatic recovery, stop Watcher gracefully,
   explicitly drain/stop shared handler using its contract, verify quiescence,
   then allow installation changes. No claimed stop while children still run.
6. **Paths and references.** Honor the supplied absolute config and C12 in-folder
   layout. Author technical CLI/config/status/stop/diagnostic reference with examples
   for L&D to assemble. No hidden fallback to checkout, AppData or system Python.

Deliver usable early interfaces on TREK-9 so Watcher can proceed before the final
wheel. Receive Watcher's exact source and reference on its own producer record.
Keep shared-file edits coordinated, especially CLI and runtime_logging.py.

## Application release and verification

Build a fresh authenticated wheel from owning editable sources. Record exact
wheel hash, source/resource correspondence, dependencies, model and retained
Learner/backend pins. Preserve old archives and releases; an unchanged display
version does not establish unchanged bytes. If a retained executable closure must
change, obtain a new immutable release from its owner before packaging it.
Watcher/startup work alone does not require retraining the model.

TREK-17's CK3 1.20 refresh is a separate final-release input. Refresh its later
comments and semantic disposition; neither v65 trial is currently an approved
replacement. Receive the intended authenticated delivery on TREK-17, distinguish
technical compatibility from semantic approval, and incorporate the approved
result into the final wheel. Do not block independent runtime implementation on
that pending decision or call an intermediate wheel the final launch artifact.

Verify the installed wheel's actual paths/child identities, non-starting status,
ordinary stop and handler lifetime, logging destinations and source correspondence.
Use genuine evidence for capture/processing; do not manufacture histories or
reingest production. Run the runtime-logging ownership checker and relevant current
checks. Controlled exception/hang/termination tests need a specific disposable
plan and explicit scoped authority under the Watcher prompt; no production faults.
Record observed, code-reviewed and unexercised cases separately.

Deliver the runtime handoff, exact wheel/manifest, reference changes, verification
matrix and any concrete remaining consumer action on TREK-9. L&D records receipt
there and returns defects there. Close this continuation after required owning
repairs/receipts; L&D-only registration/environment acceptance remains TREK-10/16.
Do not wait for Advisory approval or dispatch other teams.
