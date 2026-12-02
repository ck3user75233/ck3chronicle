# Windows startup implementation — L&D, 2026-10-19

## Fresh-machine distribution r2 — 11 November 2026

Owner requested the complete ZIP and actual shipping instructions for a fresh
machine. Current artifact: `.ck3chronicle/retained-releases/windows-v74-20261111-r2/ck3chronicle-v74-win-x64-r2.zip`; 21,542,435 bytes;
SHA-256 `d573147cbbfbeb031d65a0c499502e6c58ab98df5660085d1c4825892245db2f`. Manual `manual-20261111-v74-r2` adds a plain-text
START-HERE guide covering fresh installation, setup, startup and first report.
The package contains 1,611 payloads and 28 manual inputs; no settings, databases
or test evidence. Application, launchers, runtime, tools, models and notices are
byte-identical to the received r1 payload, so its genuine runtime evidence carries
forward. Archive/member/link checks and shipped Verify/setup-help/report-help pass.

This revision changes documentation only. The Owner will install r2 on a fresh
machine; TREK-16 receives those actual observations. Use its included START-HERE.txt
and normal Startup.cmd controls there, not the prior machine-specific test helper.
No fresh-machine success or automatic-start observation is claimed in advance.
Earlier r1 artifacts, hashes and evidence remain preserved below.


## v74 Windows package delivered and locally received — 11 November 2026

L&D TREK-10/11 completes the final folder-local Windows package and manual:
ZIP SHA-256 `e8f8610270454b3a50984c3f04412032ba6ac58758c9e89c0752174437971104`,
21,529,931 bytes, 1,610 payloads; manual `manual-20261111-v74-r1` with 27 inputs.
The exact Pipeline CMT-425 wheel is unchanged. Setup-mode GUI/text selection,
CMT-393 supported-launcher status recovery and CMT-421 report documentation are
integrated. Installed genuine reports reconcile 8,854 records / 110,406
occurrences / 12 present-NULL PARAMs / four native emissions; complete file/mod
inventories and the 12/44,199 syntax witness pass. Setup/repeat preserves config
and database bytes. Direct normal wrappers pass stop/restart, surviving services
and all exits 0. Payload/manual/logging checks pass; test workers are stopped.

Package delivery/receiving: TREK-10 CMT-433/434; manual: TREK-11 CMT-436/437.
TREK-10/11 producer scope is completed. TREK-16 CMT-439 remains in progress for
actual Setup choices and managed CLI/Scheduler outcomes, console/Codex closure, natural
sign-in, complete early-playset/exit-to-Run/report and clean-machine observation
or explicit Owner disposition. Sandbox Scheduler root still fails 0x80070003;
direct wrappers do not establish those observations. The exact ordinary-user
environment and procedure are prepared, with no tasks/workers started for it.
Owner was asked to execute the existing scheduled route. No production change,
activation, publication, synthetic/fault testing or final Owner acceptance.

[Current startup integration and observation limits](LD_V74_PACKAGE_HANDOFF.md).
Earlier dated waiting/next-actor entries below remain history where superseded.


## Current delivery: C13-r3

Use [C13-r3 ZIP](../../.codex-tmp/ld-startup-20261019/r3/build/ck3chronicle-c13-r3.zip),
20,931,560 bytes, SHA-256
`d742ab13a31bed234eed24523938688f1d261d862e7ba8b3881fe9b947ad2012`.
Its 1,516-file manifest is
`8fd7db610c396f7c7a825c45963f8309d251c1d8654f50c6b3cb0baa46bfba8d`;
full manual `manual-20261019-r6-r3` has 19 inputs, manifest
`eb991207e9e523c515d1f62f03e7c5b66999f66180fc44935dfb1b2da7f1656a`.
[Final checks](../../.codex-tmp/ld-startup-20261019/r3/final-checks.json)
authenticate all payloads, 626 source/wheel/installed correspondences, 19 current
manual inputs and 168 links. Final XML parses through actual Windows COM with
all required settings and resolved SID correct (`r3/com-definitions.json`).
A second build from the same pinned plan produced the identical ZIP. Delivery
comments are TREK-10 **CMT-270** and TREK-11 **CMT-271**; separate bounded local
TREK-16 receipts on those records are **CMT-272/273**. Same chat authored and
received; no independent-review claim. All three continuation records stay open.

This supersedes intermediate C13-r2 CMT-267/268/269 only for a final L&D adapter
correction: cleanup of a partial registration now reports missing tasks as absent
with zero instances, disables existing entries, and removes only present, owned,
disabled, quiescent entries. Before this correction, missing entries prevented
cleanup. The correction is code-reviewed; actual partial registration/removal
remains unexercised under the same Scheduler restriction. All runtime, wrapper and
manual bytes remain identical to exercised C13-r1. R2's SID correction remains.
Prior archives/receipts are preserved, not silently replaced. The procedure/helper
now targets the prepared **C13-r3** ordinary-session installation; older C13-r2
references below are preserved delivery history, superseded by this paragraph.

