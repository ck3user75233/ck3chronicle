# Windows startup and background controls

Managed startup runs CK3Chronicle in your signed-in Windows account. It uses
three visible entries in Task Scheduler: observer, handler and Watcher. No
administrator account, stored password or Windows service is required. Windows
policy can prevent registration; the control reports that error and retains any
partial registration for inspection.

Use the extracted application folder as its permanent location. Settings remain
in `settings/paths.toml`, saved Runs and journals in `data`, unless you explicitly
selected other locations. Remove any earlier Startup-folder shortcut before
enabling this route. Do not run a foreground Watcher alongside managed startup.

## Set up Windows startup

Select **Start automatically when you log into Windows** to start the watcher,
handler and observer at login. Save settings to apply the preference. Choose
**Launch now** to start all three immediately with either preference, or
**Finish without launching** to leave them unstarted. Use `Startup.cmd status`
to inspect this installation and `Startup.cmd start` to launch it later.

Setup uses the external handler and registers the current user's tasks internally.
Reopening Setup reads the saved preference. For foreground/on-demand configuration
use Setup-Text.cmd. If you selected custom settings, specify the same file before
the action, for example `Startup.cmd --config "D:\Chronicle\settings\paths.toml" status`.

Run managed controls in the Windows account that owns the installation. A
restricted Codex account can fail to open the Scheduler root (`0x80070003`)
before any task is inspected. Retain the reported account, SID, stage and error,
then compare status in the normal account. That error alone does not establish
that registration is damaged or workers have failed. Do not loosen control-pipe
permissions to work around a different account's access denial.

`Verify.cmd` checks every shipped payload against the manifest. Settings, data
and the Learner's default `.ck3chronicle/wip/learner-logs/` journals are mutable
output; ordinary Learner use does not invalidate the package. Unexpected files
elsewhere are listed in the error. Preserve them for diagnosis.

Registration is specific to the current Windows account and configured runtime
directory. Task names begin `CK3Chronicle-` and end `-observer`, `-handler`, or
`-watcher`. Existing tasks are not silently replaced. If registration partially
fails, inspect `Startup.cmd status` and `settings/startup/registration.json`
before continuing; do not delete settings or create a second installation to
hide the failure. Keep the reported OS error with your support evidence.

Windows may show an owned task's URI as `\<task name>`. The corrected Scheduler
adapter recognizes that exact root-task form while checking its description,
executable, arguments, working directory and current-user SID. Use the bundled
`Startup.cmd` controls; editing task XML or weakening ownership checks is not a
repair. For an older installation, follow the stopped upgrade/update procedure
below so its registrations use the new installation's files.

## Check startup at an actual Windows login

1. Check **Start automatically when you log into Windows**, save and choose
   **Finish without launching**. Save `Startup.cmd status` before signing out.
   Sign back into the same account. Allow the ten-second trigger delay and time
   for readiness, then save status again before issuing a manual start. Check
   for new task run times, a ready handler, and a running watcher and observer.
2. Run `Startup.cmd maintenance`. Reopen Setup, clear the checkbox, save and
   choose **Finish without launching**. Save status before and after the next
   login. Expect unchanged task run times, zero task instances and no live
   workers. Then run `Startup.cmd start` and check that all three are healthy
   with login startup still disabled.

For each snapshot record the ZIP hash, settings path, checkbox and completion
choices, account (`whoami /user`), timestamp and actual login time. Retain full
status output outside the installation. For example, from its folder:

```powershell
.\Startup.cmd status > "$env:USERPROFILE\Documents\ck3c-enabled-before.json"
$LASTEXITCODE
```

Use a distinct filename for each snapshot. Save the exit code and any errors.

## Daily controls

| Command | Effect |
| --- | --- |
| `Startup.cmd start` | Clears intentional-stop suppression, enables the registered tasks and starts observer, handler and Watcher in that order, checking readiness. It does not change the sign-in preference. |
| `Startup.cmd stop` | Suppresses Watcher recovery, disables its task and requests graceful Watcher shutdown. Handler and observer stay available. CK3 is unaffected. |
| `Startup.cmd enable` | **Enable auto-start**. Start ck3chronicle automatically when you log into Windows. An intentional stop stays in effect. |
| `Startup.cmd disable` | **Disable auto-start**. Skip automatic startup when you log into Windows. You can still start ck3chronicle manually. |
| `Startup.cmd status` | Shows registration, Scheduler settings/results, actual component identities/progress and wrapper outcomes separately. Does not start workers. |
| `Startup.cmd maintenance` | Inhibits all starts/retries, gracefully stops Watcher and handler, leaves the observer time to record their exits, then stops it and verifies quiescence. |
| `Startup.cmd remove` | Performs full maintenance and removes only these three owned registrations. Preserves settings, data and registration history. |

