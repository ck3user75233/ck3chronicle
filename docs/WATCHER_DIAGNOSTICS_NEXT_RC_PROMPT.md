# Watcher failure diagnostics implementation prompt

Prepared 2026-10-13; revised by Owner direction 2026-10-19. Implement these
diagnostics and graceful background stop **before launch/final Task 10 acceptance**,
in the new candidate that also delivers sign-in startup. The former prerequisite
that the current candidate first enter production is superseded. This saved prompt
begins on Owner issuance; it does not authorize production changes or restarts.

Follow [the launch and Trekker plan](WATCHER_LAUNCH_READINESS_PLAN.md).
Enrollment title: **Watcher failure diagnostics and graceful stop before launch**.
Actual implementation ID: **TREK-18**, enrolled on Owner issuance 2026-10-19
after the protected full-list search. Continue that record; do not reuse completed
Watcher documentation TREK-12 or Task 09 TREK-3. Intake, concrete interface requests
and verification limits are in [the Watcher handoff](task10/WATCHER_DIAGNOSTICS_HANDOFF.md).

## Dispatch and implementation order

Clarified 2026-10-19: give this prompt to **Watcher as the lead for a new diagnostics
assignment**. Supply the startup assessment as context in the same assignment,
not as authority to implement autostart. Use a focused Watcher chat or the existing
Watcher chat if it has no conflicting active assignment. Do not reopen completed
release work. This document update does not dispatch or enroll implementation.

Watcher coordinates the diagnostic outcomes; Pipeline implements/receives changes
to shared logging, the handler and runtime composition, and Launch and Distribution
receives launcher, bundle and manual changes. Coordination does not transfer those
components to Watcher. Name the contributing owners and their deliverables in the
assignment so their work is not left as an implied follow-up.

Required sequence before launch:

1. Agree the observer launch/identity interface with Pipeline and Launch and
   Distribution, including how the later startup task will use it.
2. Prioritize independent exit recording and fault/exception output, then bounded
   stalled-progress snapshots and the opt-in ProcDump procedure.
3. Deliver the diagnostic implementation, installed invocation instructions,
   configuration/output locations, actual verification and remaining limits.
4. Hand that interface to a **separate Launch and Distribution startup assignment**.
   That assignment integrates and verifies the persistent sign-in route.

Startup interface planning can overlap diagnostics work. Implement and receive
the shared diagnostic interfaces before dependent startup integration; do not
have two assignments independently change the same launch/logging contracts.
Deliver both in the same new candidate for final receiving. Use the concrete
[Pipeline continuation](PIPELINE_WATCHER_LAUNCH_PROMPT.md) and
[L&D startup assignment](LD_WATCHER_STARTUP_IMPLEMENTATION_PROMPT.md).

Avoid a circular dependency: demonstrate the diagnostic observer's independent
lifetime through a documented explicit launch route without requiring autostart
registration. Leave scheduled sign-in integration to the startup assignment.
If that independence cannot be established, report the concrete composition gap
to Pipeline; do not claim diagnostics complete by assuming a future task fixes it.

## Assignment and release boundary

Make an unexpected watcher or shared-handler disappearance diagnosable. Preserve
Python exception tracebacks, capture useful thread stacks for a stalled watcher,
and collect process-exit evidence outside the observed process. Provide a bounded
Windows dump workflow for investigations. Distinguish observed facts from possible
causes; do not label every disappearance a crash.

Before implementation, read the actual current production cutover receipt and
identify the installed application, configuration, Python runtime and model.
The candidate at prompt preparation was Task 10 C11, application 0.0.3, manual r4;
its acceptance and production activation were still outstanding. That dated
identity is context, not permission to assume it is now installed. Establish
candidate/operational separation and proceed on Owner issuance without requiring
cutover first. A missing live observation does not block isolated implementation.
Live activation remains a separate step.

At the 2026-10-19 document review, the current receiving handoff identifies C12
and manual r5, with acceptance/cutover still outstanding in the available records.
Its Owner-directed placement keeps application, settings, data and journals in
the extracted installation folder. Preserve that layout for diagnostic files
and use the actual configured runtime path; do not revive older automatic
AppData placement. Refresh the receiving/cutover record when this prompt is issued.

Read AGENTS.md, PROJECT_PLAN.md, PROJECT_STATUS.md, CURRENT_HANDOFF.md,
DEVELOPMENT_ENVIRONMENT.md, BANNED_IDEAS.md and team-governance/README.md first.
Read TASK07D_DATABASE_REQUEST_HANDLER_HANDOFF.md,
TASK07E_RUNTIME_LOGGING_HANDOFF.md, the current Watcher and distribution handoffs,
and [the startup assessment](WATCHER_WINDOWS_STARTUP_ASSESSMENT.md). Later Owner
decisions supersede historical handoff prose. For genuinely enrolled work, use
only the protected Trekker helper, retrieve the assigned record and dependencies,
and preserve delivery and receiving boundaries. Pipeline and L&D resume their
owning records on issuance as specified in the plan. Watcher enrolls this new
implementation separately; this document's existence alone does not dispatch it.

