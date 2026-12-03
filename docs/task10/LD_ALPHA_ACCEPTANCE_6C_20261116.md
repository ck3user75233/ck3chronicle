# Action 6c acceptance and issue register

Started 16 November 2026 under existing **TREK-16**, at the Owner's request.
Launch & Distribution consolidates this register for subsequent review with
Advisory. Component repair ownership remains separate. Final release acceptance
belongs to the Owner. Storage cleanup is unrelated.

## r10.02 public packaging — 4 December 2026

[Public ZIP](../../.ck3chronicle/wip/ld-r10.02/dist/ck3c-v74-r10.02.zip)
SHA-256 `29121566427db8951e5bd15d917ec0dc51d0aaa2e39260d3964fce3c0d1cfbc3`.
The [finished-archive verification](../../.ck3chronicle/wip/ld-r10.02/public-verification.json)
records zero case-insensitive private-name matches across all 716 member names
and decompressed contents in ASCII/UTF-8 and UTF-16 LE/BE. Clean-extraction
Verify.cmd exited 0 and printed `Verified 715 files: ck3c-v74-r10.02`.

Compared with the 2 December ZIP, five public guide files and the manifest
changed. The only file removed was CPython's email-library maintainer design
note. The earlier manifest pointed to a private handoff. The archive did not
contain the handoff or team prompts. The remaining outer documents serve users,
integrators or license obligations, including the public roadmap and Python
interface guide. The wheel SHA-256 is
`182fcde3b811701392ff55f019b961de8fdac04e779e7d07f80040d13225e08a`.
All 178 installed wheel members and all executable payloads match r10.01.

Pipeline CMT-693 verified GitHub source checkpoint `8dce5c42dbda6ae88ab700d0a546894afd627b84`.
The packaging recipe, guides and this delivery are working-tree changes beyond
that checkpoint. L&D owns packaging and manual receiving. Pipeline owns the
subsequent source checkpoint, including a clean-checkout comparison when cut.

## r10.01 agent reporting hotfix — 30 November 2026

**Current guide edition (2 December).** [Updated ZIP](../../.ck3chronicle/wip/ld-r10.01-guide2/dist/ck3c-v74-r10.01.zip), SHA-256 `c919e7144d4d168557103fc38b2991666eb1cae2980b2295d23cf86a0cd13290`. Extracted Verify passed 716 files. See the [local agent guide](../user/AGENT_REPORTING.md).

**Earlier edition (30 November).** `ck3c-v74-r10.01.zip`, SHA-256
`9305bec76312395248048207d7120f5a90ab9a70d43249e0401e2f6ee5af4850`.
Pipeline wheel CMT-683 received on TREK-9 CMT-688. v74 and Learner match r10.

**Observed on the laptop:** all 715 archive/extracted payload hashes matched.
Verify.cmd passed before and after running the packaged reports. The PowerShell
block in the extracted stored-reporting guide matched START-HERE.txt. With only
the launcher location substituted, both commands exited 0 using the default
reporting pipe against a copy of genuine history. Single selected
`20261110-RG18N5`; window selected `20261110-G2Z7O9`, `20261110-QXFZGF`
and `20261110-RG18N5`. Both report ZIPs passed integrity checks. Source and
copy retained their original database hash. Receipts: `.ck3chronicle/wip/ld-r10.01/manual-check/verification.json`.

**Current workstation scope, 2 December 2026.** The owner confirmed that agents use their user's Windows credentials with access limited by their sandbox. Test reports against the user-started handler and after enabled login. A separate Windows account or logon is outside acceptance. The laptop observations above retain their original scope.

### Workstation test for this ZIP

1. As the handler owner, compare the ZIP's SHA-256 with the current guide edition,
   extract it to its permanent folder and run `Verify.cmd` there. Use the file count and label for the exact ZIP being tested.
2. Test fresh settings and previously saved settings. For active managed
   settings, first run `.\Startup.cmd maintenance` from the registered
   installation and wait for success. In r10.01 `Setup.cmd`, confirm the
   intended paths and history, enable startup at login, save and choose
   **Launch now**. Use the same `--config` throughout for custom settings.
   Allow a genuine CK3 Run to finish processing if the history is empty.
3. In the local workstation agent's PowerShell, run `whoami /user`.
   From a writable folder, run the first PowerShell block in the extracted
   `docs/user/STORED_REPORTING.md` with the actual launcher path. Open both
   `report.html` files. If available, also select `20261129-3AFLMM` by ID.
   Use the guide's one-time named-account command only if the agent needs
   that grant, and record which setup route worked.
4. Sign out and back in with startup enabled. Repeat the agent reports
   without rerunning Setup or manually starting the handler. For each test,
   record the agent identity, reporting endpoint, exact commands, exits,
   selected IDs and readable outputs on TREK-16. Capture owner-side
   `.\Startup.cmd status` and worker progress before and after the reports.
   The [technical handoff](PIPELINE_R10_01_REPORTING_HANDOFF.md) includes
   the reporting-endpoint inspection command.

## Workstation handoff — 29 November 2026

**r10 reporting hotfix (proposed bundle label r10.01).** The owner wants ordinary local agent
reporting available by default, through Setup or agent self-service. If
Windows requires owner action, ship a documented, persistent one-time setup
command. The [Pipeline hotfix request](PIPELINE_REPORTING_ACCESS_CLI_PROMPT.md)
specifies the delivery and extracted-package check. B03 remains open until
the agent generates real reports from its own session. The SID-edit procedure
in the guides applies to r10.

**Historical agent route reconciled.** Run `20261119-GE8HGO` has a saved
handler observation with access `reporting`, state `ready`, and instance
`31fc9fe7e9f945e59bb44afe1dfebb71`. The r4e external-handler configuration
includes the laptop agent SID ending in 1005. The workstation agent reported
its SID ending in 1006 and no reporting SID list in r10. The next verification
is an agent-generated report for Run `20261129-3AFLMM` via an explicitly
authorized reporting endpoint on that workstation. B03 remains open.

**B03 agent reporting remains blocked on the other workstation.** Acceptance
requires the agent to generate the stored report from its own session. The
agent reports readable database files and a Windows pipe access denial in
external mode. Control and reporting endpoint authorization must be checked
against the actual client identity and active handler configuration. Nathan's
supplied r10 PowerShell transcript shows `report-single latest --handler-access control`
selected Run `20261129-3AFLMM` and returned report, supplement, review appendix
and ZIP paths under `data/runtime/reports/single-run-latest-20261129T173007352141Z`.
The files were not independently inspected here. The agent's separate WinError 5
still needs its failing command, execution identity, timestamp and full error.

**Enabled-login observation received 30 November.** The supplied before/after
status files for Nathan's r10 installation show three enabled, idle tasks and
absent workers at 20:28 on 29 November. All three tasks ran at 20:29:48.
At 20:31 each had one instance, the handler answered on control as ready,
the observer had completed 87 iterations and the watcher had polled 165 times.
Enabled startup passes for the reported login test. The snapshots contain no
Windows login event or report invocation. The reported report pipe denial and
disabled-login observation remain open. Evidence is under
`.ck3chronicle/wip/ld-setup-r10/other-workstation-enabled/`.

**Ready for actual Windows login testing.** Transfer
`ck3c-v74-r10.zip`, SHA-256
`ff75fb2b9f6cdfbde0de655d70300c376d3edd3a94e9e13e6c936a4e4a293474`.
The r10 ZIP passed archive integrity and extracted Verify (715 payloads).
The six changed payloads relative to r9 are guides and release notes.

**Completed locally on r9.** Normal-account receipt
`check-20261129-113200-bedb14` passed all four checkbox/completion cases,
saved-preference readback, CLI start/status/stop, toggles, progress, maintenance
and removal of the test registrations. Finish left all three idle. Launch
started all three with either preference. These executable payloads match r10.

**At handoff.** Record enabled and disabled behavior across actual Windows
logins using the bundled Windows startup guide. B03 separate-account reporting
remains a distinct observation. Existing r8 results retain their original scope.

