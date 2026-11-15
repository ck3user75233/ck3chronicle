# Watcher diagnostics and graceful stop — TREK-18

## Source delivery r2 — 2026-10-19

**Implemented and ordinarily verified; Pipeline source receipt is CMT-257;
Watcher has authenticated the combined installed r3 below.** Owner issued the Watcher continuation. Consumed Pipeline
CMT-243/244/247 and TREK-18 CMT-245; authenticated foundation r2 and shared APIs.
Named early receipt and exact callables are **TREK-9 CMT-248**, accepted/wired by
Pipeline in **CMT-250**. This supersedes the missing-interface intake below.
Pipeline review **TREK-18 CMT-252** is dispositioned in **CMT-254**: capture
snapshots remain armed with an explicit phase/uncertain-cause label; r2 adds
config-fingerprint mismatch detection before control. R1 delivery CMT-253 and
its frozen evidence remain intact; consume r2 for the combined wheel.

The latest [continuation coordination](../task10-deliverables/WATCHER_CONTINUATION_COORDINATION.md)
places L&D startup in the next stage. **Pipeline owns the explicit diagnostic launch/
composition route now**; independent installed lifetime remains an actual observation
to obtain, not a reason to withhold this source. L&D's later sign-in/bundle/manual
receipt remains separate. No production or retained-package changes.

### Source and ownership

Frozen source and patch: `.codex-tmp/watcher-diagnostics-20261019/source-r2/`.
The manifest gives exact source files, `cmd_watch` function bytes and verification pin.
`watcher.patch` SHA-256:
`3fc67e9c72ee864f7a7b6301e09eab811671a30f6b507192d1efa2c2faa1e391`.
It compares to foundation r2 and contains only Watcher changes, including only
`cmd_watch` within the shared CLI. Full `cli.py` snapshot additionally includes
Pipeline's registrations; do not apply it over later Pipeline work.

| Owning source | SHA-256 |
| --- | --- |
| `watcher.py` | `a3c5f3de9e7f61fcef80c6b76222e5c903a29c30386ea656d2085df764ae6009` |
| `watcher_processing.py` | `8c8ac11fffe2009bdd9faf7526f65bc7e3e74087ac5ba6a317270f0bb711d7fc` |
| `watcher_control.py` | `ede7c4674ba1d5df47ff559eaadff3ef5f9e3e5ed90718bb3051ade59137c0e6` |
| `exit_observer.py` | `9a38870a3d0562a65264a664acf9cb013f2138c7caadf066d286c686a9fa99ec` |
| `cmd_watch` extracted UTF-8 | `95bacd25cda3cad2e623f6b930b421066568ce281d32597b7f82e6625ee466bb` |

### Delivered callables and states

Caller selects the absolute config once through `config.configure(path)`; these
functions do not reconfigure or initialize defaults:

```python
watcher_control.status(timeout=2.0, *, expected_instance=None) -> dict
watcher_control.stop(timeout=30.0, *, expected_instance=None) -> dict
exit_observer.run() -> int
exit_observer.status(timeout=2.0, *, expected_instance=None) -> dict
exit_observer.stop(timeout=30.0, *, expected_instance=None) -> dict
```

The common envelope has `protocol_version=1`, `component`, `observed_at`,
`runtime_root`, `state`, `worker`, `error`. `worker` includes instance UUID, actual
PID/creation Unix nanoseconds/image/session/job identity, application/config identity,
state/update time, actual progress and diagnostics. Watcher additionally supplies
last observed heartbeat/capture and local processing counts/outcome. Handler status
is separately obtained by public `HandlerClient.inspect`; observer never starts it.
When a worker record is available, r2 adds `configuration_matches`, comparing its
fingerprint to the caller-selected configuration using Pipeline's `runtime_identity`.
A mismatch is `stale`, preserves the actual worker identity in output and refuses
stop before signalling. Both processes use their selected configuration snapshots;
status does not silently reload configuration inside a running component. Use a
fresh configured CLI invocation after editing. Stop before editing configuration
for maintenance; otherwise restore the intended original config to address that
worker. This mismatch branch is reviewed, not exercised with invented config changes.