## Graceful background stop — added for prelaunch startup

Watcher owns a supported stop request for the configured runtime and actual
Watcher instance, using the same cleanup contract as foreground shutdown.
Agree application API/CLI wiring and acknowledgement with Pipeline. Preserve
the single-Watcher lease, identify stale requests/instances, and report bounded
stop timeout or failure truthfully. Avoid PID-only control and force-kill fallback.
Stopping during active CK3 play must not invent an observed exit, completed
capture or continued coverage. Explain any already accepted processing separately.
Do not implicitly stop the shared handler or cancel another client's work.

Deliver intentional-stop versus unexpected-exit outcomes to L&D so scheduled
recovery respects user maintenance. Verify ordinary background stop and shutdown
evidence against the installed candidate. Include this contract and the new
diagnostic interfaces in `docs/task10/WATCHER_DIAGNOSTICS_HANDOFF.md`; receive
Pipeline's early contract on TREK-9 and deliver source/reference on this prompt's
actual producer record. Pipeline and L&D each record their relevant receipt there.

## Incident motivating the work

On 2026-10-13, the morning CK3 run was protected and ingested successfully at
07:47 HKT as Run 20261012-7YAQCI. Watcher PID 3592 last wrote a heartbeat at
11:47:33 HKT and was absent when investigated. There was no terminal watcher
event or stderr traceback explaining its exit. The inspected Windows events
around that heartbeat did not establish a cause. The heartbeat timestamp is
not a measured death time.

A later surviving debug log begins at 15:56 HKT without a corresponding protected
capture. The remaining error/debug logs were copied as recovery evidence; that
copy did not create an ingested Run or reconstruct missed lifecycle observations.
The Owner authorized a restart, completed at 17:18 HKT. The new watcher and
handler were alive with advancing heartbeat/public-read evidence at 17:48 HKT.
Both replacement processes belonged to Windows job objects; their membership
does not establish the previous processes' jobs, applicable limits or cause of
termination.

Local incident evidence is in
`../.codex-tmp/watcher-restart-20261013/REPORT.txt` and adjacent preserved files.
Those files remain outside Git and may not exist on another machine. Do not
make them a product dependency. Historical PIDs are never current authority.

## Component ownership

Watcher owns lifecycle observation, capture, heartbeat/progress integration and
consumption of handler outcomes. Pipeline owns the shared handler, runtime
composition, application packaging and the shared logging owner. Launch and
Distribution owns the installed launcher, distribution and operator manual.
Coordinate interface changes through these existing boundaries; an external
observer must not become another ingestion engine or database owner.

`src/ck3chronicle/runtime_logging.py` remains the sole owner of runtime log paths,
handlers, formatting and rotation. Extend it for diagnostic output lifecycle
and configuration rather than adding independent logging configuration to each
component. Fault-time output may need a dedicated already-open descriptor;
that does not authorize another logging subsystem.

## Required diagnostic outcomes

### Independent exit observation

Implement an observer outside the watcher and handler processes. Establish and
document how it survives an observed process exit and how its Windows launch
and job lifetime differ from the observed targets. A sibling launched from the
same transient terminal is not sufficient evidence of independence. Its own
availability must be inspectable, including gaps when it was not running.

Retain process handles while observing actual worker processes, not only Python
or command-file launchers. Bind identity to PID plus process creation time,
executable and available runtime/configuration identity. Obtain handler identity
through the existing public probe rather than connecting to SQLite. Do not
launch a missing handler merely to check whether it exists. Re-identify a
replacement handler without treating an old PID as the same process.

Record observer attachment time, target identity, last observed heartbeat and
progress, exit detection time and Windows exit code in decimal and hexadecimal.
Record an actual process exit time when available, separately from detection
time. If access is denied, attachment was late, or evidence is unavailable,
record that limitation. Include launch/session/job information that can actually
be retrieved, with explicit unknown values for inaccessible flags or parent jobs.

An exit code, stale heartbeat or job membership does not identify the terminating
actor. Never invent a Python exception, manual kill, reboot or job-cleanup cause.
The observer must not change an unavailable ingestion result into success or
failure, retry requests, repair storage, or automatically restart processes as
part of this diagnostics assignment.

### Python exceptions and fatal faults

Audit main-thread and background-thread boundaries in the installed-version
source. Preserve useful traceback context for otherwise unhandled exceptions,
using existing events where adequate. Avoid duplicate reporting and preserve
normal Ctrl+C, shutdown and cleanup semantics. Do not swallow exceptions merely
to keep an unhealthy process apparently alive.

Enable Python faulthandler for watcher and handler entry points using the shipped
Python version. Ensure it is enabled in the actual handler child; interpreter
flags on the watcher do not automatically become flags on a subprocess command.
Keep diagnostic output open for its required lifetime and coordinate file
rotation/reopening with runtime_logging. Fault output must not depend on a
functioning database, normal logging locks or a fresh file allocation at the
moment of failure. Preserve earlier evidence across restarts with bounded storage.

