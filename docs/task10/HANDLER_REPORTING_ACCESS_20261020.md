# Installed handler reporting access — TREK-9 repair

## Live r4c acceptance — 2026-10-21

Owner activation completed17:39 HKT. Receipt under the artifact base:
`activation-20261021T093843567262Z/activation.json`. All retired workers exited;
backup retained. Live Owner21 reads and managed21 reads match every operation,
argument and result SHA, same handler instance/process/worker/config/runtime.
`live-r4c-acceptance.json` records comparison and fresh present Watcher/observer.
Source probes: `reads-owner-control-20261021T093918892684Z.json` and
`reads-managed-reporting-20261021T094159269835Z.json`. Reporting consumer collect.py
now selects r4c with access=reporting; original preserved. No HTML regeneration,
console-closure or scheduled-route acceptance claim. Owner requested current-log
ingestion, delegated to the built-in ingest deduplication via prepared
`.codex-tmp/Ingest-Current-Log.ps1` in ordinary Owner context; execution pending.

## Replacement repaired in fresh r4c — October21

Owner explicitly directed Pipeline to repair the replacement's defect. R4b is
preserved and superseded for pending activation by fresh r4c, wheel SHA-256
`0c0afe6c8e4a459545345b70da088ce67fd71aafd44d4934339dd1161e144f8b`,
2,824,996 bytes. Only the owning `watcher_control.py` changes from r4b; source SHA
`c9e4530d3c57f48b133e341ec9bff0d78da209cd6352d4ab2640863cdb3ec9ac`.
Capture/ingestion semantics, cmd_watch, logging owner, handler access repair and
retained resources are unchanged. This repairs the replacement; no retired
installation or previously delivered wheel is patched.

Publication now retries transient Windows access/sharing failures within a
bounded deadline. More importantly, a version2 per-instance cleanup event
separates cleanup acknowledgement from status-file publication. Stop retains an
observation-only handle to that event before signalling the stop request, and
requires actual bound process exit0 as well as cleanup acknowledgement. Thus a
late status-file conflict cannot turn confirmed successful cleanup into a false
failure. Missing acknowledgement or nonzero exit still fails; status itself
remains non-starting. Additive result fields and version1 compatibility are in
WATCHER_RUNTIME_HANDOFF.md and PIPELINE_RUNTIME_REFERENCE.md.

Observed in installed r4c: 18 genuine reads match across control/reporting
endpoints; both Watcher and observer stop via the new event with actual exit0 and
successful final publication; same handler survives Watcher exit and returns
accepted get_run afterward; observer records both actual target exits; all three
test workers exit0 and copied database hash stays unchanged. Evidence under
`r4c/{artifact.json,combined-verification.json}`. Ordinary verification uses actual
processes and genuine two-Run storage, without injected errors, hangs, fabricated
histories, production database access or broad security changes. The logging
ownership checker passes. Persistent sharing denial, process failures and the
degraded-final-file warning path are code-reviewed and unexercised, not claimed
fault-test passes. The interfering process behind the original access error has
not been identified.

The new dormant installation is `watcher-runtime-r4c-access-20261021`, with the
same production database/model4ac4/retention and exact reporting SID1005 grant.
The specific confirmed-old-Watcher-exit continuation now targets r4c once prepared.
Old partial-maintenance evidence and markers remain intact. Live r4c access and
console-closure acceptance follow actual Owner execution; they are not established
by isolated tests. The earlier r4b continuation below is historical.

## Current partial activation and specific continuation — October21

The Owner's11:24 attempt correctly deferred while CK3 ran. Later attempts at15:49
and15:50 deferred for active play/accepted work. At15:53 HKT, attempt
`activation-20261021T075327075080Z` passed preflight and stopped the old Watcher.
The stop receipt has `request_accepted=true`, `exit_confirmed=true`, `exit_code=0`,
but `state=failed` because the final atomic state replacement raised WinError5
and the saved worker record remained `stopping`. The same-instance journal records
`watcher_cleanup_completed`, and the independent observer records its actual exit0.
This is a publication/control-result defect, not an unobserved process exit.