Status reports `present`, `absent`, `stale`, `inaccessible`, or `unavailable`.
`present` establishes matching live process identity, not fresh lifecycle progress
or ingestion success. Inspect `updated_at`/progress timestamps. Missing state means
no published instance, not a retrospective process inventory. After an observed
process exits, its retained state is `stale`, even if its last lifecycle state was
`stopped`. A supplied expected-instance mismatch is also explicitly `stale`.
The timeout argument is validated; status reads a bounded local file and makes
nonblocking kernel checks, with no IPC wait. It does not promise interruptible
filesystem I/O on an unavailable filesystem.

Stop adds `request_signalled` when the event was set, `request_accepted` when the
worker acknowledges it, `exit_confirmed`, and `exit_code`. Only `stopped` means
matching acknowledged normal terminal state **and** actual worker exit 0. Outcomes
also include `absent`, `stale`, `inaccessible`, `unavailable`, `timeout`, `failed`.
The bounded wait never kills anything; timeout may leave accepted work/cleanup
running. An unreadable final acknowledgement cannot be turned into successful stop.
Invalid timeout/config raises for CLI code 2. Pipeline maps normal stop/absent to 0
and other stop outcomes to 1; synchronous observer returns 0 on intentional stop,
and exceptions propagate to the owning CLI's failure handling.

Control uses a unique per-instance Windows named event within the user session,
published only under the existing Watcher lease (observer has its own separate lease).
Stop retains the PID/creation-time-bound process handle and checks image before
signalling. Stale records cannot address the next instance's event. No PID-only
kill, new database owner or shared-handler stop is involved.

### Progress, output and limits

`watch_sessions` now calls progress at actual iterations and synchronous capture
entry. Snapshots use Pipeline's shared `process_diagnostics`, armed for
`max(120 seconds, 4 * poll_seconds)`, at most three one-shot snapshots per process.
Capture phase remains visible; a snapshot during slow copying is not proof of a
hang. A resumed long gap records unknown cause, including possible sleep/scheduling.
Shutdown cancels snapshots before waiting for accepted processing; fatal output
stays active throughout cleanup. Main/background traceback boundaries retain
existing useful exception events; propagated capture/probe tracebacks are not
duplicated at the outer loop boundary. Fatal executor failures become visible to
the loop even though Python futures retain their exceptions.

Stopping while CK3 is active ends observation without manufacturing an exit or
capture. An already-running synchronous copy reaches its existing safe publication
boundary. Cleanup waits for local submission/outcome work as foreground shutdown
does; `watcher_cleanup_started/completed` explicitly separate ended coverage from
processing. Accepted handler work is neither cancelled nor declared successful.

Under configured `<runtime>/watch/`:

- `watcher-state.json`, `exit_observer-state.json`: one replaceable latest state
  each, retained after exit to expose stale identities and coverage gaps.
- Existing `events-watcher.jsonl` and `watcher-heartbeat.json` keep their roles.
- `exit_observer-events.jsonl`: shared logger/rotation settings, default 10 MiB
  plus five backups. Events record observer availability, target attach/access
  limitations, detach and exits; the observer retains actual process handles.
- `watcher-fault.log` and `exit_observer-fault.log`: Pipeline's preopened fault
  destinations, current plus three earlier starts, no live descriptor rotation.

Status reads share Windows deletion. Later transient publication errors are logged
once per outage and followed by `control_status_publish_resumed` when publication
recovers; they leave the old timestamp visible and do not stop capture/exit collection.
Initial identity publication must succeed. A final publication failure can leave
stop evidence incomplete; no false success is reported. There is no disk byte quota.

Each target exit records attach/detection time, actual exit time when available,
decimal/hex Windows code, worker/runtime identity and last observed heartbeat/progress.
Handler heartbeat/progress are explicitly null when the public handler does not
provide them. Parent job handles/limits remain unavailable. Exit code or job membership
never establishes the terminating actor. Observer downtime/missed attachments remain
gaps; it cannot reconstruct old stacks or missed CK3 sessions.

### Invocation and preservation