**Stop stays stopped until `Startup.cmd start`, including across later sign-ins.**
Enabling future sign-in alone does not clear this suppression. Do not use Task
Scheduler's End command as normal shutdown. If a stop times out or access is
denied, retain its result and journals; it does not force termination or authorize
replacing files. Status `stale` may describe an exited instance or a configuration
mismatch; inspect the evidence instead of treating it as a healthy running worker.

## Windows settings and recovery

The tasks use your interactive token and normal privileges. Their actions wait
for the real command to finish and preserve its exit code. Each action is managed
separately so Watcher shutdown does not own the handler or observer lifetime.
Watcher waits for handler and observer readiness before starting observation.

The configured execution duration is unlimited; battery start and continued
operation are allowed. Idle and network availability are not prerequisites.
Tasks do not wake the computer. Duplicate launches use IgnoreNew, with the
application's existing exclusive leases as additional protection. A sign-in
trigger waits ten seconds; missed sign-ins do not cause catch-up launches.

Windows Scheduler is the recovery owner: up to **two retries, one minute apart**
after a failing action. There is no observer restart loop and no automatic
termination of stalled processes. Configuration/access failures detected by the
wrapper inhibit further application launches. Correct the problem, inspect the
last result and journals, then explicitly start again. A failed executable launch
outside the wrapper is visible in Scheduler's last result. Exhaustion leaves the
failed result for inspection; the application does not promise a notification.

Before startup, an unavailable Watcher or observer status that is empty or
contains only zero bytes (at most 65,536 bytes) can be preserved under
`data/runtime/watch/preserved-status`. Recovery first acquires the component
lease, rechecks the record and observes status again after archiving. A held
lease, nonzero data, oversized record or archive failure prevents that recovery.
Handler records are unaffected; intentional-stop suppression remains in force.

Sleep pauses execution. A delayed heartbeat or stack snapshot after resuming is
evidence of timing, not proof of a hang. This route is for signed-in operation;
sign-out, shutdown and forced Windows termination are not graceful application
shutdown promises. Use maintenance before planned sign-out or shutdown when you
need confirmed cleanup. Windows may end the session without a final journal entry.

## Status and diagnostic files

Scheduler's Running state describes the action, not successful capture or
ingestion. Inspect the separate Watcher worker PID/creation time, last update,
poll progress, last capture and processing outcome; inspect handler readiness
and observer availability separately. Status includes the actual executable,
session and available job facts. Unavailable facts remain unavailable.

`Open-Logs.cmd` shows the configured folders. Inside the default `data/runtime`:

- `watch/events-watcher.jsonl` records lifecycle/capture activity.
- `watch/exit_observer-events.jsonl` records bound target exits and observer activity.
- `watch/watcher-fault.log` and `watch/exit_observer-fault.log` hold diagnostic output.
- `logging/<database filename>/handler.jsonl` and `handler-fault.log` describe the handler.
- `logging/startup-<component>-current.jsonl` records action identity, output and exit.

Rotation uses the application's logging backend. Fault files preserve three prior
starts. Snapshots do not identify a terminating actor or reconstruct unavailable
processing outcomes. Keep both `watch` and `logging`, including rotated files,
when reporting an issue. Registration definitions and last action records remain
under `settings/startup`; these are control records, separate from runtime journals.

## Upgrade, move or remove

1. Record `Startup.cmd status` and the intended sign-in preference.
2. Run `Startup.cmd maintenance`. Continue only after it succeeds. Prevent other
   clients from submitting new work during maintenance.
3. Preserve the complete old application, settings and data. Extract the new
   archive separately and run Verify. Keep immutable old archives.
4. For replacement at the same permanent path, switch the application payload
   only while all old workers and actions are stopped. Preserve settings/data.
   Run `Startup.cmd update`; it preserves the recorded sign-in preference and
   replaces only owned, stopped registrations. Then `Startup.cmd start` if wanted.
5. For a new application location, run `Startup.cmd remove` from the old location
   first. Confirm the old registrations are absent. Copy the preserved settings
   and data deliberately; absolute paths still refer to their original locations.
   If data stays put, retain those roots. If moving data too, update the saved
   internal roots and exact database path to the copied files while stopped.
   Setup cannot relocate existing data automatically. Run Setup in the new
   location to check the saved paths, update bundled ripgrep and save the login
   preference. Setup registers the owned tasks. Choose **Finish without launching**,
   run Verify.cmd and inspect Startup.cmd status before starting.

Removal does not delete data. Deleting the extracted folder itself deletes its
in-folder history too; preserve any evidence you still need. External handler
mode remains saved after removing tasks. To return to foreground/on-demand use,
change it back to `on_demand` while stopped, then use Start.cmd.

[Installation](INSTALLATION.md) · [Launcher reference](DISTRIBUTION_REFERENCE.md) · [Manual contents](README.md)
