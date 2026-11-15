# Watcher startup and process lifetime on Windows

Assessment dated 2026-10-13. **Recommend an optional per-user Task Scheduler task
triggered at sign-in**, running the installed watcher under the configured user's
normal account. The Owner explicitly selected sign-in startup rather than
operation before sign-in or across sign-outs. A Windows service is unnecessary
for that requirement. Job objects may be part of Windows process management,
but they are not the application's autostart or recovery mechanism.

**Owner revision, 2026-10-19:** reliable startup/persistence and diagnostics now
belong before launch/final Task 10 acceptance. The former post-production timing
is superseded. See [the launch plan](WATCHER_LAUNCH_READINESS_PLAN.md),
[Pipeline prompt](PIPELINE_WATCHER_LAUNCH_PROMPT.md) and
[L&D implementation prompt](LD_WATCHER_STARTUP_IMPLEMENTATION_PROMPT.md).
This assessment remains design context; the linked prompts define implementation
on issuance. No live task, service, registry or runtime change is made here.

## Recipient and follow-up assignment

Clarified 2026-10-19: give this assessment to **Launch and Distribution as the
lead for a separate startup assignment**, with Watcher and Pipeline as named
component contributors. It is design input, not a complete implementation prompt
or an instruction to the Watcher team to implement every component. Launch and
Distribution should use the linked bounded implementation assignment with explicit
deliverables and receiving responsibilities. The Owner's sign-in
choice is settled; remaining engineering proposals below retain that status.

Recommended team split:

| Lead or contributor | Follow-up responsibility |
| --- | --- |
| Launch and Distribution, startup lead | Task registration/removal, installed launcher and setup controls, user-facing status/start/stop/enable/disable presentation, upgrade instructions, manual and installed sign-in receiving. |
| Watcher | Graceful background stop and lifecycle/progress behavior; preserve capture semantics, lease protection and truthful health observations. |
| Pipeline | Shared-handler lifetime, application control/configuration interfaces, runtime composition and logging integration, and application packaging. |
| Diagnostics assignment, led by Watcher | Deliver the observer/fault/snapshot interfaces and evidence that startup will consume; retain its own unresolved implementation defects. |

Use **distinct component assignments with sequential integration**:
Pipeline foundations and Watcher diagnostics/control first, startup integration
second, before launch. Prefer
separate focused chats because the leads and completion criteria differ. Initial
startup interface planning can overlap diagnostics, but dependent launcher and
runtime changes should consume the delivered diagnostic interfaces. Do not start
two independent implementations of the observer, launcher or logging setup.

Diagnostics must provide an explicitly launchable, independently observed runtime
without requiring this task to register autostart first. Startup then supplies
and verifies the persistent sign-in route. Its receiving record should identify
which diagnostics it consumed and the scheduled-route results. Neither assignment
should declare the other's unperformed integration complete. Both may ship in the
same new candidate for launch; an intervening production cutover is not required.

No new chats, Trekker records or implementation dispatch are created by this
review. When issuing the startup work, include this assessment and the diagnostics
delivery handoff, not just the earlier chat summary.

## What the current implementation establishes

The watcher observes CK3, protects logs on observed exit and triggers ingestion.
The handler is shared with other clients and has a separate explicit stop API.
`runtime-stop` acquires the Watcher lease before stopping the handler; it is not
a command to stop a running watcher. Normal watcher shutdown currently uses
foreground Ctrl+C. The installed manual's optional Startup-folder shortcut is
a sign-in launch convenience, with that installed sign-in workflow identified as
unexecuted in the current receiving record.

The watcher already has an operating-system file lock for one observer per
runtime root, a replaceable heartbeat and runtime events. Those mechanisms remain
authoritative when adding an automatic launch route. Task registration alone is
not proof that the watcher is alive, capturing or successfully ingesting.

Relevant implementation and contracts:

- [Watcher lease and lifecycle](../src/ck3chronicle/watcher.py).
- [Processing integration](../src/ck3chronicle/watcher_processing.py).
- [CLI and runtime-stop](../src/ck3chronicle/cli.py).
- [Public handler client](../src/ck3chronicle/pipeline/request_handler.py).
- [Bundle launcher](../packaging/windows/launcher.py).
- [Installation guide](user/INSTALLATION.md) and [current receiving](TASK10_HANDOFF.md).

## What job objects do and do not solve