Pipeline CMT-250 registers these commands. Examples are for the **combined wheel**
once installed, not a claim that the earlier r2 foundation contains Watcher changes:

```powershell
& $python -I -B -m ck3chronicle.cli --config $config watch-status --format json
& $python -I -B -m ck3chronicle.cli --config $config watch-observe
& $python -I -B -m ck3chronicle.cli --config $config watch-observe-status --format json
& $python -I -B -m ck3chronicle.cli --config $config watch-stop --timeout 30 --format json
& $python -I -B -m ck3chronicle.cli --config $config runtime-stop --timeout 30
& $python -I -B -m ck3chronicle.cli --config $config watch-observe-stop --timeout 30 --format json
```

Use the actual installed interpreter and absolute config. `watch-observe` is
synchronous and must be independently launched through Pipeline's explicit route;
launching it as another child of one transient console does not prove isolation.
Normal full maintenance order is Watcher stop, explicit handler stop, observe their
exit events, then observer stop. Future scheduled recovery inhibition belongs to L&D.
Preserve both `watch/` and handler `logging/` with their rotations before cleanup;
keep diagnostic/dump evidence local. ProcDump procedure below remains opt-in and
unexercised; no tool was downloaded or attached.

### Observed source verification and remaining receiving

`normal-20261019T215206/verification.json` SHA-256:
`32f246da561c966b2c320f988f38bcd373bf88b3fd4ca5d1881d53c8af611226`, under
`.codex-tmp/watcher-diagnostics-20261019/`. It uses a frozen source snapshot,
repository Python 3.12.14 and a copy of the genuine Task 10A.1 stored database.
Ingestion/retention were disabled for this ordinary control check. No mock client,
invented diagnostic history, production change or controlled fault was used.

| Check | Result / limit |
| --- | --- |
| Non-starting status | Initially absent for all three components; observer stayed alive before targets existed |
| Watcher health/control | Real idle lifecycle polls and heartbeat advanced; faulthandler enabled; duplicate start exit 1 preserved original instance |
| Ordinary stop | Watcher and observer acknowledged and actual workers exited 0; cleanup evidence retained |
| Shared handler | Genuine `latest_run` read completed; same handler survived Watcher stop, then explicit shutdown exited 0; database hash unchanged |
| Observer exits/replacement | Four normal exit records across two Watchers/two handlers; actual exit times and decimal/hex 0; observer reattached to new instances |
| Stale stop | Actual old Watcher instance ID rejected against its replacement; replacement stayed alive until its own stop |
| Retention | Watcher restart preserved earlier fault file as `.1` |
| Transient output degradation | R1 full check had two real status-publication denials; r2 had one. All logged/resumed with normal final acknowledgements; retained evidence, not injected tests |
| Static checks | Runtime logging owner and syntax checks pass; Watcher patch whitespace clean |
| Installed/independent route | Combined wheel and real job/console independence pending Pipeline; source sibling survival is not that proof |
| Genuine capture/new code | No CK3 start/exit occurred during bounded verification; remains unverified on new combination |
| Fault/hang/dump/active-play stop | Controlled triggers not authorized/executed; active-play stop code-reviewed only |

Failed observations are retained: `normal-20261019T214610` initially submitted a
read while external handler was still starting and exposed status replacement
failure; `normal-20261019T214809` exposed another transient observer state-write
failure. They are not passes. The observer recorded the first actual Watcher failure
exit 1; shared fault output captured the second actual observer exception. Reader
sharing and nonfatal subsequent status publication were repaired before final pass.
`normal-20261019T214653` is an earlier narrower normal pass. All task-started workers
were stopped normally; no force termination or fabricated failure was introduced.

R1's full pass is `normal-20261019T214927`; r2 repeats ordinary checks after its
fingerprint repair and verifies matching selected configuration. No config-mismatch
or artificial timeout/fault test was added.

Pipeline received r2 source/interfaces on TREK-18 CMT-257 and built the
intermediate combined wheel, received below. Watcher retains concrete producer
repairs. L&D later receives
usage/reference on TREK-18 by named comment and integrates sign-in. Final closure
requires remaining assigned receiving/repairs, with consumer-only final environment
work on TREK-16. Do not call r2 final launch acceptance.

