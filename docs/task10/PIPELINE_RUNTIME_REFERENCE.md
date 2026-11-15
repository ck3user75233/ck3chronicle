# Runtime control interface 1 — Pipeline contribution

**October21 r4c:** Watcher/observer worker records add `control_version=2`.
The same status/stop calls accept the same absolute saved config and expected
instance. Stop now returns `cleanup_confirmed`, `cleanup_source` and
`final_status_published`. The cleanup acknowledgement is a per-instance kernel
event held across actual process exit; stopped requires acknowledgement plus
creation-bound exit0. Final file publication retries Windows errors5/32 for at
most2s (ordinary updates0.2s). If the final file still cannot be observed, the
successful stop includes `status_warning` and preserves the stale worker snapshot;
it does not fabricate state-file contents or infer exit from acknowledgement.
Version1 workers keep the prior stricter file-based result. See the
[current runtime contract and verification](WATCHER_RUNTIME_HANDOFF.md).

**2026-10-20 access repair:** r3's live Owner-account handler is inaccessible to
the distinct managed reporting account because the default pipe ACL grants that
account no request-write access. Do not respond by starting another handler.
The [r4 repair reference](HANDLER_REPORTING_ACCESS_20261020.md) defines preserved
WinError/stage diagnostics and an opt-in explicit-user reporting endpoint:
`HandlerClient(database, access="reporting")`, backed by the same serial writer.
R4b is staged, not activated. Isolated Owner-host/managed-client acceptance passed
on October20 at23:43 HKT: nine genuine reads per account, matching identities and
result hashes, graceful host exit0 and unchanged copied database. Live managed
acceptance still requires activation. Continue using the exact installed version's supported
API, not an edited client over an unchanged live host.

For L&D assembly with the exact build identified in
[the runtime handoff](WATCHER_RUNTIME_HANDOFF.md). **Combined runtime r3** is
installed-verified and contains these commands and Watcher source r2. Its wheel
SHA-256 is `b90657074fec7f487a138000eaf55b3a454e3c65ae601abbb57dcd14a873b7f6`.
Foundation r2 contains only the early handler APIs; older C12 contains neither
delivery despite the unchanged 0.0.3 display version. R3 is intermediate, not the
final launch artifact or sign-in registration.

## Explicit installed commands

Use the installation's private interpreter and absolute saved configuration.
For a folder installed at `C:\CK3Chronicle`, examples are:

```powershell
$appPython = 'C:\CK3Chronicle\runtime\python.exe'
$appConfig = 'C:\CK3Chronicle\settings\paths.toml'
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig handler-status --format json
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig handler-serve
# In a different console, after stopping Watcher and inhibiting automatic starts:
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig runtime-stop --timeout 30 --format json
```

`handler-status` observes the configured handler and creates no runtime, database,
configuration, journal or process. Exit 0 means the observation completed with
`present` or `absent`; it does not mean capture/ingestion is healthy. Inspect the
handler's separate `state` (`starting`, `ready`, `stopping`, `failed`) and diagnostic
fields. Indeterminate observation returns exit 1 and a structured reason.

`handler-serve` stays active for the real worker lifetime. It hosts the same sole
sequential writer as normal on-demand launch; pipe exclusivity prevents a second
writer. It does not register a Windows task or detach itself. A wrapper must wait
and propagate its result: 0 ordinary completed shutdown, 1 unexpected runtime
failure, 2 configuration/argument error. L&D owns choosing and verifying an OS
lifetime that survives the Watcher's task/console. Neither CREATE_NO_WINDOW nor
ordinary caller-exit survival proves that property.

`runtime-stop` is **handler-only maintenance** and acquires the Watcher lease;
it cannot be used to stop an active Watcher. It addresses the responding handler
instance and holds the actual PID/creation-time process handle through shutdown.
Successful `stopped` means the bound worker exited; `absent` means no endpoint was
present before the request. A timeout or inaccessible identity returns failure,
does not force-kill, and must not be reported as completed maintenance. Other
clients can start a handler again: inhibit scheduled recovery/starts first and
verify all workers/launchers afterward before changing installation files.

Shutdown preserves the existing 07D boundary: the active database operation reaches
its safe boundary, unfinished work is rejected, preparation releases capture locks,
and the database closes. It is not an all-queued-requests-complete guarantee.
Earlier runtime versions without process identity must be stopped using their own
installed interface; new code does not bypass identity checks to control them.

## Public Python observation

```python
from ck3chronicle import config
from ck3chronicle.pipeline.request_handler import HandlerClient

config.configure(r'C:\CK3Chronicle\settings\paths.toml')
client = HandlerClient(config.watcher_settings().database)
observation = client.inspect(timeout=2.0)
print(observation)
# Observer retaining a prior target can detect replacement without starting it:
if observation['state'] == 'present':
    instance = observation['handler']['instance']
    later = client.inspect(timeout=2.0, expected_instance=instance)
```