Pipeline exact r3 technical receipt is **CMT-265**; named additional Watcher
usage/reference receipt is **CMT-266**. Missing public setup selection remains
the concrete **TREK-9 CMT-263** request. Final model and actual managed-route
acceptance are still open; no production operation is authorized by this delivery.

Owner issued the saved continuation in the L&D chat. TREK-10/11/16 are reopened
for this scope; C11/C12 delivery and receiving remain history. Consumed TREK-9
CMT-258/259/262, TREK-18 CMT-256/257/260/261 and earlier CMT-241/243–247.
The application input is combined intermediate r3, SHA-256
`b90657074fec7f487a138000eaf55b3a454e3c65ae601abbb57dcd14a873b7f6`, from
`.codex-tmp/pipeline-watcher-20261019/application-r3/ck3chronicle-0.0.3-py3-none-any.whl`.
It carries the existing approved model `2b12932103f3a3111a4e1880`; the reviewed
TREK-17 input is still a final-wheel dependency. No production authorization is
inferred from the separate local-cutover entry in CURRENT_HANDOFF.

## Concrete Windows composition

Three independently registered Task Scheduler actions are necessary: a shared
handler must survive Watcher exit, and the observer must survive both targets to
record their exits. A single sequential task or Watcher-owned child tree cannot
supply those lifetimes. Separate actions are an explicit L&D design choice,
not a Pipeline requirement for a second writer. Pipe/lease admission stays with
the application. No service, breakaway flag, custom job or second handler is added.

| Action | Exact installed child command | Lifetime and readiness |
| --- | --- | --- |
| Observer | `runtime/python.exe -I -B -X utf8 -m ck3chronicle.cli --config ABSOLUTE watch-observe` | Start first on explicit Start; stays alive after target exits; no restart/ingestion authority. |
| Shared handler | Same prefix, `handler-serve` | Own Scheduler action, sole database writer; matching ready identity required before Watcher. |
| Watcher | Same prefix, `watch` | Waits up to 45 seconds each for handler and observer; then synchronous observation. |

Each task invokes private `pythonw.exe -I -B -X utf8 ABSOLUTE/startup.py --config
ABSOLUTE action COMPONENT`. Wrapper stays alive until its actual child exits,
captures stdout/stderr in bounded chunks using runtime_logging's event/rotation
APIs, records its own process identity and preserves the child exit code. The
handler/observer are not children of the Watcher action. CMT-263 sends this
implementable answer to Pipeline; CMT-264 sends observer requirements to Watcher.
Actual Scheduler/job isolation is an observation obligation, not established by
the design or hidden console flag.

All tasks use current-user SID, InteractiveToken, LeastPrivilege, exact installed
paths and working directory. Names hash SID plus canonical runtime root, preventing
a second config/install silently creating another set for the same user/runtime.
Ownership URI and principal are checked before every task mutation. No credentials,
SYSTEM, elevation, saved global policy or pre-sign-in behavior. Task registration
is visible, with a ten-second logon delay. Explicit Start orders observer, handler,
Watcher; simultaneous logon actions use readiness checks. No catch-up or wake timer.

Settings: ExecutionTimeLimit PT0S; battery start/continued operation allowed;
RunOnlyIfIdle and RunOnlyIfNetworkAvailable false; IgnoreNew; AllowHardTerminate
false. Existing application leases remain. Windows Scheduler alone retries failed
actions twice, at one-minute intervals. Invalid configuration/access detected by
the wrapper sets durable inhibit; child exit 2 also disables its task. Other
nonzero child exits are preserved for bounded Scheduler recovery. A suppressed
queued invocation returns without launching and preserves the previous action
record. No observer restart loop or hang termination is introduced.

These choices follow Microsoft's [settings schema](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-settings-tasktype-element),
[restart contract](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-restartonfailure-settingstype-element)
and [logon trigger](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-logontrigger-triggergroup-element).
They do not diagnose the October 13 outage. The Scheduler cannot filter failures
by exit code; durable inhibit is therefore necessary in addition to its retry policy.

## Controls, maintenance and partial operations

Owning source: packaging/windows/startup.py, scheduler.ps1, launcher.py, Setup.ps1,
setup_gui_backend.py and build.py. New Startup.cmd is generated by the recipe.
This revision exposed registration and operational controls on Setup completion.
The [25 November Owner decision](STARTUP_REQUIREMENTS_20261125.md) supersedes
that layout for current implementation and acceptance.
The [user procedure](../user/WINDOWS_STARTUP.md) describes exact semantics.