The Watcher is stopped. Handler/observer still run from r3; no replacement worker
has launched. Latest capture completed as `20261021-J619R6`, hash
`e988b2b57f23fb90844fa40218a0efe041c0fcb00464cfc283f8e8c09d54cb7c`.
The failed attempt and maintenance marker must remain immutable. Its exact stop
receipt SHA is `2229d1c4c158ff6fa27b60998629c687444f42ce555ff4c47ed191f10d67874a`.

Prepared under the existing Owner activation authorization:

```powershell
& 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\Resume-Handler-Activation.ps1'
```

This is a specific continuation, not a replay of the original command. It requires
the exact partial-attempt marker/stop hash, old creation-bound Watcher absence,
matching actual live handler/observer identities, no CK3, matching real stored Run,
and both cleanup and observer exit records. It retains the raw failed API outcome
and writes a reconciliation receipt before finishing handler/observer stop,
quiescent backup and new independent launches. A second continuation marker stops
blind retries. An observer final-publication failure is likewise only reconciled
when its actual bound exit0, accepted stop and same-instance intentional-stop
journal are present. No force kill or state-file fabrication is used.

Helper revision4 syntax passes; ordinary Owner execution remains pending. The
underlying Watcher/control publication defect is returned on TREK-18. The immutable
r4b wheel and installed sources are unchanged; this continuation does not claim
that defect repaired or final launch acceptance. Prior helper revision3 is retained
under `activation-helper-v3/`. Earlier awaiting-execution/unchanged-live statements
below are dated history superseded by this actual partial-maintenance evidence.

2026-10-20. Pipeline continuation under the Owner's reporting-access defect.
The live r3 installation has **not** been changed or restarted. Reporting access
to that installation remains blocked from the managed account. The prepared r4
repair is an intermediate candidate, not an activated or final launch artifact.
The current candidate is **r4b**, wheel SHA-256
`e1bdaf2a547442457db75476850c6168891f9015f3f273eb30690ee3e05543d2`,
at `.codex-tmp/pipeline-handler-access-20261020/r4b/application/ck3chronicle-0.0.3-py3-none-any.whl`.

R4b is 2,824,340 bytes. All 627 source/wheel/installed payloads authenticate,
and all 453 retained resources match r3. Installed verification passed 18 genuine
public reads through both endpoints, same handler/worker, normal exit 0 and an
unchanged database hash. Isolated cross-account acceptance subsequently passed;
live activation and live managed reporting acceptance remain open.

**Cross-account acceptance passed, 20 October 2026 23:43 HKT:** ordinary Owner
SID1002 launched the unchanged installed r4b candidate, and the actual managed
SID1005 client completed nine public reads through `access="reporting"`. Owner
control reads and managed reporting reads matched for every operation/result hash
over the two genuine retained Runs. Both observed instance
`875e695c21a74b5c9fd598c8f7b24024`, creation time `1792510989906786700`,
PID56028 and serial worker30200 (historical test identities only). Application
SHA `1f599663ad2968f2c80c3cb6c0b1ba431c8cd204d5701a95c4855afe76298e25`
and parsed-config SHA `d93c502fe44ca5f4a507965f33766d56bd4060d9a7b14ea2df7c81f7c935d4e0`
matched across accounts. The Owner helper gracefully stopped its host, confirmed
actual exit0 and absent endpoint, and verified the copied database hash unchanged.
No Watcher, observer or ingest was launched by this test.

Evidence under `.codex-tmp/pipeline-handler-access-20261020/`:

- `reads-owner-control-20261020T154312185098Z.json`
- `reads-managed-reporting-20261020T154348836937Z.json`
- `cross-account-20261020T154309890338Z/result.json`

This replaces the earlier pending isolated cross-account case below. It proves
the intended managed context can use an explicitly authorized Owner-hosted
reporting endpoint. It is not live five-capture acceptance; live r3 is unchanged.

