# Prelaunch shared runtime contract — TREK-9

## 2026-10-21 replacement repair: r4c / control version2

Owner directed Pipeline to fix the replacement, rather than activate r4b with the
known final-status defect. Fresh immutable r4c wheel SHA-256
`0c0afe6c8e4a459545345b70da088ce67fd71aafd44d4934339dd1161e144f8b`
(2,824,996 bytes) is in `.codex-tmp/pipeline-handler-access-20261020/r4c/application/`.
All627 payloads authenticate; only `watcher_control.py` changes from r4b. All453
retained resources, model/Learner/backend/dependency pins and reporting access
implementation are unchanged. Earlier artifacts are preserved.

| Surface | Concrete version2 behavior |
| --- | --- |
| Worker `control_version=2` | Additive to protocol_version1. Same callable/configuration/instance binding. A per-instance manual-reset cleanup event is created before initial status publication. |
| `ControlHost.publish` | Windows access/sharing errors5/32 retry within0.2s ordinarily or2s for final stopped status. Other failures preserve prior handling. After owning cleanup reaches stopped, signal the cleanup event even if file publication remains unavailable. |
| `watcher_control.stop`, `exit_observer.stop` | Open and retain that instance's event with SYNCHRONIZE access before requesting stop. Report stopped only after actual creation-bound process exit0 plus positive cleanup acknowledgement. Nonzero exit/missing acknowledgement remains failed; timeout remains bounded with no force kill. |
| Stop result additions | `cleanup_confirmed`, `cleanup_source` (`instance_event` or legacy `legacy_status_file`), `final_status_published`. If cleanup/exit succeed but terminal file was not observed, return stopped with `status_warning`; preserve the actual old worker snapshot instead of inventing its final fields. |
| Version1 workers | Existing persisted-state/accepted-stop checks retained; no completion event assumed. Their actual failed envelope remains historical evidence. |

Installed r4c ordinary verification passes: Watcher and observer both return
stopped/cleanup_confirmed/instance_event/exit0/final_status_published; observer
records both target exits; same shared handler survives Watcher exit and returns
an already accepted genuine get_run result afterward. All18 control/reporting
read comparisons pass on two genuine retained Runs; all three test workers exit0
and DB hash remains unchanged. Exact evidence `r4c/combined-verification.json`.
Logging ownership passes. Persistent sharing denial and crash/hang branches are
code-reviewed, not fault-injected; no claim of reproducing the external lock owner.
R4c still needs ordinary Owner activation/live cross-account receipt; r4b's earlier
cross-account proof is retained for its unchanged reporting implementation.

## 2026-10-20 reporting-access repair continuation

The activated r3 handler's default pipe ACL denies request writes by the distinct
managed reporting account. This is now reproduced at `CreateFile`, with actual
pipe ACL and client/server token evidence. Prior same-account passes did not
exercise this boundary. The live installation is unchanged and reporting access
there is **not restored**. [Exact diagnosis, repair and remaining acceptance](HANDLER_REPORTING_ACCESS_20261020.md).

Intermediate r4b candidate wheel SHA-256:
`e1bdaf2a547442457db75476850c6168891f9015f3f273eb30690ee3e05543d2`,
in `.codex-tmp/pipeline-handler-access-20261020/r4b/application/`.
Its `artifact.json` authenticates source/wheel/private installation and all 453
unchanged retained resources. It is not the final launch artifact or activated r3.
Initial r4a (`213bbde2…e5a13c`) is preserved as failed verification evidence, not
a usable delivery; its actual listener race and accompanying failure-exit repair
are recorded in the repair handoff.

At 23:43 HKT on October20, isolated cross-account acceptance passed: actual
Owner-host/managed-client, nine matching genuine public reads per account,
same instance/process/worker/config identity, graceful host exit0 and unchanged
copied database. Evidence:
`.codex-tmp/pipeline-handler-access-20261020/cross-account-20261020T154309890338Z/result.json`.
The live Owner baseline also passed21 reads. Live r3 managed access remains
unrepaired until coherent activation and live verification. The Owner has now
explicitly authorized that prepared activation; ordinary-shell helper execution
is pending, as detailed in the repair handoff.