Stop inhibits Watcher and disables its task before signalling the actual bound
instance. It stays stopped until explicit Start, including across sign-ins.
Enable/disable only edit future logon triggers; they do not start/stop current
workers or undo a stop. Status returns Scheduler plus actual component observations
and action records separately. All configuration binding and actual worker status
come from delivered component interfaces. No PID-only kill or fabricated health.

Maintenance inhibits/disables all three actions, stops Watcher then handler,
allows observer exit collection, stops observer and verifies wrapper and task
quiescence. Partial timeout/denial remains incomplete. Updates require completed
maintenance, inactive owned tasks and quiescent real workers. Removal preserves
settings/data and archives registration state. Moving requires old registration
removal, deliberate saved-path update and new explicit registration; there is no
automatic data migration. Existing C12 layout, Open Logs and old archives remain.

Task mutations are not claimed transactional. The saved plan precedes registration;
failures preserve it and any registered subset for status inspection. Do not
blindly replay registration or delete state. Exact definitions are prepared even
when the host cannot register. Task Scheduler End is never used by these controls.

## Specific producer requirement

TREK-9 **CMT-263** requests an owning public setup input/CLI option to select
`handler.launch_mode=external`, preserve it on repeat setup and deliver an exact
replacement wheel. R3 reads external mode, but setup.prepare/apply_setup has no
such input. L&D does not add a competing TOML writer or patch installed application
files. Registration correctly refuses on-demand mode. Explicit isolated external
configuration supports current integration; final seamless Setup receiving remains
open for that API. The intermediate manual discloses the manual configuration step.

## Host access and verification boundary

Actual execution identity is `LAPTOP-KTCGM1BT\codexsandboxoffline`, SID
`S-1-5-21-161855454-2107645135-2447276469-1005`. Task Scheduler service is Running.
COM Schedule.Service connects but GetFolder("\\") fails with HRESULT 0x80070003;
`schtasks.exe /Query /FO LIST` also exits 1, "The system cannot find the path
specified." This is the actual host failure, not a claimed access-denied code.
No registered managed launch or sign-in lifetime pass follows from these probes.
No fallback privilege, service or breakaway was attempted.

Delivery pins, final installed observations and exact remaining procedure are
recorded below. Fault/hang/dump triggers, deliberate task/job
termination, active-play stop, new CK3 lifecycle, sleep/resume, battery transition,
sign-out and clean-machine behavior remain distinct unperformed cases unless
explicitly recorded. Pipeline's own independent ordinary-console proof stays on
TREK-9; L&D's actual scheduled route stays on TREK-16.

## Delivered intermediate C13-r2 / manual r6

[ZIP](../../.codex-tmp/ld-startup-20261019/r2/build/ck3chronicle-c13-r2.zip):
20,931,556 bytes, SHA-256
`80e0fcd37aa0501e108dcac5b1179e7ce85e1025d966f30377e4160c020d8382`.
Manifest `8f3812e6b1f60fe96776641cd213df2372854f11b86e408d3bec9f116c84cbe8`
authenticates 1,516 payloads. A second build from the same pinned plan produced
the identical ZIP. Runtime/tools/notices are reused offline, not redownloaded.
[Full 19-input manual](../../.codex-tmp/ld-startup-20261019/r2/manual-edition.json)
`manual-20261019-r6-r2`, SHA-256
`42d1fde7a21e28842750b2802edb80800851f8990c768ec2ab85c7131cb471a5`.
All 168 local links/anchors pass. Current source equals every frozen manual input.

All 626 Pipeline source/wheel/installed correspondences authenticate; all 631
wheel entries including distribution metadata authenticate. C13-r1 was extracted
fresh into a directory with spaces and exercised below. C13-r2 differs in exactly
one shipped file, scheduler.ps1: actual Windows in-memory task parsing normalized
the supplied SID into `CodexSandboxOffline`, exposing L&D's original string
comparison bug. R2 resolves that account back to its SID before ownership checks.
The real normalization/translation check passes. No component/wrapper/manual byte
changed, so the stated ordinary runtime evidence is reused by exact correspondence.
R1, its reproducible archive, initial registration failure and all evidence remain.