Envelope fields are `protocol_version=1`, `database`, `observed_at` (UTC), `state`,
`handler`, `error`. `absent` is a missing named pipe; `inaccessible` is denied
access; `unresponsive` is deadline expiry; `unavailable` is another failed or
unsupported observation. `stale` reports a different responding instance when an
expected instance was supplied. None of these reconstructs request outcomes.
`probe()` retains the simpler identity/None form but raises on uncertainty.

`handler.process` gives actual worker PID, `created_unix_ns`, OS executable,
session, job membership/immediate flags and explicit unavailable fields. Its
`runtime_identity` separately identifies Python entry executable, application and
models roots, source fingerprint, selected config and config fingerprint.
`runtime_root` is the configured data root. A venv entry executable can differ
from the OS worker executable; retain both. PID alone is never a control identity.

## Diagnostics and maintenance integration

Handler ordinary events are in
`<database-parent>/logging/<database-name>/handler.jsonl`, with bootstrap stderr
in `handler-bootstrap.log` and fatal/unhandled output in `handler-fault.log`.
Fault output keeps the current file and three prior starts (`.1`–`.3`). It is
opened once after exclusive ownership and never rotated while registered with
faulthandler. Handler status reports its actual enabled state and destination.

Watcher/observer use the same logger owner's `process_diagnostics` context under
their exclusive leases. It provides `progress(timeout)`, `pause_snapshots()`,
`status()` and `thread_failure`. Three one-shot snapshot opportunities and eight
64-KiB ordinary exception tracebacks bound automatic collection; fatal output stays
enabled after snapshot exhaustion. Python's own frame/thread limits are not a
disk quota. A timeout snapshot is evidence at one instant, not proof of deadlock.
Watcher decides where real progress advances and when expected work pauses it.

For full maintenance, L&D first inhibits automatic recovery and future starts,
then uses Watcher's owning graceful stop and actual exit confirmation. Explicitly
stop the shared handler; let the independent observer record exits, then stop it
through its owning control. Verify all worker/launcher exits before changing
installation files; restore the intended startup setting afterward. Incomplete
steps remain visible as partial maintenance. Disable-at-sign-in and stop-now are
separate controls; successful intentional stop must suppress pending retry.

## Explicit diagnostic composition (before sign-in registration)

For the new combined revision, add this to the isolated installation's absolute
saved configuration **before any of its workers start**:

```toml
[handler]
launch_mode = "external"
```

This selects an explicitly hosted handler. All clients then reject submissions
when the matching handler is absent, uncertain or not ready; they do not auto-start
a replacement. Omit this table or select `on_demand` for the historical launch
behavior. `handler-status` remains non-starting in both modes and reports the mode.
The option is in combined r3, not foundation r2. Changing the live config
requires maintenance because existing workers retain their startup identity.

Use three ordinary user consoles opened separately from Windows, outside the
Watcher/developer launcher. In each set `$appPython` and `$appConfig` as above.
The handler console runs `handler-serve` synchronously. In a control console,
verify `handler-status --format json` says `present`, worker `ready`, and the exact
configured installation paths. The observer console runs:

```powershell
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig watch-observe
# When the synchronous command ends, preserve its actual result:
$observerExit = $LASTEXITCODE
```

After `watch-observe-status` reports the actual observer, the Watcher console runs
the normal `watch` command. This composition does not make Watcher the handler's
or observer's parent. An ordinary shell is not guaranteed job-free: inspect actual
worker `process.in_job`/limits and retain unavailable fields. Separate consoles
within one developer kill-on-close job do not prove independence from that job.
No Scheduler action should invoke a detached-success start wrapper; its later
managed action must wait on the actual synchronous command and preserve its exit.

From a separate control console:

```powershell
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig watch-status
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig watch-observe-status
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig watch-stop --timeout 30
# Full maintenance only, after Watcher exit and recovery/start inhibition:
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig runtime-stop --timeout 30 --format json
# Allow the observer to record the target exits before stopping it:
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig watch-observe-stop --timeout 30
```

All Watcher/observer controls accept `--expected-instance UUID` and `--format json`
(default) or `text`. Preserve `request_accepted`, `exit_confirmed` and `exit_code`;
acknowledgement alone is not stopped. Status is observation only and never creates
a configuration or starts targets. Invalid arguments/configuration exit 2;
uncertain, stale, denied, timeout or failed outcomes exit 1. Successful stopped or
absent outcomes exit 0, but absent is not a whole-installation quiescence test.

Bounded remaining OS observation: use only the disposable combined installation;
record all three worker identities and launch paths; stop Watcher gracefully and
close only its now-finished console; confirm the same handler/observer identities
remain, retrieve an accepted genuine stored-Run query from a second client, and
confirm the observer records the ordinary target exit with the bound identity.
Stop handler explicitly, await its exit record, then stop observer and retain each
launcher result. This does not inject termination or test Scheduler recovery,
sign-out, sleep or developer-job destruction. It needs an ordinary independent
user session when the managed tool host cannot supply that boundary.