**Owner-shell baseline received, 20 October 2026 21:44 HKT:** the ordinary
`nateb` account completed all 21 public reads against live r3 (list five Runs,
then get/diagnostics/playset/review metadata for each). Saved evidence is
`.codex-tmp/pipeline-handler-access-20261020/reads-owner-control-20261020T134405381574Z.json`.
Application/config identity matched the intended installed r3, and the same
creation-bound handler instance `ab74c1ddab1e4dce8b6497b98775cfad` and worker
31020 were observed before and after. This resolves the pending fresh Owner
comparison; it does not restore managed access or activate r4b.

## Established cause and test gap

At 11:30:54 UTC, the installed r3 public `inspect` and `list_runs` reproduce
`inaccessible` / WinError 5. The exception originates in `CreateFile` requesting
`GENERIC_READ | GENERIC_WRITE`, before message-mode selection or any request
acceptance. No SQLite query was issued by this failed submission.

The actual pipe server PID obtained through a metadata-only handle matches the
fresh independent observer's creation-bound handler identity. That handler token
belongs to `LAPTOP-KTCGM1BT\nateb`, SID
`S-1-5-21-161855454-2107645135-2447276469-1002`. The managed client is
`LAPTOP-KTCGM1BT\CodexSandboxOffline`, SID
`S-1-5-21-161855454-2107645135-2447276469-1005`. Both tokens have medium integrity
(`S-1-16-8192`) and elevation 0.

The pipe's actual owner/group/DACL, obtained without requesting data access or
changing any permission, is:

```text
O:S-1-5-21-161855454-2107645135-2447276469-1002
G:S-1-5-21-161855454-2107645135-2447276469-1002
D:(A;;FA;;;SY)(A;;FA;;;BA)
  (A;;FA;;;S-1-5-21-161855454-2107645135-2447276469-1002)
  (A;;FR;;;WD)(A;;FR;;;AN)
```