## Windows Setup r9 — 29 November 2026

Candidate `ck3c-v74-r9.zip` has SHA-256
`cc29dbf7c959538e071654e784ae06afd21214dbcbb3b5d3b77dcc0c3f9df64d`.
Archive, extracted installation, input plan and verification receipts are under
`.ck3chronicle/wip/ld-setup-r9/`. CMT-666 supplies the enable/disable copy.

| Completed on extracted r9 | Outstanding observations |
| --- | --- |
| All 715 ZIP members listed in the manifest matched their extracted hashes. Verify.cmd passed. Runtime, wheel, model, Learner and tools are byte-identical to r8. | New Setup acceptance requires the ordinary-account four-case matrix. |
| Installed Windows Forms controls loaded, validated the real CK3 paths, selected a model and reached Review. Bundled config adapter saved an isolated external-handler configuration. | Save checked and unchecked, choose each completion action, confirm worker outcomes and read the preference on reopen. |
| Literal Startup.cmd prepared all three task definitions with enabled and disabled login triggers and reported unregistered status on the isolated config. | Check registered CLI start/status/stop/enable/disable against the saved config and correlate both login cases with Windows session evidence. |

The durable normal-account matrix helper is `Test-Installed.ps1` in the r9
evidence directory. Results from r8 below remain attributed to that artifact.
Local registered-flow acceptance is pending. B03 separate-account reporting
remains independent.

### Actual login checks on the other workstation

1. Verify the ZIP hash with Get-FileHash. Extract into a fresh permanent folder.
   In the folder containing Setup.cmd run Verify.cmd and retain its output.
   Use the intended ordinary Windows account throughout.
2. Run Setup.cmd. Check **Start automatically when you log into Windows**,
   save and choose **Finish without launching**. Save Startup.cmd status output
   as the enabled-before snapshot. After the next Windows login, allow the
   ten-second trigger delay and component startup, then take an enabled-after
   snapshot before issuing any start command. Look for three new task run times,
   a ready handler, running watcher and observer, and advancing progress on a
   second status read.
3. Run Startup.cmd maintenance and confirm completion. Reopen Setup.cmd on the
   same configuration, clear the checkbox, save and choose **Finish without
   launching**. Take a disabled-before snapshot. After the next login take a
   disabled-after snapshot. Check that task last-run times stayed unchanged,
   task instances are zero and all three workers are absent or confirmed exited.
   Run Startup.cmd start and capture status again. All three should be healthy
   with the preference still disabled.

For each snapshot run `whoami /user`, `Get-Date -Format o`, and
`.\Startup.cmd status`. Save the full outputs and exits outside the extracted
folder. Retain the login time (local session event 21), ZIP hash, selected
settings path and each Setup choice. On failure also keep the actual command
error and the setup, watcher and handler journals.

## Previous r8 decision — 25 November 2026

**Hold for local acceptance.** The natural CK3 start, exit, protected capture,
ingestion and owner-account reports passed on the exact r8 package. Following
the reset, normal-account baseline `normal-check-20261124-205321-eaca9d3d`
recorded the handler ready and observer and Watcher running.
`normal-check-20261124-205558-167c03c4` produced both single and window reports
through owner control. Both selected only `20261124-JMYMK7`, passed stored-state
verification and exited 0. The helper verified all 715 payload files.

| Issue | Local disposition |
| --- | --- |
| B01 | Pass for registration feedback and supported registered controls. |
| B02 | Six-button visibility criterion withdrawn by the Owner. Setup navigation, save and Finish passed on r8. Verify persistence of the login choice and the independent launch-now/finish outcomes on the corrected build. |
| B03 | Partial. Owner-account same-Run reports passed. Authorized separate-account reporting on r8 remains unverified. |
| B04 | Pass for repaired Verify behavior and exact payload integrity. |
| B05 | Pass for normal-account registration, start/status/stop, enable/disable, readiness and maintenance. Natural sign-in remains a separate observation. |
| G01 | Pass for publish, republish and genuine matching from exact r8. |

Launch-console and Codex closure passed. Normal-account status in
`normal-check-20261125-013705-1251084f` matched all three instance IDs, PIDs
and process creation times against the 20:53 baseline. Each task had one
instance. Handler ready, observer iterations 8 → 2,168, Watcher polls 7 → 4,230.
At 09:26 HKT, normal-account receipt `normal-check-20261125-092607-0dd3baeb`
confirmed sign-in startup enabled on bounded r8. Each enabled task had one
running instance and a logon trigger with a 10-second delay. Defer observation
to the owner's next routine Windows sign-in, including one following a reboot.
No dedicated sign-out or restart is requested.
Keep other-workstation testing on hold.

At 09:28 HKT, `normal-check-20261125-092835-76104c9c` confirmed the same
three healthy worker identities and unchanged Scheduler last-run times as
the 09:26 receipt. The latest local session logon for nateb was 24 November
at 19:24:56 HKT, before trigger enablement. A subsequent Windows sign-in
has yet to be observed.

The [Owner’s startup decision and verification matrix](STARTUP_REQUIREMENTS_20261125.md)
govern B01/B02/B05. The screenshot records what was visible on r8. All earlier
button, scrolling and screenshot instructions below are superseded historical
entries. Subsequent operational checks use the CLI.

## Earlier local managed observations

**24 November, post-reset check (HKT).** The watcher journal records completed
ingestion for `20261124-JMYMK7` at 19:22:00, before the Windows boot event at
19:24:35. The capture metadata and per-Run review directory survived the reset.
Normal-account report receipt `normal-check-20261124-193138-688bf9f7` shows
the external handler absent at the first report request (WinError 2); the
request was never submitted. Window reporting was not reached. Resume managed
startup and report from this existing Run. Local readiness remains on hold.

**24 November, natural CK3 run passed on exact r8.** The watcher observed
PID 44444 start at 13:54:25 HKT and exit normally at 16:34:58 HKT. Capture
`20261124T083458.452077Z-o4QWJJ-A` protected a 6,608,292-byte error.log
and early-session playset evidence. The handler accepted request
`f9ddae509ec94dc3a966ad27a7a3a523` and the watcher journal recorded
`ingestion_completed` for Run `20261124-JMYMK7`. Same-Run owner reporting
awaits the normal-account Report-R8-Session.cmd. Separate-account reporting,
natural sign-in, Codex closure and B02 GUI visibility remain open.

**24 November 13:54 HKT.** Recovery passed in the normal account.
`normal-check-20261124-135319-a2e937db` verified all 715 r8 payload files
and one task instance per component. Handler ready, observer running
(21 iterations), Watcher observing (18 polls, zero captures, no CK3 process).
CK3 was absent at preflight. The Watcher's previous processing outcome for
`20261123-B7T9CO` was `NOT_COMPLETED`. This baseline precedes the new
natural CK3 run and its report.

**24 November 10:45 HKT.** Normal-account receipt
`normal-check-20261124-104525-6ae3bc45` found zero instances of all three
tasks, an absent handler and unreadable observer and Watcher records. Windows
System events 12, 41 and 6008 at 20:10 HKT on 23 November establish an
unexpected restart between the two observations. Sign-in startup was disabled.
Codex closure remains unverified. The local session helper now allows shipped
lease-checked recovery from this idle state with enabled task registrations
as well, subject to the existing normal-account preflight. Package unchanged.
Next start a fresh session for the natural CK3 lifecycle and report.

**23 November 17:51 HKT.** Normal-account recovery passed from the bounded
r8 installation. In `ld-r8-local/normal-check-20261123-175054-d41c78ec`,
identity, before-maintenance, preflight, start and session-baseline all exited
0. The baseline recorded the three managed components running with sign-in
disabled. Use this baseline for the pending Codex close/reopen comparison.
The earlier console-closure pass stands. Local readiness remains on hold.