Explain that supported fatal faults can produce Python thread stacks, while
external force termination and power loss may leave none. Do not promise native
stack features absent from the bundled Python version. Isolated Python launches
may ignore environment settings; verify the selected activation mechanism.

### Stack snapshots for stalled progress

Add a bounded means to capture all Python thread stacks when watcher progress
stops advancing while the process is still alive. Use actual lifecycle-loop
progress, not the absence of a game or a lack of ingestion requests. Make a
documented distinction between process health, capture progress and ingestion
progress: a slow handler operation must not imply that capture observation stopped.

Use the simplest reliable mechanism supported by the shipped runtime, such as a
faulthandler timeout rearmed by progress. Account for synchronous capture work,
sleep/resume and shutdown so expected pauses are not described as proven hangs.
Select and document a reasonable timeout and output bound from the actual polling
and capture behavior; the incident does not establish a mandatory numerical SLA.
Repeated snapshots should be limited and diagnosable without filling the disk.

A snapshot is evidence of where threads were at that instant, not a complete
execution trace or proof of deadlock. Keep fatal-fault capture available after
any bounded hang-snapshot limit. Do not turn snapshot collection into process
termination or block the capture loop waiting for an external diagnostic tool.

### Windows dumps for investigation

Provide an explicit, opt-in ProcDump workflow against verified watcher/handler
worker identities, covering unhandled exceptions and process termination.
Document how to obtain/locate Microsoft's tool, attach it, find its output and
stop collection without stopping the application. Respect applicable distribution
and license terms; do not silently bundle a downloaded executable or change
machine-wide postmortem-debugger registration.

Choose a bounded dump policy suitable for local diagnosis, with a documented
storage location and cleanup controls. Dumps can contain log contents, file paths
and other process memory, so keep them local by default. Do not upload them.
Document permissions, attachment failures and cases that cannot be captured.
Do not promise a dump will identify an external killer or survive machine power
loss. Report an unexercised dump trigger as unverified.

## Preserve existing behavior

Keep capture independent of handler availability, existing single-watcher locking,
public HandlerClient use, explicit configuration, selected models and normal
deduplication. Preserve the shared handler's independent lifetime and existing
explicit shutdown contract. Keep diagnostics out of CK3/mod sources, Run records,
native review shards and reporting semantics.

Do not implement the separately deferred ingestion/hash-lookup/retry redesign,
generation replay, schema migration, missed-run reconstruction or an automatic
restart policy. Autostart registration is a separate design/implementation scope;
consume its eventual approved launch interface without silently adding a service,
scheduled task, Startup shortcut or global Windows policy here.

Do not patch the current release in place or edit retained installed packages.
Deliver a new candidate through normal source, application and bundle owners.

## Verification and delivery

The chat recommendations are assigned here as follows: exit recording and
process/job identity belong to Independent exit observation; main/background
tracebacks and faulthandler belong to Python exceptions and fatal faults; thread
snapshots belong to Stack snapshots for stalled progress; exception/termination
dumps belong to Windows dumps for investigation. None is a chat-only follow-up.
Full continuous execution tracing is not requested. Unknown past causes remain
unknown, and the new collectors do not retrospectively recover old stacks.

Trace verification to the outcomes above. Inspect the actual installed next-RC
entry points, enabled fault handling, diagnostic destinations and observer target
identities. Demonstrate startup, advancing progress, ordinary stop/exit recording,
single-watcher behavior and capture/ingestion on a genuine owner-run CK3 lifecycle
when available. Exercise both foreground and the approved persistent launch path
where the environment permits; label environment-specific gaps explicitly.

Run `.\.venv\Scripts\python.exe -B tools/check_runtime_logging.py` for runtime
changes and relevant current checks. The Owner removed the synthetic/fault-injection
logging test module: do not restore it or manufacture diagnostic histories,
mock clients or production failures. If controlled exception/hang/termination
exercises are needed to prove the new collectors, specify the smallest disposable
exercise and obtain explicit scoped authority before executing it. Until then,
mark those trigger paths unverified rather than deriving a pass from code review.

Deliver implementation and component handoffs; documented configuration/defaults
and bounded output behavior; an operator procedure to inspect status, preserve
evidence and use ProcDump; and a verification matrix separating observed,
code-reviewed and unexercised behavior. Identify remaining limitations and any
additional proposed requirements explicitly. Package through the normal next-RC
process and leave production activation to its separately authorized step.

## Technical references

- [Python faulthandler](https://docs.python.org/3/library/faulthandler.html).
  Use the documentation for the Python version actually shipped.
- [Microsoft ProcDump](https://learn.microsoft.com/en-us/sysinternals/downloads/procdump).
- [Windows job objects](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects).
- [Nested jobs](https://learn.microsoft.com/en-us/windows/win32/procthread/nested-jobs).