| Additional surface | Owner | Contract |
| --- | --- | --- |
| `inspect` failure `error_details` | Pipeline | Additive version-1 details: exception class, WinError, errno and transport stage. Actual denied observation is `inaccessible`, WinError 5, `open_pipe`. |
| `HandlerUnavailableError` | Pipeline | RuntimeError subclass retaining observation/state/access/details/winerror; no request accepted. Inaccessible/uncertain states never advise replacement startup. |
| `[handler] reporting_client_sids` | Pipeline | Opt-in explicit Windows user SIDs, no default grant. Own separate local reporting pipe in the same host/serial worker; no changes to control-pipe ACL. Exact grant needs installation-owner authorization before live configuration. |
| `HandlerClient(database, *, access="reporting")` | Pipeline | Explicit non-starting reporting endpoint; existing read operations/results only. No control fallback, ingest, shutdown or non-read-result access. Same absolute installed config/application identity is mandatory. Default `access="control"` preserves existing callers. |

Ordinary installed verification and cross-account acceptance are tracked in the
repair handoff. Watcher source/`cmd_watch` and shared logging are unchanged by r4.
Production maintenance remains separately authorized; L&D setup CMT-263 and final
TREK-17 model/artifact/receiving obligations remain open. The dated r3 delivery
below is preserved.

2026-10-19. Pipeline owns this table. **Interface revision 1, combined runtime r3**
is built and installed-verified; foundation r2 and its evidence are preserved.
R3 adds external-host composition and agreed Watcher CLI registrations, consuming
Watcher source r2 (TREK-18 CMT-256, received CMT-257). Watcher received foundation
r2 and confirmed callables in CMT-248; Pipeline accepted in CMT-250.
Combined r3 is delivered on TREK-9 **CMT-258** and received by named Watcher
consumer **CMT-259**, with no source/API/integration defect. Frozen delivery
references are retained under `r3/reference/`; this live table adds the receipt.
L&D startup is a later stage under the corrected common continuation; it is not
a gate for current Pipeline/Watcher source delivery. This is an
early delivery, not completion of TREK-9 or the final launch artifact. Watcher
TREK-18 CMT-240 supplies the control/snapshot proposal; Pipeline accepts its names,
30-second stop waiter and three-snapshot policy in CMT-243. Concrete owning
callables and source are received; independent ordinary-console proof remains.
Authority: [Pipeline assignment](../PIPELINE_WATCHER_LAUNCH_PROMPT.md) and
[launch plan](../WATCHER_LAUNCH_READINESS_PLAN.md). C12 remains historical delivery.

## Interfaces and sole editors