**23 November 17:13 HKT.** Normal-account capture
`normal-check-20261123-171236-bf4493a3` found three disabled tasks with zero
instances, handler absent, and Watcher/observer status unavailable. Both state
files contained only zero bytes (2,194 and 6,214 bytes respectively).
The 21 November 08:37 restart attempt failed during the helper's preliminary
maintenance. The shipped start operation owns lease-checked preservation of
these records. The local session helper now takes that route after preflight
when all three registrations are idle and disabled in maintenance, the handler
is absent and both worker observations are unavailable. Recovery awaits actual
normal-account execution. The reported system crash interrupted the Codex
closure observation. Its cause is unknown.

**08:34 HKT fresh baseline received:**
`ld-r8-local/normal-check-20261121-083347-01b60eb8` start-session completes
exit0 following supported maintenance and restart. Handler ready; observer and
Watcher running. New instances are respectively
`30365a36ead14bbbbc82e918baa0534c`, `ff957c46a7d64b5fa3f3a361203601e3`,
`bf0cce0b5b1c4d05985d3b469a56ac5d`. Observer iterations8, Watcher polls7.
CK3 was absent at preflight; all715 payloads match. Workers remain running and
`session-baseline.json` points to this new observation. Next close/reopen Codex,
then capture status without restart; Codex survival is not yet established.

**08:28 HKT post-power-cycle status received:** Owner reports a system power
cycle interrupted the planned Codex-closure observation. Normal-account
`ld-r8-local/normal-check-20261121-082854-4f6ea604` status exits 0: handler absent,
Watcher/observer stale with their previous instance records, all three Scheduler
tasks zero instances, sign-in preference false. Retained worker `running` fields
are historical records, not live health. Saved `maintenance_complete: true` also
predates this interruption and does not establish a graceful power-cycle stop.
No restart was expected from disabled sign-in triggers. Do not infer termination
cause or graceful shutdown from Scheduler last-result zero. Previous bounded
managed-control and console-survival passes remain valid; Codex closure and
natural sign-in remain unverified. Next single user step is the existing
`Start-R8-Session.cmd`, which performs supported r8 maintenance/status before
restart and saves a new baseline. No need to repeat Setup or registration.

**02:17 HKT console-closure survival received:**
`ld-r8-local/normal-check-20261121-021750-ac974f67` completes status capture
with exit 0. All three component instances, PIDs and process creation identities
match the 02:06 baseline after the Owner's reported launch-console closure.
Handler remains ready; Watcher polls advance **17 → 1,068**, observer iterations
**19 → 566**. All three Scheduler tasks have one running instance. Watcher still
observes the already-running CK3 PID 48824; captures remain zero at this snapshot.
`console-survival-receipt.json` binds both observations. Console closure passes
within these conditions; Codex closure, natural sign-in and Run/report do not
follow from it. Next one user action is to close Codex, reopen this chat and
report return, leaving CK3 and the managed workers running. Then use the same
normal-account `Check-R8-Status.cmd` to capture fresh public identity/progress
evidence. No restart, re-registration or maintenance should occur between those
observations. B01/B05 managed results and B04/G01 pass remain; B02 GUI control
visibility and B03 target-account report remain open. Overall readiness incomplete.

**02:05–02:06 HKT corrected session start received:**
`ld-r8-local/normal-check-20261121-020529-fcc099d5` completes with exit 0.
Supported prestart maintenance, stopped-state check, start and baseline status
all pass under the normal account while CK3 PID 48824 is already running.
Observer instance `cfa0708ee4fc4cbf88e5c97506f1df01` is running, handler
`c0634e25fba14853b28cddd01bbd437a` ready, and Watcher
`d983e86caea74d51b36fca9b1ee67eed` running and observing that actual CK3 process.
Baseline progress: observer 19 iterations, Watcher 17 polls. All 715 payloads
match. Workers intentionally remain running; no sign-in preference change.
Owner reported completion after being directed to close the launch console.
Next `Check-R8-Status.cmd` captures public normal-account status without starting
or stopping workers, for identity/progress comparison after closure. Baseline
alone does not prove survival. CK3's original start was not observed by this
Watcher; no complete natural lifecycle or stored report is claimed yet.

**Owner correction after the 01:59 preflight:** CK3 running is not a reason to
block worker startup/console testing. The previous close-game instruction below
is withdrawn. It came from L&D's test helper, not a product restriction. The
helper now records CK3 process presence as a lifecycle evidence limit and permits
startup. Owner directed stopping existing workers and proceeding: the same
`Start-R8-Session.cmd` now records r8 status, performs supported r8 maintenance,
confirms quiescence, checks for other conflicting workers, then starts the existing
r8 registrations and records readiness. CK3 and other installations are untouched.
Normal-account execution remains necessary; no new stop/start outcome is claimed
until its actual receipts arrive. Earlier passing managed evidence is preserved.

**01:59 HKT session-start attempt:**
`ld-r8-local/normal-check-20261121-015952-e2167f82` stopped at preflight because
CK3 was running (observed PID 48824). No relevant workers or unknown Python
processes were found; all three r8 tasks remained disabled with zero instances.
No start command ran and no session baseline was created. This is not a startup
failure or console-survival result. Next user step is to save any game progress
and exit CK3 normally; then receive confirmation before issuing startup again.

Received `ld-r8-local/normal-check-20261121-014745-95678ae4` through the
normal-account repaired helper. `ld-r8-local/managed-receipt.json` independently
checks actual register/start/enable/disable/stop inner and outer exits 0,
component readiness, advancing Watcher polls **7 → 21** and observer iterations
**8 → 15**, and the same ready handler instance after Watcher stop. Maintenance
completed; all three task instances are zero, tasks disabled, last results zero,
and wrapper receipts exited 0. Handler is absent; retained Watcher/observer
records say stopped. Their stale observations reflect exited recorded processes,
not running failures. Sign-in preference is false. All 715 payload hashes match.

| Issue | Current disposition |
| --- | --- |
| B01 | Unregistered feedback and actual registered supported controls pass on r8. GUI control visibility remains separately under B02. |
| B02 | Actual GUI navigation, save and Finish pass; concise backend action summaries pass. Owner cannot see startup buttons; rendered control availability remains unresolved. Command success does not close that observation. |
| B03 | Operating instructions/component evidence retained; target-account same-Run reporting remains outstanding. |
| B04 | Reproduced Verify mechanism fixed; all 715 r8 payloads remain intact after actual managed use. Remote original extra-file inventory remains unknown. |
| B05 | Normal-account registration, Scheduler controls and maintenance pass on exact r8. Earlier sandbox root denial is distinct from worker health. |
| G01 | Exact-r8 publish/republish and genuine matching pass retained. |

Readiness: bounded local managed controls pass; overall local/release readiness
remains incomplete for GUI control visibility, natural sign-in, console/Codex
closure, and natural CK3 Run/same-Run report. Next single action is
`ld-r8-local/Start-R8-Session.cmd` under the normal account. It rechecks preflight,
starts the existing r8 registrations without changing sign-in preference, saves
component identities/readiness to `session-baseline.json`, then leaves workers
running when its console closes. It does not re-register or alter another install.
After receipt, collect an owner-account status and compare identities/progress
before proceeding to the natural CK3 observation. Supported maintenance remains
available through `Run-R8.ps1 -Phase maintenance`. No other-workstation test.

## r8 normal-account continuation prepared — 20 November 2026

**21 November 01:46 HKT GUI completion received:**
`ld-r8-local/normal-check-20261121-010350-978f8b2f` records GUI exit 0 after
the Owner's actual page navigation/save/Finish. Post-GUI status exits 0 and
reports unregistered; Verify exits 0 for 715 files. The existing r8 database
was preserved by the GUI save. B02 setup navigation/save now has actual normal
account evidence; startup-control visibility remains unresolved as recorded
below. The next bounded normal-account action is `Run-R8-Managed-Check.cmd`,
which refreshes preflight and uses shipped controls for registration without
sign-in, start/status/progress, enable/disable, Watcher stop and handler survival,
then maintenance/final status. It saves each native result and leaves any partial
failure for inspection. No managed result is claimed before this run. This
command route does not substitute for the unresolved GUI control observation.