### Combined installed r3 receipt — 2026-10-19

Watcher authenticated Pipeline's new intermediate wheel delivered on TREK-9
**CMT-258**; named Watcher receipt is **CMT-259**:
`.codex-tmp/pipeline-watcher-20261019/application-r3/ck3chronicle-0.0.3-py3-none-any.whl`,
SHA-256 `b90657074fec7f487a138000eaf55b3a454e3c65ae601abbb57dcd14a873b7f6`.
All 626 manifest payload members match source, wheel and installed bytes; the four
Watcher modules and combined CLI match frozen source r2. Existing approved model
`2b12932103f3a3111a4e1880` remains selected; this is not the final TREK-17 model wheel.
Installed invocation uses the actual isolated private Python 3.12.14 at
`.codex-tmp/pipeline-watcher-20261019/r3/evidence/runtime/python.exe` and absolute
`r3/evidence/settings/paths.toml`, with `[handler] launch_mode = "external"`.

Consumed Pipeline's actual installed `r3/combined-verification.json`, SHA-256
`e71d6505f69969dc0d3c7fd15335b58d754122c9103421609caf0f5dbba6b1a9`:
real lifecycle polls/heartbeat advanced; all three worker fault destinations were
enabled; Watcher-only acknowledged stop exited 0 while the same handler and
observer survived; an accepted genuine stored-Run query remained retrievable;
the observer recorded both target exits with actual exit times and code 0;
handler and observer then stopped explicitly, and all three launchers exited 0.
No new capture was reported; the genuine copied database stayed unchanged.

Watcher additionally ran all three installed non-starting status commands after
cleanup: retained Watcher/observer identities are stale, handler absent. Exact
receiver evidence, command results and upstream hashes:
`.codex-tmp/watcher-diagnostics-20261019/combined-r3-receipt.json`. The initial
receiver verifier incorrectly expected Watcher's `exit_confirmed` envelope field
in the handler result; corrected to its actual contract and separate bound-exit
evidence. It stopped before invoking controls; no product defect was inferred.
Separate `cleanup-observations.json` confirms stale Watcher/observer and absent
handlers in all five source-verification roots.