| Surface | Owner/editor | Revision 1 contract |
| --- | --- | --- |
| `HandlerClient.inspect(timeout=2.0, *, expected_instance=None)` | Pipeline, request_handler.py; implemented r2 | Non-starting, bounded JSON-compatible observation: `protocol_version=1`, `state`, `database`, `observed_at`, `handler`, `error`. States `present`, `absent`, `inaccessible`, `unresponsive`, `unavailable`; `stale` means supplied expected instance differs from the responding instance. Only Windows missing-pipe establishes absent. No configuration initialization, SQLite, journal allocation or worker launch. |
| `HandlerClient.probe()` | Pipeline | Existing successful identity response/None for absent; inaccessible and other indeterminate observations raise, never masquerade as absent. Existing setup therefore fails closed. |
| Handler identity | Pipeline, database_handler.py / process_identity.py; implemented r2 | Retain `instance`, `pid`, `worker_id`, `runtime_identity`; add actual worker `process` (`pid`, `created_unix_ns`, OS executable, `session_id`, `in_job`, `immediate_job_limit_flags`, unavailable fields), `runtime_root`, `state`, `diagnostics`. PID is the handler worker, not a venv launcher. Identity uses integer Unix nanoseconds converted from Windows FILETIME. |
| `HandlerClient.shutdown(timeout=30.0)` | Pipeline | Non-starting explicit handler-only stop, bounded acknowledgement and process-exit confirmation; timeout raises and does not kill. Existing 07D semantics: finish active database safe boundary, reject unfinished work, release preparation locks. This is **not** a promise to complete every queued request. |
| `handler-status --format json`, `runtime-stop --timeout 30` | Pipeline, cli.py | Status uses inspect, no foreground logging/config creation. runtime-stop retains Watcher-lease exclusion and stops only handler. Full maintenance must first stop Watcher. |
| `handler-serve` | Pipeline, cli.py; implemented r2 | Synchronous host of the configured database, exclusive existing pipe admission, one serial database writer. Suitable for an independently managed lifetime; the command itself does not create that OS boundary or register a task. |
| `watch-status`, `watch-stop` | Watcher modules; Pipeline CLI; installed r3 | CMT-248/250: `ck3chronicle.watcher_control.status(timeout=2.0, *, expected_instance=None)` and `stop(timeout=30.0, *, expected_instance=None)`. CLI supports `--timeout`, `--expected-instance`, `--format json/text`. Config selected once at entry; no positional config. Watcher owns lifecycle/cleanup and stop-during-play behavior. |
| `watch-observe`, `watch-observe-status`, `watch-observe-stop` | Watcher modules; Pipeline CLI; installed r3 | `ck3chronicle.exit_observer.run() -> int` synchronous; `status` and `stop` have the same signatures as Watcher controls. Status/stop commands never start observer/handler. Observer retains PID **and creation-time** handles, never restarts/ingests. Owning source r2 received CMT-257. |
| `[handler] launch_mode = "external"` | Pipeline config.py / request_handler.py; installed r3 | Opt-in explicit hosting: submissions use only an existing ready handler with the same application/config identity. Absent/uncertain/unready/mismatched host rejects admission without creating logs, launching a child or resubmitting work. `handler-serve` still explicitly starts the one host. Default `on_demand` preserves existing behavior. `handler-status` adds selected launch_mode. |
| `runtime_logging.process_diagnostics(component, *, database=None, runtime_root=None)` | Pipeline, runtime_logging.py; implemented r2 | Context manager owning pre-opened fault descriptor and main/thread traceback handling. Yields `progress(timeout=120)`, `pause_snapshots()`, `status()`, `thread_failure` Event. Handler child activates it directly. Watcher invokes progress with `max(120,4*poll_seconds)` at actual loop progress, and owns expected-pause/cleanup semantics. |
| Scheduled action and recovery | L&D, packaging/windows | Synchronous wrapper returns actual child exit; 0 intentional, 1 unexpected, 2 invalid configuration. Wrapper must not flatten nonzero to success. L&D alone inhibits/cancels retry before stop/maintenance and owns bounded recovery. No detached-success wrapper. |

Pipeline edits handler/request/identity/shared logging and CLI control registration.
Watcher has exclusive editing ownership of the `cmd_watch` function under CMT-243;
Pipeline does not edit that function during Watcher's implementation. Watcher owns
lifecycle/lease/progress/observer modules; CMT-248 confirmed callables before wiring.
L&D owns packaging and canonical manual assembly. Retained Learner/backend copies
are immutable and are not edited to match newer application logging APIs.

## Lifetime and maintenance

Source now launches handler with CREATE_NO_WINDOW, explicit selected config,
the calling interpreter and `-I -B -X utf8`; installed worker paths prove these
resolve inside the isolated private runtime. Actual r2 worker 15632 survived the
submitting caller's exit and a second client consumed its accepted result two
seconds later. This is ordinary caller-exit evidence, not console/job independence.
Its immediate job flags were **10240 / 0x2800**, including KILL_ON_JOB_CLOSE and
BREAKAWAY_OK; ancestor-job handles are unavailable. This identifies an actual
termination boundary on this managed host, not the future Scheduler task's policy
or the October incident's cause. No job was terminated to test it.