**21 November GUI observation:** Owner screenshots show pages 2, 3, 4 and
Setup complete with the intended r8 roots and Managed background. The application
journal records `setup_completed` at 01:41:40 HKT, preserving the existing r8
database. The Owner reports no Register startup control after scrolling was
suggested. Do not infer a requirement for a separate button or keep directing
clicks on an unseen control. Source declares the controls, but that alone does
not establish rendered availability or diagnose the cause. B02 control visibility
remains unresolved. Next close the completed wizard with Finish, receive the
helper's status/Verify outputs, then exercise the supported normal-account
startup command route with automatic capture. This does not pass GUI control
visibility by substitution. No r8 payload edit or package rebuild is made here.

**21:20–21:21 HKT initialization received:**
`ld-r8-local/normal-check-20261120-212052-91d7ef6d` passed normal identity and
preflight, then public setup applied successfully (exit 0), saving `external`
mode and new database `ck3chronicle-schema3-20261120T132054Z.sqlite3` solely
under r8's data/runtime. Actual GUI exited 130 with empty stdout/stderr.
Shipped Setup defines 130 as closing before GUI Apply; launcher accepts that
code as cancellation. The helper's original generic failure label is therefore
too broad, not evidence of a product crash or failed database initialization.
Raw receipts are preserved. The helper now records cancellation explicitly and
continues non-starting status/Verify capture; cancellation does not pass GUI
acceptance. Reopening uses the saved r8 database, without reinitializing it.
Next step remains opening the actual Setup window and leaving it open for
guided review. No registration/worker start occurred; B02 GUI and managed
acceptance remain incomplete. Existing r5 evidence and G01/B04 results persist.

**21:17 HKT preflight received:**
`ld-r8-local/normal-check-20261120-211742-6d5a935f` and linked bootstrap
`helper-launch-20261120-211741-f60f6c7e` both completed with exit 0.
The required normal-account SID passed; all 715 r8 payloads verified. Scheduler
enumeration succeeded and returned no CK3Chronicle tasks; process inspection
returned no relevant workers, CK3 or Python processes with unavailable command
lines. This clears this observed preflight, not future concurrency or managed
operation. No database/setup/GUI/startup action ran. Next single user step is
`ld-r8-local/Open-R8-Setup.cmd`: rechecks preflight, initializes only r8 through
public setup and opens the actual GUI. Leave that window open for guided review.
All six issue dispositions below retain their limits; B05 now additionally has
actual r8 normal-account Scheduler enumeration success. GUI/managed acceptance
and final readiness remain pending.

Owner resumed Action 6c with one-step-at-a-time normal-account execution. Refreshed
TREK-16 CMT-640, TREK-10 CMT-641/642 and TREK-9 CMT-639; no later comments were
present. The current r8 wheel/ZIP and G01 result below remain accepted evidence.

Prepared a separate authenticated extraction:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-r8-local\ck3c-v74-r8`.
ZIP SHA-256 is unchanged; all 715 extracted payloads match. The draft r8 config
reuses the accepted real CK3 paths/model and changes only this copy's data/runtime/
Learner roots, bundled ripgrep and handler mode to `external`. It intentionally
does not copy r5's database. The later normal-account public setup operation will
create r8's own database; no new setup acceptance requirement is imposed on r5.
`preparation.json` records the exact config delta and original config hash.

The repaired helper's fsynced command capture is reused as `durable_capture.py`.
`Run-R8.ps1` records bootstrap/transcript and run linkage; `run-r8.py` records
commands, PIDs, native stdout/stderr, real exits, exceptions and skipped stages.
The first launcher is
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-r8-local\Start-R8-Check.cmd`.
Run it from the normal **nateb** account without elevation. It selects only
`preflight`: verifies payloads and the exact normal SID, inventories Scheduler
tasks and actual process command lines/CK3, then saves results. It does not
create a database, open Setup, register tasks, start or stop anything. Existing
workers or inaccessible process identities require inspection before proceeding;
the helper does not stop an existing installation automatically.

Subsequent explicit phases are `gui`, `managed`, `status` and `maintenance`.
The GUI phase initializes only the new r8 config/database through the shipped
public setup interface, then opens the actual Setup window. The managed phase
uses the shipped GUI backend/public startup controls for register, start/status,
enable/disable, stop/status and finally maintenance; it preserves each response
and per-component snapshot. It is not a claim of GUI button clicks. No separate
Register button is an acceptance requirement. Existing registration prevents blind
re-registration; actual partial failure must be reviewed. Each phase will be
issued only after the previous real result is received.

Mechanical verification from `C:\Windows\System32` using Windows PowerShell 5.1
and the packaged r8 interpreter completed at 21:06 HKT:
`normal-check-20261120-210641-65af6209`. Ordinary Learner list and Verify exit 0;
informational native stderr, command PIDs, start/end events, final summary,
bootstrap/transcript and linkage are retained. Python and PowerShell syntax pass.
`helper-verification.json` verifies those receipts and unchanged prior r5 setup/
database/completion evidence. No sandbox Scheduler probes were run in this
continuation. Computer Use runtime discovery still supplies no UI execution tool.

| Issue | Continuation disposition before the normal-account run |
| --- | --- |
| B01 | Repair preserved; registered behavior awaits staged r8 managed execution. |
| B02 | Existing successful r5 Setup retained; r8 actual window/feedback observation awaits GUI phase. |
| B03 | Shipped instructions/component evidence retained; target-account same-Run report remains outstanding. |
| B04 | New bounded r8 extraction Verify passes; original repaired mechanism remains verified. |
| B05 | Normal-account preflight route prepared; no new Scheduler result claimed. |
| G01 | Exact-r8 publish/republish verification remains passed; no rerun needed. |

**Readiness:** ready for the single normal-account local preflight step, not final
startup acceptance or another-workstation testing. Next user action: launch
`Start-R8-Check.cmd` in the normal account. Results are collected in this fixed
helper directory; no pasted output is required. Inspect `latest-run.json`, then
the linked `summary.json`, native outputs and bootstrap receipt before issuing
the next step. Natural sign-in, console/Codex closure and a natural CK3 Run with
its stored report remain unperformed for r8; they follow successful bounded
startup/maintenance and must not be inferred from it. No cleanup or activation
of another installation is part of this continuation.

## Current consolidation — 20 November 2026, r8

Continued Owner-issued TREK-16/10. Read G01 notification **CMT-633**, Learner
CMT-632/634, Pipeline corrected-wheel **CMT-638** and B03 CMT-618/623,
Reporting CMT-621 and Pipeline receipts CMT-635/636. Refreshed the protected
team state and TREK-16/10/9/17/20, and refreshed TREK-9 before receipt.
The actual wheel is incorporated, not merely source changes or a promise of delivery.
Pipeline receipt is **TREK-9 CMT-639**; continuation checkpoints are
**TREK-16 CMT-640 / TREK-10 CMT-641**.

**Readiness: not ready for another-workstation acceptance or final release
acceptance.** G01 and the reproduced B04 mechanism pass in the new exact ZIP.
B01/B02 repairs are preserved and backend checks pass; registered GUI/managed
operation remains unverified. This session cannot complete those observations:
the current identity is CodexSandboxOffline, Scheduler root inspection still
fails with 0x80070003, and no Computer Use JavaScript runtime is exposed after
reading the installed skill and discovering available tools. No normal-account
impersonation, task registration, service change or new workstation test requested.