A Windows job groups processes for limits, accounting and collective operations.
Child processes ordinarily inherit membership, subject to breakaway and nested
job rules. With `JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE`, closing the last job handle
terminates its associated processes. A job is not a boot/logon trigger or a
restart supervisor. These are different responsibilities. [Microsoft job object
documentation](https://learn.microsoft.com/en-us/windows/win32/procthread/job-objects)

The replacement watcher and handler both reported membership in some job at
17:48 HKT on October 13. We did not establish the owner, flags or full nested-job
hierarchy for those target processes, or the jobs of the previous processes.
Membership therefore does not diagnose the earlier outage. A prior observation
of a tool process's limits also cannot be substituted for the target's limits.

Do not make long-running production observation depend on a transient developer
terminal or chat process remaining alive. A hidden window does not establish
independent lifetime. Nor should the product try to escape arbitrary host job
restrictions: permitted breakaway depends on the hierarchy. Select an intentional
Windows-managed launch route and verify its actual behavior. [Nested-job
rules](https://learn.microsoft.com/en-us/windows/win32/procthread/nested-jobs)

**Recommendation:** do not add a custom kill-on-close job merely to keep the
watcher running. Preserve normal Windows-managed jobs where applicable, while
verifying their termination boundary. A future product-owned job could constrain
disposable diagnostic children, but that is not a reason to place the shared
handler in a watcher-owned kill group. Watcher exit must not become an implicit
handler shutdown or loss of another client's accepted work.

## Startup options

| Option | Fit for this product | Assessment |
| --- | --- | --- |
| Current-user Startup shortcut | Simple manual sign-in launch | Useful convenience already described in the manual; does not itself supervise failures or supply the proposed lifecycle controls. |
| Per-user scheduled task at sign-in | Matches the selected user session and configured CK3 paths | Recommended product route, with deliberate lifetime, recovery and stop semantics. |
| Scheduled task at machine boot | Supports a real pre-sign-in requirement | Technically possible, but needs a suitable noninteractive identity and permissions. Not selected by the Owner. |
| Windows service | Machine-managed operation independent of a signed-in session | Reserve for a future cross-sign-out or multi-user service requirement; adds installation, identity and session-boundary work. |
| Custom job object | Process grouping and lifetime limits | May coexist with the options above; cannot replace their startup role. |

Task Scheduler supports a logon trigger bound to a particular user. Registering
an own-account task with an interactive token and normal run level can avoid
stored credentials and elevation under ordinary Windows policy; installation
must still report policy or registration denial clearly. [Logon triggers](https://learn.microsoft.com/en-us/windows/win32/taskschd/starting-an-executable-when-a-user-logs-on),
[task security](https://learn.microsoft.com/en-us/windows/win32/taskschd/security-contexts-for-running-tasks).

True boot startup is a different commitment: Microsoft documents administrator
membership for creating a boot trigger. Services run in Session 0 and need a
separate interface for user interaction. A service could observe a process in
another session with appropriate access; Session 0 is not a categorical
prohibition. It does mean that account/profile selection, access to user data,
IPC and session ownership need explicit design. [Boot triggers](https://learn.microsoft.com/en-us/windows/win32/taskschd/boottrigger),
[service sessions](https://learn.microsoft.com/en-us/windows/win32/services/interactive-services).

## Proposed scheduled launch contract

The following choices are engineering recommendations for a future startup
assignment, not an implemented or Owner-accepted configuration.

Use one clearly named task per explicitly configured runtime and user. Bind its
logon trigger and principal to that user. Use the interactive token and normal
privileges; do not run as SYSTEM to conceal ordinary configuration/access errors.
Run the installed, versioned application with its exact absolute `--config`
path, independent of the checkout, system Python, shell PATH or current directory.

The later Owner-directed C12 layout supersedes the older AppData placement:
the extracted folder contains `settings/paths.toml` and organized data/journal
subfolders. Register against that actual installed location and its configuration;
keep diagnostics with the configured runtime data. Moving the folder requires
an explicit supported update of task targets and saved paths, not an automatic
second installation or fallback configuration. Refresh the current distribution
handoff when implementation starts.

The task action should remain active for the actual watcher's lifetime and
preserve its exit result. An existing synchronous launcher can be assessed for
reuse; a wrapper that starts a child and immediately exits cannot accurately
represent watcher health to Scheduler. Do not invoke setup dialogs from autostart.
A background launch needs working stdout/stderr capture and an accessible status
and stop interface before hiding the console.

Recommended settings and behavior:

| Area | Proposed behavior | Reason |
| --- | --- | --- |
| Execution duration | Set `ExecutionTimeLimit` to `PT0S` | Windows otherwise defaults to stopping tasks after 72 hours. |
| Laptop operation | Allow battery startup and do not stop on a battery transition | Capture should continue through ordinary power-source changes. |
| Idle/network conditions | Do not require idle state or network availability | CK3 observation and local storage should work while the user is active and offline. |
| Duplicate task launches | `MultipleInstancesPolicy=IgnoreNew`; retain application lease | Scheduler handles its own task instances; the application lock also covers manual starts. |
| Failure recovery | Bounded delayed retries after unexpected failure, with visible exhaustion | Recover useful observation without a tight loop on invalid configuration or access denial. |
| Intentional stop | Stop remains stopped until explicit start or the documented next sign-in | Recovery must not undo maintenance or the user's stop request. |
| Task visibility | Keep the registration discoverable | A console-free application and a hidden Scheduler entry are different choices. |

**The 72-hour execution limit and default stop-on-battery behavior are Task
Scheduler defaults, not limits established for the current watcher.** The watcher
restarted on October 13 was launched directly, not through Task Scheduler. There
is no evidence that either default caused its earlier exit. The recommended
overrides apply to the future scheduled launch. [Execution limit](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-executiontimelimit),
[battery transition](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-stopifgoingonbatteries),
[task settings](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-settings-tasktype-element),
[multiple instances](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-multipleinstancespolicy-settingstype-element).

Choose retry count and interval during design; there is no approved numerical
recovery SLA. Scheduler exposes these controls, but their actual response to the
chosen launcher exit codes must be demonstrated. It is not a heartbeat monitor
and does not resolve a live but hung watcher. Likewise, its `Hidden` property
controls display of the task in Scheduler, not creation of application windows.
[Restart count](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-restartcount),
[restart interval](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-restartinterval),
[Hidden setting](https://learn.microsoft.com/en-us/windows/win32/taskschd/tasksettings-hidden).

## Gaps to resolve before shipping background startup

**Graceful watcher control:** add a supported background stop request through
the owning component, with the same capture/processing cleanup semantics as the
foreground path. The current handler-only `runtime-stop` must not be presented
as that command. Define how a requested stop during CK3 play is reported without
inventing a completed lifecycle or silently continuing capture promises.

**Shared handler lifetime:** inspect the task's actual child/job behavior on
watcher exit and task stop. The existing lazily launched handler must remain
compatible with its shared lifetime contract. If the scheduled launch kills its
descendants, Pipeline must provide an appropriate separately managed launch
boundary before this route ships. Do not improvise a second handler or a forced
breakaway workaround. Whether an additional managed handler task is necessary
depends on that evidence; it is not prescribed by this assessment.

**Independent diagnostics:** run the future exit observer from an independent
Windows-managed lifetime, outside a target's kill boundary. It may consume process
handles, heartbeat and public probe data. It is not a second watcher or restart
authority. A proposed separate diagnostic task can survive a watcher action's
exit; actual isolation must be verified. Neither it nor the watcher is expected
to keep executing through Windows power loss or the end of its user session.

**Start, stop and maintenance:** distinguish enable/disable at future sign-in,
start/stop now, diagnostic status, and full maintenance stop. Disable pending
automatic recovery before an upgrade; stop observation gracefully, then stop the
shared handler explicitly, switch installed application/configuration through
the supported path, and restore the intended launch setting. Confirm the task
points at the intended installation after moves or upgrades. Removing startup
registration must preserve user data. Do not use Scheduler's generic End action
as the normal graceful-stop procedure.

**Truthful health reporting:** expose task registration/running state, watcher
process and heartbeat, handler availability and last capture/ingestion outcome
separately. A fresh heartbeat does not prove ingestion is working; an unavailable
handler does not prove capture stopped. A healthy restart cannot reconstruct
missed games or logs overwritten while observation was absent.

## Verification and implementation sequence

Carry every recommendation into the future assignment's scope or record an
explicit disposition: per-user sign-in launch; normal privileges and exact
installed configuration; duration/battery/idle/network settings; duplicate
protection; bounded recovery that respects intentional stop; graceful background
control; shared-handler independence; independently surviving diagnostics;
truthful status; enable/disable and upgrade/removal behavior. This checklist
preserves the chat recommendations without treating them as already implemented
or silently converting unresolved proposals into Owner decisions.

Follow the October 19 launch plan: implement Pipeline foundations and Watcher
diagnostics/control, then integrate L&D scheduled startup and receive the combined
candidate before final acceptance. The linked assignments cover registration/UI,
stop/progress and handler/composition boundaries. Numerical retry/timeout choices
remain engineering choices to document and verify, not an invented Owner SLA.

For that startup implementation, use a real installed build in an ordinary
Windows user session. Verify sign-in launch, explicit configuration, advancing
heartbeat, normal CK3 start/exit capture, duplicate manual start protection,
graceful stop, disable/re-enable and release upgrade behavior. Observe applicable
sleep/resume, battery and sign-out behavior and state any unperformed cases.
Confirm the watcher remains healthy when the launching console or development
application closes. Check the actual handler lifetime and independent observer,
rather than inferring either from the process tree. Controlled failure exercises
require the separately scoped authority described in the diagnostics prompt.

Acceptance of startup support should show that Windows starts the intended
installed watcher and the user can inspect and stop it predictably. It must not
claim service-level continuity before sign-in, during sleep or after sign-out.