[Microsoft's flag definitions](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-jobobject_basic_limit_information)
and [immediate-job query semantics](https://learn.microsoft.com/en-us/windows/win32/api/jobapi2/nf-jobapi2-queryinformationjobobject)
bound this interpretation. Later L&D receiving must return actual scheduled task
job/session evidence for the independently managed observer/handler lifetime.
`handler-serve` supplies the single-host action if independent management is needed;
no second writer, extra task, breakaway flag or recovery authority is silently added.
Independent observer registration is L&D's owning work, not an observer restart loop.

### Explicit runtime composition before scheduled startup

Pipeline supplies the current manual composition: select one absolute configuration
with `[handler] launch_mode = "external"`; start its private interpreter's synchronous
`handler-serve` from an ordinary user console independent of the Watcher launcher.
Confirm `handler-status` is `present`/`ready` with matching config/executable/model
roots. Start `watch-observe` separately, confirm observer status, then start `watch`
from a third console. Watcher and observer are not parents of the handler or each
other. The sole pipe admission still prevents a second writer. No registration,
breakaway, supervisor or new dependency is part of this composition.

The external mode prevents a later submission from defeating that separation by
auto-starting an inherited child if the host exits. It does not establish OS
independence for a host launched inside a shared developer job. Current tool-run
processes have an enclosing kill-on-close job; closing that host is not an authorized
verification here. Independent ordinary-console and future scheduled-route proof
remain distinct observations. The reference gives the bounded external procedure;
this limitation does not defer component source delivery to L&D.

### Agreed Watcher control envelope

All four status/stop callables consume the configuration already selected by
`config.configure(absolute_path)`. They return `protocol_version=1`, `component`
(`watcher` or `exit_observer`), `observed_at` UTC, `runtime_root`, `state`, nullable
`worker`, and `error`. Worker identity includes instance UUID, shared `process`
identity, `runtime_identity`, `runtime_root`, lifecycle state, `updated_at`, progress
and diagnostics. Observation states are `present`, `absent`, `stale`, `inaccessible`,
`unavailable`. Stop adds `request_accepted`, `exit_confirmed`, `exit_code`; states
are `stopped`, `absent`, `stale`, `inaccessible`, `unavailable`, `timeout`, `failed`.
CLI preserves the full envelope. Status exits 0 only for present/absent; stop exits
0 only for stopped/absent; other observations/outcomes exit 1. Invalid configuration
or timeout exits 2. `watch-observe` propagates the owning `run()` result.

These CMT-248/250 agreements are implemented in r3. Ordinary installed matched
identity/status/stop cases pass; denied/timeout/failure branches were not injected.
TREK-18 CMT-254 clarifies that the capture-phase timer intentionally stays armed
to collect a bounded snapshot if synchronous copying stalls; the published phase
and unknown-cause label distinguish it from ordinary loop observation. Cleanup
pauses the timer. Pipeline accepts this disposition in CMT-255; no capture/hang
trigger was exercised. Configuration fingerprint mismatch reports stale before
stop signalling in received Watcher source r2; the published worker remains visible.
The named event/lease and retained bound handle belong to Watcher. `absent` alone
does not prove all children/launchers quiescent or grant maintenance permission.

Full maintenance order: L&D inhibits recovery and future starts; request graceful
Watcher stop and verify its actual worker exit; explicitly stop handler using the
public bounded shutdown contract; stop/verify observer after it records target
exits; verify all installed workers/launchers quiescent; only then replace files.
A timeout, denied access or partial stop leaves maintenance incomplete. No caller
may call a vanished pipe alone proof that every worker has exited.

## Paths, exits and verification boundary

Every installed command uses the supplied absolute `--config` path before its
subcommand. C12 supplies `<installation>/settings/paths.toml`; runtime/log paths
come from that file and stay in its configured in-folder data layout. No status
command creates defaults. The bare CLI's existing bootstrap is not a scheduled
launch fallback. Handler JSONL remains `<database-parent>/logging/<database-name>/handler.jsonl`;
Watcher JSONL remains `<runtime-root>/watch/events-watcher.jsonl`.

Fault output is `handler-fault.log` beside the handler JSONL, or
`<runtime-root>/watch/watcher-fault.log` / `exit_observer-fault.log` for those
components. The caller must hold its exclusive lease before entering diagnostics.
Rotation occurs **before open**, retaining `.1` through `.3`; the current descriptor
stays open until timeout cancellation and faulthandler disable on context exit.
Ordinary handler restart preserved the prior fault file exactly as `.1`.

Each process permits three one-shot timed snapshots, eight ordinary unhandled
tracebacks capped at 64 KiB each, and retains fatal handling after snapshot
exhaustion. `progress` cancels/rearms and conservatively counts descriptor growth
since arming as a consumed snapshot; `pause_snapshots` cancels before expected
blocking phases/shutdown. No repeating timer, termination or recovery is attached.
Python 3.12 limits fault-stack frames/threads/strings; this is bounded collection
and retained-file count, **not an absolute filesystem byte quota**. No C-stack
support is claimed. [Python 3.12 descriptor/timer contract](https://docs.python.org/3.12/library/faulthandler.html).
Watcher owns labeling sleep/resume and capture pauses; a snapshot is not a hang diagnosis.

Unhandled handler threads signal failure, leave traceback evidence and initiate
normal host cleanup. Database worker failure unblocks queued waiters with unknown
outcomes, never asserts rollback. ThreadPoolExecutor's otherwise-retained fatal
exception is explicitly recorded. Existing ordinary request exceptions keep their
original result/log semantics. Main failures do not duplicate the retained full
traceback in JSONL. Fault/hang/exception triggers are code-reviewed, not exercised.

## Combined intermediate r3 — installed receiving, 2026-10-19

Fresh wheel: `.codex-tmp/pipeline-watcher-20261019/application-r3/ck3chronicle-0.0.3-py3-none-any.whl`.
SHA-256 **`b90657074fec7f487a138000eaf55b3a454e3c65ae601abbb57dcd14a873b7f6`**;
**2,820,236 bytes**, same display version 0.0.3, new exact bytes.
[Manifest](../../.codex-tmp/pipeline-watcher-20261019/r3/artifact.json) SHA-256
`79d5de7336b6978dffaf6765e5e682ba73ddc0f22356662ffbd370efe21958e4`.
All **626** source/wheel/installed payload members match. All **453** retained
resource members match prior C12. No retained package, dependency or default model
changed; the full model/Learner/backend/runtime pins below and in the manifest remain.
The actual installed classifier loads approved model `2b12932103f3a3111a4e1880`.
This is an intermediate runtime artifact; TREK-17 has not supplied an approved
replacement, and neither experimental v65 model is included.

Watcher source r2 is authenticated and received on TREK-18 CMT-257, resolving
CMT-255's configuration binding repair. Patch hash
`3fc67e9c72ee864f7a7b6301e09eab811671a30f6b507192d1efa2c2faa1e391`;
`cmd_watch` byte hash `95bacd25cda3cad2e623f6b930b421066568ce281d32597b7f82e6625ee466bb`
is preserved in the combined CLI. The first Pipeline function verifier normalized
newlines before hashing; it was corrected to authenticate the producer's frozen
UTF-8 bytes. No source defect or replacement was inferred from that verifier error.

Installed runtime/config: `r3/evidence/runtime/python.exe` and
`r3/evidence/settings/paths.toml` under the work root above. Settings use explicit
external hosting and disable ingestion/retention for these bounded checks. The
database is a fresh copy of the two genuine Task 10A.1 Runs; source/copy SHA-256
remains `b9fb795d488d2245d21c1c6b6ed2e9ae4f93acc1a59d38f04b35dbe303f0019d`.

| Requirement | Observed on installed r3 | Limit |
| --- | --- | --- |
| Non-starting controls | Initial handler/Watcher/observer status absent; full file/directory inventory unchanged. Absent external submission also made no files/worker. | Denied access, unavailable filesystem and stalled I/O not injected. |
| Exact identity/config | Actual workers 33972 Watcher, 52076 handler, 52056 observer; all entry/worker images inside private runtime, exact config/model roots, configuration_matches true. | These are dated evidence, never future control authority. |
| Ordinary progress/diagnostics | Actual idle CK3 polls advanced; Watcher/handler/observer fault handling enabled at their configured paths. | No CK3 start/exit or capture occurred; no active-play, snapshot/fault/hang/dump trigger. |
| Watcher-only stop | Expected instance acknowledged; actual worker exit 0, launcher exit 0. Same handler/observer instances survived. | Shared enclosing developer job is not an independent console/task boundary. |
| Accepted work | Separate client submitted genuine list_runs and exited; another retrieved both stored Runs after Watcher stopped. | No invented history, ingestion/reingestion or long-operation guarantee. |
| Observer exits | Retained handles yielded both normal target exits, actual exit times plus detection/attach timestamps and decimal/hex 0. Observer then acknowledged stop and exited 0. | Does not prove survival of an enclosing job closure or reconstruct a terminating actor. |
| Full local maintenance | Watcher stop, explicit handler stop, observe both exits, observer stop; all three actual workers and launchers exited 0. | Automatic recovery/task suppression is later L&D work; no tasks registered. |
| Argument outcomes | All six bounded-control commands reject nonpositive timeout with exit 2 before runtime work. | Unexpected-exit/fault recovery remains code-reviewed only. |
| Ownership/resources | Runtime logging checker passes; source/member authentication, private imports and selected-model loading pass. | No new dependency verification/download campaign or retraining. |

All three workers reported session 1 and immediate job flags **0x2800**. Pipeline
has demonstrated ordinary target exit and separation of application ownership,
not survival of this common host's destruction. Current tools launch within that
managed job; no Windows UI runner is exposed to open an independent interactive
session, and current scope excludes task registration. Use the explicit bounded
ordinary-console procedure in the reference for that remaining observation.

Evidence: `r3/{artifact.json,combined-verification.json,combined-commands.json,
supplement.json,genuine-input.json}` and exact per-command stdout/stderr. Previous
r2/r1/source-verifier evidence and all immutable packages remain intact.

## Exact early foundation r2 artifact and observed checks (preserved)

Wheel (display version remains **0.0.3**, bytes differ from C12):
`.codex-tmp/pipeline-watcher-20261019/application-r2/ck3chronicle-0.0.3-py3-none-any.whl`.
SHA-256 **`eb7e1cc70ec73c6f5fa9fa9d92ebd99b749f22566645a585f1bf7395655af665`**;
**2,811,468 bytes**. [Exact manifest](../../.codex-tmp/pipeline-watcher-20261019/r2/artifact.json)
records 624 source/wheel/installed payload correspondences; all 453 retained
resource members equal C12's wheel. Old archives and r1 intermediate are preserved.

Model `2b12932103f3a3111a4e1880`, manifest
`02c70654c3ffa9678df80108985206a12c92bb67b0c36311fbec393b329e1505`;
Learner `2ec4b671428a75de65c0ccd614b3bf15e04fdb83444689821d71864c2caaf485`,
manifest `9ba2c5faa9253aafb2ddea5dc473819be68d43f669abc63a23463d6613151b8e`.
Retained backend copies are unchanged. Existing Python 3.12.14 and chardet 7.6.0
(wheel `99bdf02c44a943448e82196ea735bd057a3ecc3e0b9a82dbbeff8f563fd9ae64`)
were reused offline. No dependency download, retraining or model adoption occurred.

| Requirement | Observed on r2 | Code-reviewed / unexercised |
| --- | --- | --- |
| Non-starting status | Absent before start; file/directory inventory unchanged; absent after stop | Access denied, stalled IPC, stale instance, invalid configuration not injected |
| Actual installed identity | Worker PID/creation time, bundled executable/application/model/config roots, isolated sys.path, actual selected old model | Clean-machine/environment acceptance belongs to TREK-16 |
| Shared lifetime | Caller exited; later client obtained the real accepted list_runs result and get_run; two genuine stored Runs | Console/task/job closure and long-running accepted work not exercised |
| Stop | Public bounded stop confirmed worker exit; subsequent status absent | Timeout, partial cleanup, startup contention and background faults not injected |
| Independent host action | `handler-serve` remained synchronous, actual host PID matched public identity, ordinary stop produced exit 0 | Independent Windows-managed launch/registration remains L&D coordination |
| Diagnostics | Actual child faulthandler enabled, exact configured destinations; next startup preserved prior fault bytes as .1 | Exception/fatal/hang triggers unexercised; Watcher has not yet integrated |
| Evidence preservation | Genuine Task10A.1 database copied; source and copy SHA-256 unchanged after public reads | No capture, ingestion, retention, historical replay or production access |
| Checks | Runtime logging ownership; installed imports/model loading; source/member authentication; ordinary command journals | No synthetic suite or fabricated histories |

Raw evidence: `.codex-tmp/pipeline-watcher-20261019/r2/` contains
`runtime-verification.json`, `host-verification.json`, `installed-identity.json`,
`genuine-input.json`, exact command/output files and isolated journals.
Verifier corrections are disclosed in `verification-correction.txt` and parent
`r2-recorder-correction.txt`: initial catalog source mapping was wrong; attempted
in-place disposable wheel install correctly refused a collision, and subsequent
shell checks still exercised r1. R2 was then installed fresh and checked separately.
Neither tooling error is a passed r2 check or an application defect.

[Technical CLI/API reference for L&D](PIPELINE_RUNTIME_REFERENCE.md).

## Intake and outstanding inputs

Protected team-state pipeline, full 17-record inventory and TREK-9/10/11/16/17
were retrieved with later comments. TREK-9 CMT-158 receives only prior 0.0.3.
TREK-10/11 CMT-209/210 and TREK-16 CMT-211 receive C12/r5 with their limits.
The next refresh found actual Watcher **TREK-18** and CMT-240/242; Pipeline replied
with CMT-243 and added TREK-18/TREK-17 final-wheel dependencies. The earlier
no-record observation and Watcher's early no-handoff observation are history.
TREK-17 CMT-238 remains design discussion;
neither v65 trial is approved. Runtime foundations may use the existing model,
but a final combined launch wheel requires the intended reviewed delivery.

The corrected single-receiver convention is settled: preserve TREK-9's L&D receiver
and TREK-18's Pipeline receiver; secondary consumers use revision-specific named
comments. Watcher's early r2 receipt is CMT-248. No helper repair or second receiver
tag is needed. TREK-9 stays open for owning repairs, source/artifact receiving and
the final reviewed-model wheel; later L&D startup/environment work is not a current
component implementation gate.

## Continuation input list

| Owner | Exact remaining input/action | Delivery reference |
| --- | --- | --- |
| Watcher | Completed component receiving: exact combined r3 and reference received, no defect. Further concrete defects return to their owner. | TREK-9 CMT-259; source r2 CMT-256 received CMT-257 |
| Pipeline | Deliver combined r3 and resolve concrete consumer defects; later integrate reviewed model and obtain final artifact receipt | R3 exact artifact/installed evidence above; source and CLI integration complete |
| Pipeline / ordinary-session receiving | Demonstrate independent worker launches outside the common developer job, then close only the finished Watcher console and verify handler/observer survive | Explicit bounded procedure in PIPELINE_RUNTIME_REFERENCE.md; no registration or injected termination |
| Learner | Reviewed intended immutable CK3 1.20 runtime delivery, distinct from two unapproved trials | TREK-17 CMT-237/238; final artifact only |
| L&D (later stage) | Receive combined artifact/reference, implement sign-in/recovery/task route and return any exact composition defect; receive final artifact after approved model | TREK-10/11/16; old C12 receipts remain historical |

Source external-host checks passed with two genuine stored Runs and unchanged
database bytes, no absent-host autostart/files, accepted-result retrieval after
submitting client exit, and explicit worker/launcher shutdown. Evidence:
`.codex-tmp/pipeline-watcher-20261019/continuation/external-v2-verification.json`.
This source test uses a venv launcher and a separate worker; its immediate job
flags were 0x3000, while r2's installed private worker had 0x2800. Neither is a
substitute for another route's facts. The first verifier wrongly equated launcher
and worker PIDs; its finally block stopped that handler, and the corrected run
used a fresh isolated root. See `continuation/verification-correction.txt`.