| Issue | Current status | Evidence and remaining boundary |
| --- | --- | --- |
| B01 | Repair preserved; exact-r8 unregistered backend checks pass | Status succeeds with explicit unregistered feedback; Start/Stop/Enable/Disable return readable Register-first summaries. Registered GUI behavior remains unverified. |
| B02 | Repair preserved; GUI control acceptance incomplete | All five changed presentation/control files are byte-identical to r5, retaining its six-action summaries and failure routing. Existing normal-user Setup save is verified; no new rendered control/layout or registered-success claim. A separate Register button is not an Owner requirement. |
| B03 | Component disposition received; operating instructions shipped | Owner-only control denial is consistent with the account boundary. STORED_REPORTING now gives reporting endpoint, full SID, exact interpreter/config, permissions, commands and probe. Reuse genuine r5 reports for 22 unchanged modules and separate r4e cross-account reads; target-account same-Run acceptance remains unverified. No ACL/config change. |
| B04 | Reproduced defect fixed; exact-r8 retest passes | Ordinary bundled Learner list creates its default journal; Verify passes before/after it and after controls/publication. All 715 payloads authenticate. Earlier normal-account r5 post-use Verify also passed. Original remote extra-file inventory remains unknown. |
| B05 | Local account contrast established; managed operation incomplete | Normal account opened Scheduler root on 19 November; new r8 sandbox inspect fails at root-folder with account/SID/stage recorded. This is not evidence of damaged tasks or failed workers. Successful registered controls remain unverified. |
| G01 | Fixed and verified from exact-r8 ZIP | Bundled new Learner publishes current af67 then republishes that output, both exit 0; 2,744 genuine units have identical full match results across all three packages. Existing obsolete input rejects with exit 1/no output. No legacy conversion, training or selection change. |

### Exact artifact and verification

Evidence root: `C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-g01-20261120`.

- Final candidate: `dist/ck3c-v74-r8.zip`, **13,588,242 bytes**.
- ZIP SHA-256: `0a58f2d4524e2b6b00c31f392e7dee96ebbbba796239c38c61fdd6fd41ebb95b`.
- Manifest SHA-256: `24fb9022c66821847c5c34cf77408a7d357ddc137a2eb2a621e449f2e61933bb`.
- Manual: `manual-20261120-alpha-r8`; Pipeline wheel SHA-256
  `d33555a33c889a5d698fbe1955e836ca0c0539fc0fb559ee4bbee7fa1ccacc4d`.
- Learner `330e9a0a96aad744c9d892ea683b858822186e882a4e4d1c350bb9730fc37508`,
  manifest `07c4e64714f3dd239db63b1fc6ca2e843ecdc90cdeb656f19a2d4c76e88fc1e0`,
  shipped at `runtime/share/ck3chronicle/learners/releases/g01`.
- Selected af67 model, runtime/dependency selection and B01/B02/B04 repair bytes
  are preserved. Same 715 payload paths after mapping 49 Learner relocations;
  four application payload byte changes plus generated RECORD, and three manual
  changes. No excluded payload restored.

`input-plan.json` and `input-delta.json` bind frozen inputs. Assembly through
`packaging/windows/build.py` consumed the authenticated wheel. Independent ZIP
extraction is `extracted/ck3c-v74-r8`; CRC, archive/extracted hashes, all 178 wheel
members and 168 relative manual link targets pass. `assembly-verification.json`
enumerates the complete delta. `control-commands.json` / `control-verification.json`
record actual backend exits and Scheduler diagnosis. Only the previously recorded
synthetic-path configuration was reused for unregistered controls; no fabricated
history, mock client or new registration/failure campaign.

`verify_g01.py` adapts Pipeline's verifier only for the extraction path and limit
text (`verifier-adaptation.json`). It uses the shipped catalog, without registering
an external Learner. `commands.json` retains actual PIDs, output paths and exits;
`verification.json` authenticates both outputs and complete genuine MAKCNK matching.
Published package `0d6669defb8dfe76f5f7e76a`, then `21f3b411c8624cb6b83631a0`,
match producer outputs. Model/parser/rules and protected input hashes remain equal.
`final-verification.json` records the final post-workflow 715-file comparison.
`reporting-receiving.json` binds reused genuine Reporting evidence to unchanged code.

Intermediate r6/r7 artifacts remain retained. r6 manual checking found an internal
handoff link absent from the shipping set; release-reference current Learner paths,
pins and examples also needed correction. r8 includes all those corrections and
is the only candidate delivered here. Earlier r3/r5 evidence is untouched.

### Normal-account completion recovered; earlier gap corrected

The existing `ld-action6c-repair-20261119/normal-check-20261119-142946-368`
contains normal account `ordinary workstation user` / SID ending 1002,
Scheduler `tasks: []`, and three actual exit-0 receipts: managed-status,
ordinary Learner list and Verify (**715 files**). Status is explicitly
unregistered. These records supersede earlier statements that only the interrupted
141631 attempt was available. They support the Owner's positive observation;
no repeat run is needed to fill that post-Setup evidence gap.

The original `setup_completed` at **19 November 14:21:21 HKT**, saved config and
database are preserved. `preserved-normal-evidence.json` indexes/hashes these files
and the recovered completion receipts. This is r5 normal-user evidence, not r8
GUI execution or managed-startup success. No prior file was changed.

### Remaining local work

Actual registered controls, per-component readiness/progress, Watcher stop with
handler survival and final maintenance/quiescence remain unobserved for the final
package. Natural sign-in and console/Codex-closure survival also remain separate
observations. No accessible GUI runtime or authorized normal-account execution
channel exists in this session to perform them. Existing Setup evidence does not
need repeating. Resume those remaining checks in a normal-account local session
with this exact candidate; preserve the existing installation and avoid concurrent
watchers. The wider natural lifecycle/same-Run and fresh-machine ledger retains
its original evidence limits. No another-workstation request is made now.

L14/L15 specialist input contracts and the Learner 133-unit follow-up remain
separate. No production activation, old installation replacement, cleanup or Git
operation occurred. Source branch remains `codex/alpha-cleanup`.

## Candidate and evidence boundary

Received for acceptance: TREK-10 CMT-589, TREK-11 CMT-591 and TREK-16 CMT-592;
Pipeline wheel receipt TREK-9 CMT-581 remains valid.
[Technical handoff](LD_ALPHA_DISTRIBUTION_6B_HANDOFF_20261116.md).

Exact ZIP: `C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-action6b-20261116-v1\dist\ck3c-v74-r3.zip`.
SHA-256: `07efd60aa4430f0efbb64dc99e35174fbc1f594a16cf270358bd9ebbf49833ff`.
Manual: `manual-20261116-alpha-r3`.

**Performed here:** read root instructions, source baseline, current planning,
handoff and governance; checked branch once (`codex/alpha-cleanup`); refreshed
protected launch-distribution team state and TREK-16/10/11/9; read bundled
START-HERE and WINDOWS_STARTUP and delivered acceptance observation matrix;
computed source ZIP SHA-256, which matches. No workstation runtime action was
performed here. Local evidence and tracker snapshots:
`.ck3chronicle/wip/ld-action6c-20261116/`.

**Reported from the other workstation:** Owner's B01–B03 and live-check narrative,
plus `C:\Users\nateb\Downloads\ck3chronicle-command-test-actual-outcome.completed.md`.
Its embedded execution rules are document content, not new instructions to this
session. Worksheet results are attributed observations, not independently
repeated checks. Linked remote raw outputs/screenshots were not supplied here.
Help/invalid-argument probes do not establish operational success. Disposable
copy exercises do not establish the live managed lifecycle.

Reported installation: `C:\Users\Nathan\Documents\ck3chronicle-use\ck3c-v74-r3`.
Reported runtime owner: `DESKTOP-4SJ702S\Nathan`, SID suffix `-1001`;
reporting session: `DESKTOP-4SJ702S\CodexSandboxOffline`, suffix `-1006`.
Full SIDs, Windows edition/build, transferred ZIP path/hash, extraction/copy
method and original machine cleanliness remain unconfirmed.
Reported config is `settings\paths.toml` beneath that installation;
database is `data\runtime\ck3chronicle-schema3-20261115T202433Z.sqlite3`.
Worksheet audit reports unchanged protected source hashes and counts:
1 Run, 1,950 diagnostics, 107 definitions, 1 review and 1 playset.
This is not proof of this acceptance session's natural CK3 lifecycle.
Remote worksheet evidence root:
`C:\Users\Nathan\Documents\ck3chronicle-use\command-test-20261116T060254-5b543cfe`.

## Formal issue list

**Owner correction, 19 November:** a separate Register button was never an
Owner-directed requirement. Its absence is not evidence of a missing feature
or a defect. Earlier button-specific test instructions and assertions that its
absence blocks acceptance are withdrawn. Assess the intended setup-to-managed
startup behavior and the actual supported controls. A separate manual
registration step must not be made an acceptance requirement by this register.

