# B03 — Pipeline access diagnosis and supported routes

19 November 2026. Owner-issued TREK-9 / CMT-599; Reporting coordination
TREK-20 / CMT-601, CMT-614–616. Delivery to Launch & Distribution for TREK-16.

## Disposition

The reported caller reached the **control** interface under a different Windows
account. The supplied worksheet confirms A34 invokes `handler-status`, and I06
constructs `HandlerClient(database).probe()` without an access argument. Both
select control. The separate original direct-inspect command is not supplied,
so its exact spelling remains unknown. There is no evidence that the default
`report-single` or `report-window` command fell back to control.

The owner-created pipe does not grant the reporting account the bidirectional
access needed to send a request. `WinError 5` at `open_pipe` occurs before request
admission, not during a SQLite query. Owner/observer readiness and this denial
can both be correct. A missing/empty `handler.reporting_client_sids` means the
separate reporting endpoint is not created at all; choosing that endpoint alone
cannot authorize the account.

No new Pipeline implementation defect was established. The opt-in reporting
transport already addresses this account boundary. No source runtime, live
configuration, pipe ACL, service or installed artifact was changed for this task.
The documentation below makes the required route and permissions explicit.

## Route contract

| Caller | Supported route | Expected behavior |
| --- | --- | --- |
| Runtime owner, ordinary Windows session | `handler-status`; `HandlerClient(db)`; `report-single/window --handler-access control` | Uses the control pipe. Managed/external hosting requires the existing ready handler; default on-demand control submissions may start a host. |
| Explicitly authorized reporting account | `HandlerClient(db, access="reporting")`; `report-single/window --handler-access reporting` | Uses the separate reporting pipe, never launches a host or falls back to control. The two report commands default to this route. |
| Different account using `handler-status`, default `HandlerClient`, or legacy `runs`/`report` | Control route | These are not reporting-endpoint probes. Denial does not establish reporting failure. Reporting CMT-615 confirms the legacy route. |

The resolved, case-normalized database path is SHA-256 hashed into
`\\.\pipe\ck3chronicle-database-<hash>`; reporting appends `-reporting`.
Callers should let `HandlerClient` derive this address.

The reporting pipe uses the same host and serial database worker. Its explicit
user grant is `0x12019B`, omitting server-instance creation permission. It rejects
remote clients. Server dispatch permits inspect/hello, the defined stored-record
read operations and retrieval of read-operation results. It rejects ingestion,
shutdown and retrieval of non-read results. The owner, System and administrators
retain full pipe rights; the reporting user receives only client rights. Control
permissions are unchanged. Do not substitute broad group grants or generic-write
access to make a sandbox check pass.

## Exact configuration and operator instructions

Use the same installed interpreter/application, absolute configuration path,
resolved database and model-root selection as the host. Admission compares the
application root/hash, executable path, model root, config path and parsed-config
hash. A second checkout, copied client-only TOML, or changed live TOML can produce
an identity mismatch even when the pipe is accessible.

1. Obtain the reporting account's **full** SID by running `whoami /user` in its
   actual session. The other workstation's reported suffix `-1006` is insufficient;
   do not copy this laptop's SID. Record `whoami /user` in the owner session too.
2. The installation owner authorizes that specific user in the existing
   `settings\paths.toml` handler table. For managed background operation:

   ```toml
   [handler]
   launch_mode = "external"
   reporting_client_sids = ["S-1-5-21-<machine-part-1>-<machine-part-2>-<machine-part-3>-<user-RID>"]
   ```

   The string above is a substitution template, not a valid literal SID. Use the
   exact `whoami` result. Configuration accepts at most 16 explicit user SIDs;
   listener startup resolves each as a Windows user, rejecting groups and
   unresolvable accounts. Do not duplicate the `[handler]` table. The reporting
   endpoint also works with on-demand hosting once an owner has started the host;
   reporting clients themselves never start it.
3. Apply a live authorization/configuration change through the installation's
   supported owner-account maintenance and restart route. Stop/drain the existing
   runtime before editing its shared configuration, then start from the same
   installation and confirm readiness. Follow the shipped Windows startup guide;
   do not launch a second server or edit the live config beneath running workers.
   No such live change or restart is performed or requested by this diagnosis.
4. The reporting account needs read/execute access to the installed runtime and
   package, read access to the shared config and source/review files actually
   requested by a report, and write access to its chosen output/journal folders.
   Stored-record RPC does not require granting the client write access to SQLite,
   service controls or runtime settings. File access and named-pipe authorization
   are separate; an SID grant does not override a managed session's restrictions.
   Missing source evidence must remain explicit.

From the **owner's** ordinary PowerShell, the reported installation's checks are:

```powershell
$bundle = 'C:\Users\Nathan\Documents\ck3chronicle-use\ck3c-v74-r3'
& "$bundle\ck3chronicle.cmd" --config "$bundle\settings\paths.toml" handler-status --format json
& "$bundle\ck3chronicle.cmd" --config "$bundle\settings\paths.toml" report-single latest --handler-access control --output "$bundle\data\reports\owner-b03" --log-dir "$bundle\data\reports\owner-b03-journal"
```

These refer to the reported r3 installation, not permission to replace it with
r5. Select a fresh output directory if that name exists. An external host must
already be ready. For the **authorized reporting account**, use that same
installation/config and `--handler-access reporting`, with output and log
directories writable by that account. For example, after setting `$bundle` above:

```powershell
& "$bundle\ck3chronicle.cmd" --config "$bundle\settings\paths.toml" report-single latest --handler-access reporting --output "$bundle\data\reports\reader-b03" --log-dir "$bundle\data\reports\reader-b03-journal"
```

A non-starting reporting probe, run using that installation's `runtime\python.exe`
with `-I -B` and a saved Python script, is:

```python
from pathlib import Path
from ck3chronicle import config
from ck3chronicle.pipeline.request_handler import HandlerClient

config.configure(Path(r"C:\Users\Nathan\Documents\ck3chronicle-use\ck3c-v74-r3\settings\paths.toml"))
client = HandlerClient(config.watcher_settings().database, access="reporting")
print(client.inspect(timeout=2))
result = client.result(client.submit("list_runs", {"limit": 5}), timeout=60)
print(result)
```

`present` plus handler `ready` establishes accessible readiness; a `COMPLETED`
read establishes actual admission/execution. `absent` may mean disabled reporting
or no host; `inaccessible`/WinError 5 means access was denied. Neither warrants
fallback to control. Other uncertain states retain their actual error/stage.
An identity mismatch requires checking the selected installation/config with the
owner, not having the reporting account stop the runtime.

## Genuine evidence

Fresh local check used the already running r4e installation and existing exact
SID grant `local agent SID ending in -1005`, under
`CodexSandboxOffline`. No configuration grant was added.
At 23:30 HKT, control inspect returned `inaccessible`, WinError 5, `open_pipe`;
reporting was present/ready. All **21 reads completed**: list five Runs, then
get Run / diagnostics / playset / review metadata for each. Runs:
`20261119-GE8HGO`, `20261115-WT65HJ`, `20261115-BMT92H`,
`20261113-XL2ZLV`, `20261112-O4N9WD`.

Before/after observations and every request reference use handler instance
`31fc9fe7e9f945e59bb44afe1dfebb71`, PID 43888, worker 14272. Application/config
identity matches the client. Evidence is retained under
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\pipeline-b03-20261119\`:
`probe.py`, `live-read-evidence.json` (account, identity, observations, request IDs,
statuses and result hashes), and `source-correspondence.json`.

The four request-handler/control-transport/reporting-transport/database-handler
modules are byte-identical in r4e, current source and the installed Action 6a
candidate. Current and candidate config.py match; r4e's full config.py differs.
This is transport correspondence, not whole-application equivalence.

The initial evidence helper selected the wrong parent directory and failed with
missing config before any connection; its path was corrected. The successful
evidence has `complete: true` and 21 actual COMPLETED outcomes. No fabricated
histories, mock clients, injected failures, ingestion or lifecycle changes were
used. Reading an active runtime does not establish an unchanged database hash.

Earlier genuine owner-control versus reporting result comparisons are preserved
in [the October access handoff](HANDLER_REPORTING_ACCESS_20261020.md): isolated
cross-account reads on 20 October and 21 matching live reads on 21 October.
The retained `live-r4c-acceptance.json` still records that dated comparison. They
are historical evidence, not a fresh owner-side comparison for today's Runs.

## Receiving and remaining limits

Consumed Reporting CMT-615; sent fresh evidence and route findings on TREK-20
CMT-616. Reporting owns its current candidate rendering/diagnostic disposition.
L&D should incorporate the account-specific instructions and update B03 with
these limits, rather than describe control denial as handler failure.

The other workstation's full SIDs, original direct-inspect command, pipe ACL and
raw remote output have not been independently obtained. A34/I06 are attributed
worksheet evidence from the supplied completed worksheet in Downloads. A fresh
owner-side comparison, remote authorized reporting success, r5 distinct-account
acceptance and final release acceptance are not established here. No new Pipeline
repair or wheel is needed on the evidence currently available; return any actual
failure of the supported route with its selected access, installation/config,
account SID, observation and request outcome.