The reporting user has no write grant. The installed Python AF_PIPE listener
passes a null security descriptor to `CreateNamedPipe`. This is the documented
Windows default: creator/System/administrators full access and Everyone/anonymous
read access. A request/response protocol needs permission to write its request
even when the application operation reads stored records.
[Microsoft's named-pipe security contract](https://learn.microsoft.com/en-us/windows/win32/ipc/named-pipe-security-and-access-rights)
also warns that generic write includes server-instance creation permission.

This establishes a cross-account endpoint authorization defect. It does not show
database corruption, handler absence or elevation mismatch, and does not establish
whether additional managed-client restrictions would remain after an authorized
integration is installed. The live independent observer continues to report the
same handler ready; that is indirect evidence, not a successful managed public
connection.

Yesterday's r3 and L&D ordinary tests launched their server and clients under the
same managed account. They established ordinary API/lifetime behavior in that
context, not Owner-server to managed-client access. The later Owner activation
changed the creating account and therefore the pipe ACL. The cutover history also
records the inverse denial against the former sandbox-created handler. Existing
passes are retained with this missing acceptance dimension made explicit.

## Owning repair

`HandlerUnavailableError(RuntimeError)` retains `observation`, `state`, `access`,
`details` and `winerror`. `inspect` adds `error_details` containing
`exception_class`, `winerror`, `errno` and transport `stage` on observed failures.
Existing version-1 state/error/handler fields remain. Only an actually absent
control endpoint suggests independently starting the configured handler.
Inaccessibility and uncertainty explicitly prohibit advising a replacement.
The actual denied live endpoint exercised the repaired source:
WinError 5 / `open_pipe`, no acceptance or child launch.

The access repair is opt-in:

```toml
[handler]
launch_mode = "external"
reporting_client_sids = ["S-1-5-21-161855454-2107645135-2447276469-1005"]
```

The production config is unchanged. This exact machine-specific user SID is a
proposed authorization, not a general default. Configuration accepts at most 16
explicit account SIDs; startup resolves each as a Windows user, rejecting groups
and unresolved identities. No account discovery silently grants access.

One additional local named-pipe endpoint, `<normal-handler-pipe>-reporting`, is
owned by the **same handler process and serial database worker**. It is disabled
when the list is absent/empty. It binds exclusively before opening SQLite, rejects
remote pipe clients, and grants only explicitly listed users client access
`0x12019b`. This omits `FILE_CREATE_PIPE_INSTANCE`; no Everyone, Users, anonymous
or sandbox-wide group grant is added. The normal control pipe remains unchanged.
Owner, System and administrators retain maintenance access to the new endpoint.

Server dispatch permits only inspect/hello, submission of existing
`READ_OPERATIONS`, and retrieval of read-operation results. It rejects shutdown,
ingest and retrieval of non-read request results. Client-side checks are additional
convenience, not the authorization boundary. No broker, alternate database owner,
ingestion process, recovery loop or repeated export workflow is introduced.

The public client explicitly selects the reporting endpoint:

```python
from pathlib import Path
from ck3chronicle import config
from ck3chronicle.pipeline.request_handler import HandlerClient

config.configure(Path(r"C:\ABSOLUTE\INSTALLATION\settings\paths.toml"))
client = HandlerClient(config.watcher_settings().database, access="reporting")
observation = client.inspect(timeout=2.0)
reference = client.submit("list_runs", {"limit": 5})
result = client.result(reference, timeout=30)
```

Use that installation's `runtime\python.exe` and package. Both accounts use the
same absolute config and application identity. Reporting clients **never** start
a host, including when launch mode is on-demand; there is no automatic fallback
to the control pipe. Control clients keep `HandlerClient(database)`. Changing only
a live client's source/config would break identity matching and is not deployment.

## Evidence and acceptance

Task artifacts are under
`C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-handler-access-20261020`.

| Evidence | Meaning |
| --- | --- |
| `diagnosis-20261020T112907783230Z.json` | Genuine installed denial, exact traceback, both token identities, fresh observer status. Initial named-security query returned WinError 87; preserved as a diagnostic-method error. |
| `diagnosis-20261020T113054936366Z.json` | Correct handle-based security query: actual ACL, pipe server PID, creation-bound token identity, repeated genuine denial. No ACL mutation. |
| `source-denial.json` | Actual live denial through repaired owning client source; structured OS/stage reason and accurate fail-closed exception. |
| `live-authentication.json` | Fresh r3 wheel and all installed payload authentication. |
| `genuine-input.json` | Existing two-Run Task10A.1 database copied from retained r3 verification; no production DB copy/query or fabricated history. |
| Root `artifact.json` / `installed-verification.json` | Initial r4a (`213bbde2…e5a13c`), preserved failed ordinary verification. Not delivered for use. |
| `source-check/installed-verification.json` | Repaired source: all 18 genuine public reads through both endpoints compare equal; two Runs, same handler/worker, shutdown 0 and unchanged database. |
| `r4b/artifact.json` | Current wheel hash, full source/wheel/installed correspondence, retained model/Learner/backend/dependency pins. |
| `r4b/installed-verification.json` | Current installed ordinary verification result, including actual outcomes and cleanup. Cross-account proof remains separate. |
| `read_probe.py` | Reusable non-starting acceptance probe for either account, retaining request references/result hashes for the five required operations. No report export, ingestion, service control or direct SQLite. |

No controlled faults, denied-operation injection, hangs, task termination, new CK3
capture or retention/reingestion test is claimed. Server authorization branches
are code-reviewed; genuine normal reads and the naturally occurring r3 denial
are the execution evidence. Cross-account acceptance of the new endpoint used
an ordinary Owner-session host and a managed client using the same new installation,
as recorded in the later result above.
The fresh Owner-shell r3 comparison was subsequently received as recorded above;
the Owner-side observer was not substituted for it.

Initial r4a ordinary reads exposed WinError 996 in the new reporting accept loop
after successful list/get operations. The actual failure is retained in its
handler fault log and verification JSON. It was not injected. The repair checks
the wait result and uses waiting `GetOverlappedResult`, matching
[CPython 3.12's listener completion](https://github.com/python/cpython/blob/v3.12.14/Lib/multiprocessing/connection.py).
It also checks the shared thread-failure flag after the main exit wait, preventing
a simultaneous graceful shutdown request from concealing an already recorded
background failure as exit 0. The initial host actually exited 0 during verifier
cleanup; this is disclosed as a repaired failure-exit race, not a passed failure
outcome. No synthetic exception was introduced to retest that branch.

## Remaining authorized-boundary decision

The proposed repair requires authorizing the specific reporting account and
performing full maintenance to replace all runtime workers coherently. The earlier
Pipeline assignment expressly separated production stop/start/configuration/
activation, and this bug report forbids bypassing managed policy or broad pipe
access. Neither source work nor this document silently grants that production
authority. An ordinary Owner context is also necessary because this managed
session cannot act as that account.

The read-only Owner comparison against existing r3 is now complete. Its original
invocation is retained for reference:

```powershell
$root = 'C:\Users\nateb\Documents\ck3chronicle'
$install = "$root\.ck3chronicle\installations\watcher-runtime-r3-20261019"
& "$install\runtime\python.exe" -B "$root\.codex-tmp\pipeline-handler-access-20261020\read_probe.py" --installation $install --access control --label owner
```

For approved maintenance: inhibit automatic starts/recovery; obtain fresh bound
identities; gracefully stop Watcher; explicitly stop and confirm the shared handler;
allow observer to record both exits, then stop it; verify every worker/launcher
exit. Preserve old installations and evidence. Select a fresh immutable r4
installation/config retaining the production database, roots, model `4ac4…` and
retention settings, with only the explicitly approved reporting-user grant added.
Start handler/observer independently through the actual supported Owner route,
then Watcher. No force-kill fallback or second handler is permitted.

Run `read_probe.py` from the Owner shell (`--access control --label owner`) and
managed context (`--access reporting --label managed`) using that identical new
installation. Match handler instance/process/creation time, runtime/config identity
and real Run result hashes; record the same serial worker and absence of duplicate
writer/ingestion caused by the probe. Then update the reporting builder's one client
construction to `access="reporting"` and return these exact instructions/evidence
on TREK-9. Until those observations pass, do not label the five-capture report current
or claim reporting access restored.

Separate pre-existing items remain: L&D setup-mode input CMT-263, reviewed final
TREK-17 model input (still CMT-238), final launch wheel/receipt and TREK-16 scheduled
environment acceptance. This repair does not close or substitute for those tasks.

## Current installed r4b result and concrete next observation

R4b passed all 18 ordinary read comparisons for genuine Runs
`20261008-QE9JN9` and `20261008-VZP1CG`. Both endpoints reported instance
`6e4d5390c8fa432886f31f6db8bba0f6`, PID 28212 and serial worker 55048
(historical test identities only). All task-started handlers exited normally;
no Watcher/observer or ingestion process was started by these checks. The copied
DB stayed `b9fb795d488d2245d21c1c6b6ed2e9ae4f93acc1a59d38f04b35dbe303f0019d`.
Runtime logging ownership passes. Reporting authorization rejection branches
remain code-reviewed, not injected. The genuine r3 denial is observed.

The isolated candidate selects existing model `2b12932103f3a3111a4e1880`, manifest
`02c70654c3ffa9678df80108985206a12c92bb67b0c36311fbec393b329e1505`;
Learner `2ec4b671428a75de65c0ccd614b3bf15e04fdb83444689821d71864c2caaf485`,
Python 3.12.14 and chardet 7.6.0 remain pinned in `r4b/artifact.json`.
Production still selects model `4ac4e8ee92346e6d14eacfbf`.

Before production maintenance, an ordinary Owner PowerShell can start the
isolated candidate over the copied genuine database (ingestion/retention off):

```powershell
$test = 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-handler-access-20261020\r4b\staged'
& "$test\runtime\python.exe" -I -B -X utf8 -m ck3chronicle.cli --config "$test\settings\paths.toml" handler-serve
```

Leave that isolated host running while Pipeline executes `read_probe.py` with its
private interpreter, `--installation` set to that exact folder,
`--access reporting --label managed`. From another ordinary Owner shell run the
same probe with `--access control --label owner`. Compare matching instance,
creation time, application/config identity and genuine result hashes. The Owner
then uses the same interpreter/config with `runtime-stop --timeout 30 --format json`
and retains actual host exit. This does not modify or stop production.
The restricted session cannot supply an Owner token or substitute same-account
success for this observation. No account impersonation or policy bypass is used.

For a single-command Owner check from any working directory, the prepared wrapper
is `.codex-tmp/Test-Reporting-Access.ps1`, invoking
`.codex-tmp/pipeline-handler-access-20261020/owner_cross_account.py`:

```powershell
& 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\Test-Reporting-Access.ps1'
```

It authenticates the unchanged r4b wheel and installed payloads, requires the
ordinary Owner account and isolated config with ingestion/retention disabled,
requires an absent isolated handler, then launches only that isolated host.
It runs the Owner public probe and prints READY. Pipeline then runs the managed
reporting probe against the same installation. The wrapper waits at most 15
minutes, compares actual instance/process/worker identities and all result hashes,
and gracefully stops its own host, confirming exit and unchanged copied database.
Evidence is saved under `cross-account-<UTC>/result.json`; no force-kill fallback.
These helpers are supplementary acceptance tools, not changes to the frozen r4b
delivery. Their syntax was checked and their cross-account execution subsequently
passed, including automatic graceful cleanup, as recorded above.

The prepared report consumes `.codex-tmp/last-five-report-20261017/collect.py`.
After approved live activation, select the new exact installation in `RUNTIME`
and add `access='reporting'` to its existing `HandlerClient` construction.
`r4b/reporting-client.patch` supplies those two edits for the proposed fresh
installation `watcher-runtime-r4b-access-20261020`. The patch is not applied,
that installation is prepared but inactive, and existing report files are unchanged.
The normal managed report builder is the consumer; the acceptance probe is not
a manual report-export workaround.

## Prepared production replacement — Owner authorized, ordinary-shell execution pending

**October21 preflight repair:** the first authorized activation attempt stopped
at its CIM CK3 inventory after20 seconds, before the maintenance marker or any
worker launch/stop. Evidence:
`.codex-tmp/pipeline-handler-access-20261020/activation-20261020T160421402641Z/failure.json`;
`activation_started=false`, `children={}`, no production activation marker.
Fresh public observation confirms the same old Watcher is present/idle and its
latest completed Run remains `20261020-12CC5J`.

The deployment helper now uses the installed public `watcher.find_process`
Toolhelp32 implementation for CK3 absence; its real read completed in0.094 seconds
with no CK3 found. The remaining deployment inventory also avoids CIM: native
.NET process images, Scheduler COM, and read-only service/startup registration
inspection. It counts all old/new runtime-interpreter processes except its own,
instead of relying on command-line suffixes. Unknown/denied observations still
fail closed. Source/package/runtime/config bytes are unchanged. Original helper
and manifest are preserved under `activation-helper-v1/`; syntax checks pass.
The same short activation command can be retried under the existing approval,
because the failed attempt never entered maintenance. Ordinary-shell execution
of the revised registration inventory remains an observation, not a claimed pass.

The Owner subsequently instructed **"Yes please activate it"**, authorizing the
exact prepared replacement and scoped production steps below. No repeat approval
is required. This supersedes the earlier awaiting-authority statements; it is not
an activation receipt. The managed session cannot impersonate the Owner or launch
under the demonstrated ordinary-session lifetime boundary.

Prepared one-command helper, usable from any directory in ordinary Owner PowerShell:

```powershell
& 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\Activate-Handler.ps1'
```

Keep CK3 closed during this operation. The wrapper calls `activate.py` using the
exact dormant r4b interpreter. Its helpers `activation_api.py` and
`activation_environment.ps1` live in the reporting-access artifact directory.
Syntax checks passed, and `activate.py --verify-artifacts` executed successfully
using the new interpreter, authenticating all prepared runtime files and loading
the unchanged selected production model without starting/stopping runtime workers.

The execution path observes Scheduler/service/startup registration and actual
workspace runtime processes. It requires the documented manual route and stops
before mutation if a registered automatic route is discovered. It refreshes all
process identities, CK3/capture state and the latest genuine completed Run through
the matching old public client. It then performs graceful stops, requires the old
observer's bound exit records, confirms quiescence, copies and authenticates the
database/sidecars and preserves watch/config evidence before independent starts.
The new public Owner probe and actual identities/progress are retained.

`production-activation-started.json` prevents replay once maintenance begins;
`activation-<UTC>/failure.json` describes any partial outcome. No automatic retry,
force-kill, alternate handler, database restoration or model substitution is used.
An `activation.json` receipt means live replacement plus Owner verification;
managed live acceptance and initiating-console closure observation follow.
The latest fresh pre-execution observation showed an idle Watcher, completed
Run `20261020-12CC5J`, accepted_pending0/scheduled0 and existing retry_waiting22;
the helper re-observes this state at execution and does not reuse those PIDs.

Fresh dormant installation:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\installations\watcher-runtime-r4b-access-20261020`.
Its private executable is `runtime/python.exe`; absolute configuration is
`settings/paths.toml`. No process has been launched from this installation.

Preparation receipt:
`.codex-tmp/pipeline-handler-access-20261020/activation-preparation.json`,
SHA-256 `60411d6032d9a6c322327b14ad4efaa692694ab7ce9c2f1778809ceb82e14a3b`.
All 627 wheel payloads and 1,480 copied runtime/dependency/resource files
authenticate. The unchanged r4b wheel is the CMT-277 intermediate artifact.
All 15 selected production-model files match live r3 exactly: package
`4ac4e8ee92346e6d14eacfbf`, manifest `839548e8c8143e01b63059848557dc94e9fe66f5e1924f6026442f7331a8ba9f`.

The candidate config file SHA is
`763d4cdaeec96cfa72cc19763858bef9a82ee5621baca3781a8a24a155e13a9b`.
Its parsed values match the existing live saved config except the one proposed
`handler.reporting_client_sids` entry for exact managed user
`S-1-5-21-161855454-2107645135-2447276469-1005`. Production database, capture roots,
selected model, enabled ingestion/retention, 30-day retention and 24-hour maintenance
are preserved. The live config is byte-identical to its authenticated prior hash.
Preparing this dormant file does not grant access to the live endpoint.

Concrete requested activation scope:

1. In the ordinary Owner launch context, refresh identities and confirm an idle
   CK3/capture boundary; prevent automatic starts/recovery for the maintenance
   interval using the actual installed route. Defer if CK3 is active.
2. Gracefully stop the bound Watcher, then explicitly drain/stop the shared handler;
   let the observer record exits before gracefully stopping it. Confirm actual
   process exits. Any timeout/partial failure stops the switch; no force-kill.
3. Preserve quiescent database/sidecars and configuration evidence. Activate the
   exact fresh r4b config/runtime through independent ordinary Owner launches of
   handler/observer/Watcher. Retain r3 and all received artifacts for rollback;
   never restore old database bytes over newer accepted work.
4. Run live public reads from both Owner control and managed reporting contexts,
   compare identities and genuine stored-Run results, verify a single intended
   serial writer and continued ordinary Watcher/observer behavior. Apply the
   prepared reporting-client patch only once the matching live runtime is ready.
5. Deliver exact live evidence and reporting instructions on TREK-9, obtain the
   required named receipts, and keep final model/launch/environment work separate.

The original Pipeline assignment separates production stop/start/configuration/
activation from source and isolated verification authority. The isolated test
alone did not grant production authority; the subsequent explicit Owner
instruction recorded above does.