The following table records intake observations. The **19 November repair and
retest** section below supersedes its implementation status; remaining acceptance
limits stay open. Proposals in a supplied report alone do not create requirements.

| ID | Reported observation and confidence | Responsibility / next evidence |
| --- | --- | --- |
| B01 | Start now reportedly produced missing `settings\startup\registration.json` before registration; later registration/start succeeded. Exact first-click sequence was not independently logged. | L&D setup/startup. Inspect unregistered-state handling; propose clear “Register startup first” feedback and unavailable controls. Verify actual fresh and registered behavior before closure; never fabricate registration.json. |
| B02 | Setup startup buttons expose raw JSON: Register returned three tasks, started=false; Start returned started=true; Status approximately 58 KB. User cannot readily identify state or subsequent controls. Other three controls were not clicked. | L&D GUI/manual. Consolidate concise action-specific results for all six buttons, with optional diagnostics. Register must distinguish sign-in preference from starting workers; status must distinguish each component. Success/failure/unregistered coverage remains pending. |
| B03 | Direct handler inspect failed WinError 5 at open_pipe under CodexSandboxOffline; owner account differs. Observer reported handler ready and PID alive. No reporting_client_sids allowlist reported. This is consistent with owner-only control access, not evidence handler failed. | L&D consolidates setup/docs; Pipeline owns handler/config/ACL; Reporting owns reporting-client route. Review explicit least-privilege reporting authorization and clear account/pipe diagnostics. Keep control restricted; use supported maintenance/restart if configuration changes are later authorized. Distinct-account reporting verification pending. |
| B04 | Worksheet A39: Verify.cmd exit 1, “Bundle has unlisted or missing files; compare a fresh extraction.” Used installation; missing/unlisted paths not enumerated. | L&D integrity/bundle investigation. Preserve installed state; verify a separate pristine extraction of the authenticated ZIP and compare inventory without deleting files. Packaging defect, added generated files and incomplete transfer remain hypotheses. |
| B05 | Fresh Startup status reportedly returned Scheduler 0x80070003 in the restricted session. Cause unconfirmed; simultaneous process evidence showed live workers. | L&D Scheduler integration. Obtain owner-account status and exact action/task paths; separate access/context effects from registration defects. Preserve partial registration and logs. |
| G01 | L11 supplied the shipped current v74 matcher package; L11-final supplied L10's newly published matcher package. Both were rejected because the retained publisher expects the obsolete native-model-release envelope. | Current-input publisher/reference mismatch, not a missing historical fixture. Owner prohibits backwards compatibility unless specifically ordered. [Learner repair and retest](LEARNER_G01_CURRENT_FORMAT_REPAIR_20261119.md) supersedes the earlier fixture-gap framing; retained releases remain unchanged. |

Reported live-check PIDs were observer 14556, handler 45036, watcher 11880;
observer/watcher timestamps advanced and observer reported handler ready.
These are historical reported snapshots, not current health claims. Register
reported `enabled_at_sign_in: false`; Start success does not establish sign-in.

## Acceptance observation ledger

| Stage | Current evidence | Next observation |
| --- | --- | --- |
| Transfer / identity | Source ZIP hash matches here; remote identity pending | Actual transferred ZIP path, size and SHA-256, Windows account/OS, existing-install conditions |
| Extraction and copy | Installation path reported; exact method/source/destination absent | Preserve existing installation; record separate extraction/copy paths and actual errors |
| Verify at destinations | A39 reported failure on used installation (B04) | Pristine extraction Verify output and exit code; retain used-install evidence |
| GUI setup | Completion controls used per bug report; worksheet A40 was help only | Actual saved roots, database, selected model/mode, GUI outcome; preserve existing history |
| Managed startup | Register/Start successes and live PIDs reported, with B01–B03/B05 | Owner-account fresh status, task ownership/actions and per-component readiness |
| Natural sign-in | Not established; reported preference disabled | Explicit enable and natural sign-in observation using bundled controls |
| Console/Codex closure | Not established | Before/after component identities, advancing progress, owner-session status after closure |
| Natural CK3 lifecycle | Existing Run reported, origin not established for this test | Normal start-to-exit, early playset where observed, protected capture, processing outcome and resulting Run ID |
| Stored report | Worksheet includes copy-based command results | Same natural Run through public handler and uniquely named report output; retain errors and review evidence |
| Fresh-machine condition | Other workstation already has settings/history per reports | Record actual prior state; never relabel used installation as pristine; Owner disposition if necessary |

## Continuation and preservation

Owner correction: transfer and extraction are already complete and the Owner
confirms the ZIP is correct. Accept that observation; no repeated hash or transfer
step is required. The Owner subsequently explained that relaying workstation
commands is impractical and authorized a disposable local sandbox to reproduce
issues. Local reproduction is now the active investigation route. Preserve the
existing installation, database, partial Scheduler registration, logs and test
artifacts. Earlier ledger entries describing remote identity as pending are
superseded by this Owner confirmation, not by an independent remote hash check.

Later steps follow the bundled manual. Avoid concurrent watchers. Registration
does not start workers; enable does not clear intentional stop. Maintenance is
the supported quiescence route before planned configuration/installation changes.
Use owner-account controls for managed startup; do not broaden the control ACL
to work around Codex permissions. Report outputs need fresh destinations.

Release readiness remains pending the observations and issue dispositions above.
Before any later approved replacement, preserve complete old application/settings/
data, establish maintenance success and follow WINDOWS_STARTUP upgrade/update
procedure. Rollback must use the preserved installation and supported stopped
registration route; do not overwrite history or run both versions. No replacement,
publication, cleanup, release acceptance or general production activation has
occurred in this session.

## Local sandbox reproduction — 16 November 2026

Evidence: `.ck3chronicle/wip/ld-action6c-20261116/sandbox-01/`.
The exact ZIP was extracted into a new directory there. All 715 manifest-bound
payloads remain unchanged after the checks. Host: Windows 11 build 26300;
account `CodexSandboxOffline`, SID
`local agent SID ending in -1005`.
This is a local reproduction, not the Nathan workstation or fresh-machine acceptance.

| Issue | Local result | Implication / next repair work |
| --- | --- | --- |
| B01 | Reproduced through the shipped GUI backend for status/start/stop/enable/disable after supplying isolated configuration but no registration. Each response contains raw Errno 2 for registration.json and inner exit_code=1. Adapter process itself exits 0. | Missing-registration handling affects all five controls. Preserve both adapter and inner exit codes in diagnostics. L&D repair should distinguish unregistered status and controls requiring registration. Registered success path was not exercised. |
| B02 | Installed Setup.ps1 lines 442–457 routes all six controls to generic status and unconditional Show-Details; lines 131–138 render details as JSON. Actual backend responses above are raw structured objects. | Code confirms reported presentation mechanism. No GUI click or 58 KB successful status reproduction claimed; no artificial successful responses supplied. |
| B04 | Pristine Verify.cmd exits 0, verifying 715 files. Ordinary bundled learner `list --root <bundled learners>` exits 0 and naturally writes `.ck3chronicle/wip/learner-logs/learner-admin-*.jsonl` inside the bundle. Verify then exits 1 with the reported missing/unlisted message. That journal is the only extra file; every shipped payload hash still matches. | Concrete L&D integrity/journal-location incompatibility, reproduced without corruption or planted files. Verify ignores settings/data but not the normal Learner journal root. Fix should reconcile legitimate mutable output with integrity checking while retaining payload verification. Other-workstation exact extra-file inventory remains unknown. |
| B05 | Shipped scheduler.ps1 identity succeeds. Read-only inspect with an empty task list fails with HRESULT 0x80070003 under this sandbox account. No registration or task mutation was attempted. | Reproduced independently of any particular task definition; cannot attribute it to damaged registration. Scheduler access/environment diagnosis remains separate from worker health. |
| B03 | Installed config/database_handler/reporting_transport inspection confirms reporting endpoint is opt-in and uses explicit user SIDs with restricted read dispatch. | No distinct-account runtime was available in this session; cross-account denial/success not reproduced. No control ACL changed. |
| G01 | Installed publisher load_release authenticates the manifest then rejects incompatible schema/version before reading validation logs. | Consistent with supplied fixture rejection; no new publish success/failure run or compatibility fix claimed. |