| Requirement | Actual evidence | Remaining limit / next actor |
| --- | --- | --- |
| Task definitions/settings | Windows Schedule.Service.NewTask parsed all three XML documents; returned PT0S, battery flags false, idle/network false, IgnoreNew=2, interactive logon=3, least privilege=0, retries=2/PT1M, hard terminate false and exact executable/arguments. | In-memory definitions, not registered tasks. L&D/TREK-16 needs ordinary-session registration and exported settings. |
| Actual registration attempt | Installed `startup.py register --sign-in` failed HRESULT -2147024893 / 0x80070003 at root task-folder access. Plan/inhibit state and status error retained. No task was created by that attempt. | Cannot run scheduled controls on this tool account. No elevation or retry bypass. |
| Installed identity and progress | Private runtime workers: observer 53360, handler 14392, Watcher 54296; config/fault paths in disposable installation, real Watcher polls advance. All session 1/job 0x2800, ancestor handles unavailable. | Dated process identities only. Shared developer job, not independent managed lifetime. |
| Synchronous wrappers / normal stop | Actual observer/handler/Watcher commands hosted by shipped wrappers; all wrapper and target exits 0. Watcher expected-instance stop acknowledges and confirms exit. | Wrapper plan explicitly marked unregistered, separate config/runtime; not a simulated Scheduler pass. Nonzero/fault recovery unexercised. |
| Shared handler / observer | Same handler and observer survive Watcher exit. A submitting client exits; a second client receives two genuine stored Runs. Observer records both target exits with actual identities/times/exit 0, then stops normally. | Ordinary target exits, not task/job/console destruction. Pipeline's separate console proof remains. |
| Data preservation | Genuine source and both isolated DB copies retain SHA-256 b9fb795d488d2245d21c1c6b6ed2e9ae4f93acc1a59d38f04b35dbe303f0019d. Ingestion/retention disabled. | No new lifecycle/capture/processing acceptance, fabricated histories or production access. |
| Bundle/manual/Open Logs | Final archive inventory, 626 source correspondences, 19 document inputs, 168 local links, private command/help/Verify/Open Logs --no-open pass. Python/PowerShell syntax and logging-owner check pass. | New GUI clicks/Explorer and clean-machine behavior unobserved. Same chat authors and receives; not independent review. |
| Recovery and controls | Implemented inhibit, task disable before stop, trigger-only enable/disable, bounded Scheduler retry, maintenance/update/removal, identity guards and partial-state preservation. | Scheduler unavailable: actual start/sign-in/stop/recovery suppression/update/removal not passed. Fault injection needs separate authority. |

Exact evidence: `.codex-tmp/ld-startup-20261019/r1/receiving/` includes
verification.json, commands.json, raw stdout/stderr, registration-attempt-state,
task-definitions and com-definition-check.json. R2 final-checks.json records
correspondence, hashes and independent static/smoke checks; build and reproduction
receipts match. scheduler-identity-receiving.json records the actual SID fix.
All disposable workers and wrappers stopped normally. The Computer Use skill was
read; its required node_repl tool is not exposed, so it cannot supply another
desktop launch route here. No helper protocol or alternative UI bypass was used.

## Exact continuation and acceptance matrix

1. **Pipeline/TREK-9:** implement CMT-263's public setup selection for external
   hosting and deliver a new exact wheel. L&D then wires that confirmed input into
   setup, builds a fresh candidate and receipts the revision; no installed patch.
2. **L&D/TREK-16, ordinary user session:** run the single
   [bounded procedure](../../.codex-tmp/ld-startup-20261019/OBSERVE_MANAGED_ROUTE.md)
   using [its helper](../../.codex-tmp/ld-startup-20261019/Observe-Managed-Route.ps1).
   It targets only the prepared C13-r2 ordinary-session config/data. Generate
   definitions for the real current user, record Start/control/lifetime evidence,
   close initiating console and later Codex normally, verify the same workers and
   progress, then normal maintenance/removal. Observe sign-in at a natural session
   change; do not interrupt production CK3. No test task was registered by this chat.
3. **L&D/TREK-10/11:** receive actual Scheduler results, repair owning defects,
   exercise update/GUI journeys and incorporate the new Pipeline wheel. No generic
   transfer of convergence responsibility; the exact next L&D inputs are above.
4. **Learner/TREK-17 → Pipeline/TREK-9:** reviewed CK3 1.20 release remains absent
   at latest CMT-238. No experiment is selected. Final combined model acceptance
   waits for its actual final wheel, then L&D rebuild/receipt.
5. **Final TREK-16:** new genuine CK3 start/exit/capture/processing, active-play
   stop, final sign-in/session/job evidence, actual update/removal, GUI/Open Logs
   and clean-machine evidence remain open. Sleep/resume, battery transitions,
   sign-out and controlled fault/recovery are unperformed, not inferred passes.
   Preserve C11 external evidence and exit-255 uncertainty: required original watch
   and logging journals have not been supplied; no root cause can be assigned.

Source, prepared tasks, intermediate ZIP/manual and bounded ordinary verification
are delivered. Final seamless setup and managed-route/combined-model acceptance
remain open on TREK-10/11/16. No Owner acceptance, production operation, retained
artifact replacement, dependency campaign or Git publication occurred.