No installed integration defect remains identified. **Independent OS lifetime is
still unverified:** all installed workers reported immediate job flags `0x2800`;
survival of ordinary target exit cannot establish survival of the common host job.
Pipeline supplied the concrete [explicit ordinary-console route](PIPELINE_RUNTIME_REFERENCE.md#explicit-diagnostic-composition-before-sign-in-registration).
Remaining bounded observation: use separately opened user consoles outside the
developer job for the disposable installation, record actual identities/jobs,
stop Watcher normally, close only its finished console and verify the same handler
and observer survive; then stop handler, await its exit record and stop observer.
This needs that independent Windows session. It does not require sign-in registration
and has not been claimed as passed. Fault/hang/dump triggers, active-play stop and
a new genuine CK3 lifecycle remain unexercised. L&D's later scheduled route and
usage/reference receipt remain separately named obligations; no production activation.

## Dated intake evidence — before Pipeline r2 delivery

2026-10-19. **Intake and source audit complete; implementation is not delivered.**
Owner issued [the diagnostics assignment](../WATCHER_DIAGNOSTICS_NEXT_RC_PROMPT.md).
[The launch plan](../WATCHER_LAUNCH_READINESS_PLAN.md) requires agreement on the
shared interface before dependent edits. Refreshed TREK-9 has only its previous
application delivery/receipt (latest CMT-158); `WATCHER_RUNTIME_HANDOFF.md` does
not exist. TREK-10/11 retain C12/r5 receipts, not a startup contract.

Concrete coordination requests are **TREK-9 CMT-240** (Pipeline) and
**TREK-10 CMT-241** (L&D). They are requests, not received interfaces. Resume
those owning chats under their prepared prompts; then resume Watcher TREK-18.
Protected helper requests and intake observations are retained in ignored
`.codex-tmp/watcher-diagnostics-20261019/`.

Watcher owns this record and lifecycle/observer implementation. Pipeline owns
shared logging, handler, runtime composition, application CLI/configuration and
wheel on TREK-9. L&D owns scheduled startup/bundle on TREK-10, manual on TREK-11
and installed acceptance on TREK-16. Each records its own receipt on TREK-18.
Completed TREK-12/TREK-3 are unchanged. TREK-17 remains a separate final-model
dependency, not a reason to delay runtime engineering.

## Operational identity and candidate separation

Read the October 5 production cutover, October 13 incident receipt and the later
`.codex-tmp/watcher-restart-20261017/REPORT.txt` and `launch.json`. The October 17
Owner-authorized restart is the latest local operational receipt found. It reuses
the retained R3 application, not C12:

- Application: `ck3chronicle` 0.0.1, R3 wheel
  `7239a0c5b89e52f2df1d31028bdbf21b086e3600bf7c079347a1ee4f1d982959`.
- Installed entry interpreter: `.codex-tmp/pipeline-r3-packaging-20261005/deployment/Scripts/python.exe`.
  A fresh isolated import reports CPython 3.12.14 and the application under that
  environment's `Lib/site-packages/ck3chronicle`.
- Config: checkout `config.toml`; runtime `.ck3chronicle/wip/runtime`; database
  `ck3chronicle-schema3-20261005T112504Z.sqlite3` in that runtime.
- Installed selected model: `4ac4e8ee92346e6d14eacfbf`, manifest
  `839548e8c8143e01b63059848557dc94e9fe66f5e1924f6026442f7331a8ba9f`.
- October 17 receipt: worker 35608, launcher 14300, handler 19936 / instance
  `e2fd01f7d56844028f99e3ce83d439f8`. These are dated evidence, never control authority.

Fresh read-only inspection on October 19 found heartbeat worker 35608 with
advancing polls; Get-Process reports creation on October 17 at 11:16:47 HKT and
the underlying executable under `.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`.
This is consistent with a virtual-environment launcher; it does not independently
prove loaded application/model bytes. CIM command-line inspection was denied.
Existing journals record genuine capture and ingestion completion for Run
`20261019-4FYNVH`; this is historical operating evidence, not new-code acceptance.

One current-source public `HandlerClient.probe()` against the configured existing
handler failed with `RuntimeError: ValueError: unsupported handler command`.
Installed R3 source has no public `probe`/`inspect` command; current source does.
No private RPC, SQLite read, submission, handler launch or fallback was used to
work around this. Fresh public handler identity is therefore unavailable through
this API on the old installation. This does not establish handler death and does
not require legacy compatibility or a production upgrade to continue this task.

Latest receiving remains **C12/manual r5**, application 0.0.3 / wheel `f03afb5b...`,
Python 3.12.14, model `2b12932103f3a3111a4e1880`; acceptance/cutover is outstanding
in TREK-16 CMT-211. Preserve its in-folder `settings/paths.toml` and `data/runtime`
layout. Future isolated implementation must use its own explicit config/runtime,
not the operational config above or modified retained installations.

## Source audit and concrete agreement needed on TREK-9

This is input for Pipeline's single canonical runtime interface table, not an
agreed second contract or shipped commands. No dependent source edit has begun.

1. **Observer launch and identity.** Pipeline must provide the explicit installed
   launch route and its job/lifetime evidence, usable without sign-in registration.
   Watcher proposes `watch-observe`, `watch-status`, `watch-stop` application commands,
   all with the existing absolute `--config` authority. Pipeline owns naming/wiring;
   L&D consumes the agreed commands. The observer remains alive across ordinary
   target exits, records its own start/heartbeat/stop and coverage gaps, and performs
   no restart or ingestion. A sibling in the same terminal job is insufficient.
   Use a retained Windows process handle bound to PID, creation FILETIME and image;
   separately carry instance, config/runtime and application identity. Emit exit
   code in decimal/hex, process exit time if available, detection time and last
   observed progress. Inaccessible identity/job flags stay explicitly unknown.
   Pipeline must establish actual shared-handler independence as well.
2. **Non-starting handler status.** Current `HandlerClient.probe()` already uses
   public `inspect`, returning instance/PID/runtime identity without starting the
   handler. It currently collapses OSError/EOF into `None`, and has no bounded
   response wait. Pipeline needs distinguish absent/inaccessible/unresponsive and
   provide bounded observation so a stuck probe cannot stall exit recording.
   Watcher will use that public interface and retain old handles through replacement
   detection. No direct storage access or legacy-R3 probe adapter is proposed.
3. **Instance-bound graceful stop.** Keep `WatcherLease` as sole watcher admission
   authority. Publish an instance token with worker creation time/config/runtime;
   stop must address that identity and reject stale requests. A local authenticated
   control endpoint is preferred over an unbound PID/stop file. Pipeline owns CLI
   wiring and result presentation; Watcher owns endpoint/lifecycle semantics.
   Distinguish request acceptance, lifecycle-loop exit, cleanup pending, actual
   process exit, stale/absent identity, access failure and bounded caller timeout.
   Proposed caller wait is 30 seconds, configurable, with no forced kill or promise
   that cleanup itself always finishes in 30 seconds. L&D needs intentional stop
   suppression before it enables recovery; transport acknowledgement alone is not
   evidence that shutdown completed. Exact CLI codes remain Pipeline agreement work.
4. **Shared fault-output API.** `runtime_logging.py` must own preopened diagnostic
   descriptors, paths, retention and exception-hook lifetime. Request an owning
   context usable by watcher and actual handler child, with progress rearm/cancel,
   bounded snapshots and enabled/path metadata for status. Ordinary event APIs
   stay unchanged. Pipeline implements handler hooks and child activation; Watcher
   consumes these helpers. Preserve earlier output across starts; do not rotate
   away a descriptor still registered with faulthandler. A dedicated snapshot file
   or reserved fatal-output capacity must keep fatal output available after the
   snapshot cap. Pipeline chooses concrete defaults/bounds in the canonical table.

### Watcher integration findings

Inspected retained R3 and current owning source:

- `watch_sessions` already accepts `stop_requested`, checks it at loop/sleep
  boundaries, and captures only an observed game exit. `cmd_watch` does not wire a
  background control source. Preserve synchronous capture publication if stop
  arrives during copying; stopping during active play must only end observation.
- The unconditional `watcher_stopped` event runs in `finally`, including failure,
  before `WatcherProcessing.close()`. It is currently loop-exit evidence, not
  intentional-stop acknowledgement or proof that the process/children exited.
  New terminal evidence must identify reason and cleanup phase explicitly.
- `WatcherProcessing.close()` waits for the submission executor and pending-result
  monitor without a timeout. Keep accepted work separate from capture coverage;
  a stop waiter can time out while cleanup remains alive. Never shut down the shared
  handler, cancel another client or relabel an unavailable result to finish stopping.
- Handler submission, polling and retention already run off the capture thread.
  Loop progress must advance at actual lifecycle iterations, including idle game
  state; expose capture phase separately from ingestion request/result progress.
  Do not use last game transition or last ingestion as the stall clock.
- Existing capture/probe/main and dispatched-operation exceptions emit tracebacks
  through `watcher_event` while handling exceptions. Fatal outer monitor/thread
  failures and interpreter faults need shared hooks. Avoid duplicate tracebacks
  for exceptions already emitted and re-raised; preserve Ctrl+C/cleanup behavior.
- Existing default poll is 1 second and heartbeat 30 seconds. Proposed stall window
  is `max(120 seconds, 4 * poll_seconds)`, explicitly diagnostic, not an SLA.
  Rearm from completed iterations, label synchronous capture and sleep/resume gaps,
  cancel at shutdown. One timeout snapshot per stall episode, at most three per
  process lifetime, is the proposed bound; shared owner must enforce it even when
  progress resumes repeatedly. A snapshot never proves deadlock.

Python 3.12 supports explicit `faulthandler.enable` and timed all-thread snapshots;
the descriptor must stay open and be rebound after replacement. Prefer direct
activation in each actual process over environment-only flags (isolated launch).
Use non-repeating timers with `exit=False`; user-signal registration is unavailable
on Windows. Do not promise native C-stack capture from this version.
[Python 3.12 reference](https://docs.python.org/3.12/library/faulthandler.html).

Job membership alone does not establish limits, parent jobs or termination cause.
Pipeline must document the actual supported launch route and accessible facts;
Watcher records unknowns. [Job objects](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects)
and [nested jobs](https://learn.microsoft.com/en-us/windows/win32/procthread/nested-jobs).

## Opt-in ProcDump procedure — reference preparation, unexercised

Download separately from [Microsoft ProcDump](https://learn.microsoft.com/en-us/sysinternals/downloads/procdump),
review its license and verify support for the investigation host. Do not bundle it,
auto-accept the license, register `-i`, or enable upload via `-wer`. Keep output local.
The page currently documents v12.02 and Windows 11+/Server 2016+ support.

After the new candidate exposes verified worker identity, record its PID, creation
time, executable, instance and config. Recheck immediately before attaching; if it
changed, stop and obtain the new identity. Never use a historical PID or process
name wildcard. Use a new empty case folder under the configured diagnostic root.
Run one of these in a separate investigation console, substituting actual values:

```powershell
# $procdump is the explicitly located executable; $workerPid is freshly verified.
# $caseDirectory is an empty folder for this one worker/collection.
& $procdump -mm -n 1 -e $workerPid $caseDirectory  # unhandled native exception
# Or, in a separate collection:
& $procdump -mm -n 1 -t $workerPid $caseDirectory  # process termination
```

One mini dump per collection, at most two collections per investigation (one per
trigger), bounds count, not bytes. Check disk space before attachment, inspect
actual size, preserve selected evidence and explicitly remove unwanted case files
when finished; do not silently overwrite. Dumps can contain paths, logs and other
process memory. Do not upload them. Cancel from the collection console with Ctrl+C
or `& $procdump -cancel $workerPid`; verify collector exit without stopping the app.
Avoid force-killing ProcDump during collection. Permission denial/debugger conflicts
must be reported, not bypassed automatically. Python exceptions need not become
native unhandled exceptions. Neither trigger proves who terminated a process;
power loss can leave no dump. Trigger behavior remains unverified.

## Verification and continuation

| Outcome | Evidence on this continuation | Remaining work |
| --- | --- | --- |
| Enrollment/receiving | Protected full inventory, TREK-9/10/11/16/17 comments; new TREK-18 | Pipeline/L&D agree early contract and record named consumption |
| Installed boundary | R3 import/version/selection and October 17 restart receipt; current heartbeat/process read | Current command line inaccessible; fresh public handler probe unsupported on R3 |
| Independent exit evidence | Source/official API review only | Owning launch delivery, implementation, installed ordinary-exit proof |
| Faults/exceptions | Existing boundaries audited; Python 3.12 documentation checked | Shared output API, actual entry activation, scope-approved trigger exercises |
| Stalled progress | Loop/capture/ingestion/shutdown boundaries reviewed | Implement bounded snapshots and inspect installed enablement |
| Graceful stop | Existing lease/callback/cleanup reviewed | Agreed identity/acknowledgement, implementation and installed normal stop |
| ProcDump | Official procedure prepared | No download, attachment or trigger exercise performed |
| Logging ownership | `python -B tools/check_runtime_logging.py` passed | Repeat for actual runtime edits |
| Genuine CK3 lifecycle | Existing October 19 operating journal only | New installed candidate lifecycle when Owner-run evidence is available |

No synthetic/fault-injection module or histories were created. After implementation,
any requested exception/hang/termination exercise must name its disposable installed
process/config, one trigger, expected files/count bound and cleanup, then obtain
specific Owner authority before execution. Such exercises cannot replace ordinary
installed stop or independent-lifetime evidence. Production remains untouched.

Next: Pipeline resumes TREK-9 and delivers the early shared table/APIs and explicit
independent launch route; L&D resumes TREK-10 for interface planning. Watcher reads
their actual replies, receives the early contract on TREK-9, then implements owning
modules and coordinated `cmd_watch` integration. Source edits, build and installed
verification remain outstanding. Do not mark TREK-18 delivered or diagnostics complete.