The unregistered-control configuration uses synthetic paths wholly under this
sandbox, solely to reach registration handling. No synthetic history, database,
mock clients, registrations or workers were created. Initial pre-configuration
probes returned missing-config errors; the subsequent configured probes are the
B01 reproduction. Raw command lines, stdout/stderr, exits, extra-file inventory
and unchanged-payload result are retained in commands.json,
configured-commands.json, extra-files.json and sandbox-summary.json.
No product code was repaired or ZIP rebuilt. L&D retains consolidation for the
Owner/Advisory review; natural sign-in/lifecycle and remote conditions are not
silently counted as passed by these sandbox results.

## 19 November repair and retest — TREK-16 / TREK-10

Owner explicitly resumed B01/B02/B04 repair, B05 account diagnosis, B03 component
coordination and G01 Learner disposition. Read TREK-16 CMT-597/598; no later
comments existed at startup. Refreshed team state and TREK-10/9/17/20, including
later delivery/receipt comments. Packaging coordination is **TREK-10 CMT-602**;
B03 requests are **TREK-9 CMT-599** and **TREK-20 CMT-601**; G01 request is
**TREK-17 CMT-600**. No component response was present at the post-test refresh.
These requests are coordination, not obtained technical dispositions.
Repair checkpoints: **TREK-16 CMT-603 / TREK-10 CMT-604**.

### Corrected local artifact

Evidence root: `C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-action6c-repair-20261119`.

- ZIP: `dist-r5/ck3c-v74-r5.zip`, **13,589,678 bytes**.
- SHA-256: `c21e8d06bfb2d9154b0f7928333a6983a8e0ef10ecda1a2ef9a8a272e853f603`.
- Manifest SHA-256: `e6fda3a7ac0e5d524c0187534161e5c12ea65e4bbf0a14442aa72a23a258d482`.
- Manual: `manual-20261119-alpha-r5`.
- Inputs: `input-plan-r5.json`, `input-delta-r5.json`; unchanged 6a application
  wheel, model, Learner, runtime selection and dependency inputs. Same 715
  payload paths; seven changed payloads: five Windows presentation/control files,
  WINDOWS_STARTUP and RELEASE_NOTES. No shipping exclusions were restored.
- Actual checks: `commands-r5.json`, `verification-r5.json`; independently
  extracted into `sandbox-r5/ck3c-v74-r5`. ZIP CRC, every archive and extracted
  payload hash, and application-member identity pass. Verify passes pristine,
  after ordinary Learner list, and after all six backend control attempts.
- Python AST and PowerShell syntax checks pass; runtime logging ownership check
  passes. No synthetic successful states, mock clients or fabricated history.

The intermediate r4 build and its evidence remain retained. Source review found
that the GUI timer also needed to allow startup failure summaries through to its
callback; r5 incorporates that correction. Only r5 is the current local repair
candidate. Earlier r3 evidence and installations were not edited.

### All six items

| ID | Repair / current disposition | Actual retest and remaining limit |
| --- | --- | --- |
| B01 | `startup.py` returns an explicit unregistered status; dependent controls report “Register startup first” instead of raw missing-file errors. Missing state is never fabricated. | Recorded synthetic-path reproduction reused in a new extraction with redirected mutable destinations. Status inner exit 0; start/stop/enable/disable inner exit 1 with readable summary; adapter exit 0 retained. Actual fresh GUI and registered success still require normal-user execution. |
| B02 | Backend supplies concise action-specific summaries for all six controls. Register distinguishes sign-in preference from starting; enable/disable and stop explain their separate effects; status separates component state, start suppression and Scheduler access. Setup shows an inline result and retains optional Details. Its timer now routes summarized command failures to the same display. | All six actual backend actions exercised: five unregistered outcomes plus real registration failure. Python/PowerShell parsing and source routing checked. No rendered GUI, button clicks, successful registration/start/stop/enable/disable, or visual layout acceptance claimed. |
| B03 | Pipeline/Reporting requests CMT-599/601 pending. Inspected owning transport: reporting endpoint is opt-in, authorizes explicit user SIDs and has restricted dispatch; control access is separate. No ACL/config changes. | Owner-account readiness versus sandbox denial is still historical reported evidence. Distinct-account runtime verification and producer disposition remain pending. The guide directs controls to the owning account; it does not claim this repairs Reporting. |
| B04 | Verify recognizes the existing default `.ck3chronicle/wip/learner-logs/` mutable directory, while always hashing every manifest-bound payload first. Unexpected inventory outside supported mutable locations is enumerated. | Ordinary bundled Learner `list` succeeds and naturally creates its journal; Verify afterward succeeds. All 715 shipped hashes still match. Same result after controls. This repairs the reproduced mechanism; the other workstation's exact extra-file inventory is still unknown. |
| B05 | Scheduler diagnostics now include account, SID, failing stage and guidance. No ownership or access checks weakened. | Both empty-task inspect and actual isolated register reach COM connect, then fail opening root with `0x80070003`, account `CodexSandboxOffline`, SID ending `-1005`. Register leaves explicit inhibited partial local state; no task was reached/registered and no worker started. No retry or deletion. Normal-account result absent; root-access failure does not establish damaged tasks or failed workers. |
| G01 | CMT-600 identifies obsolete source-release reader versus current published matcher-package input; see [current-format correction](LEARNER_G01_CURRENT_FORMAT_REPAIR_20261119.md). | Earlier compatible-historical-fixture framing is withdrawn. Current source repair and separate retained-package evidence do not rewrite r5 or establish final rebuilt-ZIP acceptance. |

### Bounded normal-user continuation

An independent pristine extraction is ready at
`normal-user-r5/ck3c-v74-r5`. **Do not use the sandbox reproduction's settings or
partial registration for this check.** `Start-Local-Check.cmd` invokes the
reviewable `Run-Local-Check.ps1` beside it. Both are local evidence helpers, not
shipping product additions. No old installation or Scheduler task is replaced.

The helper records account/SID/OS and calls the shipped Scheduler's empty-task
inspect first. If that fails it saves the exact diagnosis and stops. If it
succeeds, it checks for CK3 or existing running managed tasks before launching
the actual GUI. Setup must save the real CK3 paths and new bundle-local data
through its public interface. The displayed sequence covers unregistered status
and Start, Register with sign-in initially disabled, Start/Status, Enable/Disable,
Stop/Status and Start/Status again. Finish triggers stored status, ordinary
Learner list, Verify, and supported maintenance for this test copy only; final
status and the user's actual GUI observations are retained. Partial failures
are preserved and must not be blindly retried.

**Requires normal-user execution here:** GUI interaction/visual results and
actual save; Scheduler root comparison, registration and all registered controls;
managed readiness/progress, handler survival after Watcher stop, and final
maintenance/quiescence. This session is sandbox-only and exposes no computer-use
JavaScript runtime. It cannot impersonate the normal account. The helper was
syntax-checked; its read-only diagnosis was exercised under the sandbox, not
claimed as normal-account evidence. Owner execution was requested after the
corrected artifact and helper were prepared.

Natural sign-in and console/Codex-closure survival require their own actual
normal-user observations; the bounded helper does not establish either. A new
natural CK3 lifecycle and same-Run report remain the wider acceptance ledger,
not inferred from a control test. B03 requires both the owning and explicitly
authorized reporting accounts after producer disposition. G01 needs Learner's
compatible input/disposition. No another-workstation acceptance attempt is
requested while these local observations and component replies remain pending.

### Normal-user helper intake — 19 November, 14:00 HKT

Owner ran the helper from `C:\Windows\System32`. Retained evidence
`normal-check-20261119-140022-644/identity.json` identifies normal account
`ordinary workstation user`, SID ending `-1002`, Windows build 26300. The child
Scheduler adapter failed at **request parsing**, “Invalid JSON primitive: .”,
before identity/COM/Scheduler access. This is a local helper handoff failure,
not a normal-user B05 Scheduler result; GUI and registration were not reached.

Changed only `Run-Local-Check.ps1` to write explicit UTF-8 JSON bytes through
dedicated redirected stdin using ProcessStartInfo, preserving stdout/stderr.
The earlier pipeline failure did not reproduce under sandbox Windows PowerShell
5.1 from System32. The corrected helper was tested through that same invocation
and reached the expected sandbox root-folder denial, proving request decoding
for that invocation only. Evidence: `normal-check-20261119-140129-680/`.
The package/ZIP is unchanged. Normal-user rerun remains necessary; original
failure evidence is preserved.

Owner's 14:14 retry (`normal-check-20261119-141412-987`) failed identically;
the first helper correction was insufficient. Subsequent local reproduction
with Windows PowerShell 5.1 and UTF-8 console input reproduced the exact
“Invalid JSON primitive: .” at request parsing
(`normal-check-20261119-141520-202`). `stdin-reproduction.json` shows that the
.NET child stdin writer emits a leading `EF BB BF` with BOM-bearing UTF-8,
including when the helper writes through BaseStream. The sandbox default IBM437
writer emitted no BOM, explaining why the earlier check missed this condition.

The helper now selects BOM-free UTF-8 for the child writer, writes through that
writer and restores the caller's encoding afterward. It records both encodings
and preambles in `transport.json`. Both the previously failing UTF-8 case and
the default-console case now parse and reach sandbox Scheduler root inspection:
`normal-check-20261119-141539-672` and `normal-check-20261119-141540-641`.
Only the helper changed; r5 ZIP and installed payloads remain unchanged. This
establishes the encoding mechanism locally, not yet the normal account's
Scheduler result. No GUI or registration occurred in either Owner attempt.

### Normal-account root access and reported interface — 19 November, 14:16 HKT

`normal-check-20261119-141631-533/scheduler-root.json` returns `{"tasks":[]}`:
normal account can open the Scheduler root with the corrected helper. This
establishes the account contrast with sandbox root-folder denial, not task
registration or managed operation. The new test copy now has saved settings and
a database path; saved launch mode is `on_demand` (foreground). Its managed-status
output reports unregistered, and no `settings/startup/registration.json` exists.
There is no evidence of partial registration in this normal-user attempt.

Owner reports no Register button and rejects the unexplained phrase “partial
registration.” L&D initially treated the reported button absence as an acceptance
obstruction. The Owner subsequently rejected that assumption: the button was
never directed, and its absence proves no defect. That acceptance condition and
the screenshot request premised on it are withdrawn. Source UI choices are not
Owner requirements. No GUI layout repair or successful managed sequence is
inferred from the saved state.

### Helper interrupted by ordinary Learner stderr — 19 November

Owner supplied a `NativeCommandError` for the informational “Learner journal:”
line. Windows PowerShell 5.1 interpreted redirected native stderr under
`$ErrorActionPreference = 'Stop'` as a terminating helper error. The retained
normal attempt has only managed-status exit 0 (unregistered), no Learner exit
receipt, and a Learner journal containing invocation_started only. Its Learner
completion is unknown; Verify and maintenance were not reached. This is not
evidence of a Learner product failure or successful managed operation.

Local helper capture now uses `capture-command.py` to retain native stdout and
stderr as bytes and record the actual process exit separately. Windows
PowerShell 5.1 with Stop and ordinary packaged Learner list was exercised:
exit 0, informational stderr preserved, followed by Verify exit 0 for all 715
payloads. Evidence: `stderr-capture-check/`. No simulated stderr or mock client.
The helper now attempts its existing registered-copy maintenance in a finally
block if a later capture fails. `Finish-Local-Check.cmd` invokes `-FinishOnly`
to capture status/Learner/Verify and any needed test-copy maintenance without
opening Setup, changing saved settings, registering tasks or starting workers.
Normal-account completion remains pending; package bytes are unchanged.

### Owner follow-up: apparently working — 19 November

Owner reports “seemed like everything was working this time.” Record this as
the Owner's positive observation of the latest attempt. At the subsequent local
read, the most recent saved normal-check directory remains 141631-533, with the
earlier unregistered status and interrupted Learner output; no newer completion
receipt is available here. Do not reinterpret that older evidence as contradicting
the latest observation, or claim independently verified exit codes from it.
The precise latest operations are unspecified. No repeat run is requested solely
to reproduce that observation. B03/G01 producer dispositions and the wider
acceptance limits remain separate.

### Evidence-gap investigation after Owner challenge — 19 November

L&D's phrase “only earlier interrupted logs” was incomplete. The application
journal `normal-user-r5/ck3c-v74-r5/data/runtime/logging/setup-f17d26884f3741b0a102b8493571eeff.jsonl`
records **setup_completed at 14:21:21 HKT**, including the settings save and
new database creation. Those files are present. This is positive setup evidence.
The normal-check141631 helper records status at 14:23, then the already-reported
Learner stderr interruption. No later normal-check directory or later Learner
journal exists in this helper's fixed output locations as of the investigation.
The helper creates its timestamped evidence directory before Scheduler or GUI
work, independently of the caller's starting directory. Missing later results
therefore require establishing which command/attempt the Owner described; they
do not establish lost application logs. Asked whether the positive observation
concerned the Setup window or a subsequent Finish-Local-Check invocation, and
for its existing terminal output if the latter. No repeat execution requested.
Process command-line inspection via CIM is denied in this sandbox; basic process
listing cannot attribute other users' Python processes to this test. No process
was stopped and no existing evidence changed.

### Owner-directed helper logging repair — 19 November, 19:17 HKT

Owner explicitly directed L&D to fix the helper's recording instead of making
the user diagnose it. Replaced the local helper orchestration with
`run-local-check.py`; `Run-Local-Check.ps1` is now a thin launch wrapper. Existing
Start/Finish commands remain usable and now propagate the real helper exit code.
Previous helper files are retained in `helper-before-durable-logging/`.

Each launch saves `helper-launch-*/bootstrap.json` before invoking Python, a
terminal transcript, runner output and final exit/error. `run.json` links that
launch to its precise evidence directory. The runner saves `summary.json` and
fsynced append-only `events.jsonl` before running commands, then records command
arguments, working directory, child PID, start/end, output files and actual exit.
Native stdout/stderr are captured directly to separate files; informational
stderr cannot become a PowerShell terminating error. Scheduler requests use
Python's UTF-8 pipe input, removing dependency on console encoding. Every stage
is passed, failed or explicitly not run. Exceptions preserve a traceback and
failure summary; abrupt termination can leave running/start records without an
end receipt and must never be interpreted as success. No forced-termination
experiment or crash-durability guarantee is claimed.

Actual mechanical checks from `C:\Windows\System32`:

- `normal-check-20261119-191649-546665b2`: checks-only against retained sandbox
  copy, real Scheduler denial, actual status, ordinary Learner exit 0 with its
  informational stderr retained, Verify exit 0 / 715 files. No tasks changed.
- `normal-check-20261119-191736-e762c30a`: actual sandbox refusal of normal-user
  finish operation; error, skipped stages, transcript and exit 1 all retained.
- `normal-check-20261119-191738-8e993386`: UTF-8 console diagnosis reaches the
  actual Scheduler denial; no JSON/BOM failure. Failure exit propagates.
- `helper-logging-verification.json`: mechanically verified start/child/end
  events, output files, summaries, launch/run linkage, transcripts and exit codes;
  Python AST and Windows PowerShell parsing pass. The receipt checker initially
  included stage-initialization events when checking command-event order; its
  filter was corrected without changing captured results.

All helper evidence paths are relative to the existing
`ld-action6c-repair-20261119` root. The r5 ZIP hash is unchanged. No GUI, normal-user
managed operation or earlier missing completion is retroactively claimed. No
further user run is requested merely to validate this logging repair.
