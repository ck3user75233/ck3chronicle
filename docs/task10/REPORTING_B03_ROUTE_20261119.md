# B03 Reporting route — TREK-20 / CMT-601

19 November 2026. Reporting continuation coordinated with Pipeline TREK-9
CMT-599/614/615. L&D owns acceptance consolidation on TREK-16.

## Disposition

The reported WinError 5 at `open_pipe` is consistent with the distinct account
attempting the owner-only control endpoint. It does not establish a failed
handler or a Reporting defect. The original remote command line is unavailable;
this is the issue register's attributed control-inspect observation, not a fresh
remote reproduction. No reporting SID allowlist was reported, so the separate
reporting endpoint would not be enabled under that configuration.

Pipeline subsequently located worksheet A34 (`handler-status`) and I06
(`HandlerClient(database).probe()`): both select control. Consumed CMT-616 and
[Pipeline's current technical handoff](PIPELINE_B03_ACCESS_DIAGNOSIS_20261119.md).
The standalone original inspect spelling remains unavailable.

Use `report-single` or `report-window` with `--handler-access reporting` for the
separately authorized account. Both already default to reporting and propagate
that choice through collection stages. No control fallback occurs. `runs`, the
general `report` command, and `handler-status` currently select control; they
are not substitutes for this distinct-account reporting route. The reusable
checkout tool `tools/reporting/run.py --config PATH single|window` supports the
same selection when run with the installed application's interpreter.

No Reporting runtime repair is indicated by the traced route. This handoff
fills the operating-instruction gap. Pipeline owns host configuration, identity
checks, transport and ACL diagnostics; L&D integrates these instructions into
the manual. Existing reporting defaults and outputs remain unchanged.

## Exact route for an authorized account

Use the running handler's installation and **same absolute configuration path**.
A copied configuration or another interpreter/application is not interchangeable:
admission compares application, interpreter, model-root and configuration identity.
Use the configured database; do not substitute a copied database to reach a live
handler. The pipe identity is derived from the normalized resolved database path.

Before live use, the installation owner must explicitly authorize the full Windows
user SID obtained with `whoami /user` in the intended reporting account. Pipeline's
supported host configuration is an entry in the existing `[handler]` table:

```toml
reporting_client_sids = ["S-1-5-21-<machine-part-1>-<machine-part-2>-<machine-part-3>-<user-rid>"]
```

The placeholder must be replaced with the actual full SID. Preserve the existing
launch mode and other settings. An empty/missing list creates no reporting pipe.
This is a configuration example, not a grant performed by Reporting. Any live
configuration change and maintenance/restart belongs to the separately authorized
owner/Pipeline procedure. Do not widen the control-pipe ACL.

Run in the authorized reporting account's PowerShell after the configured handler
is ready. Substitute the installation that actually hosts that handler:

```powershell
$install = 'C:\Users\Nathan\Documents\ck3chronicle-use\ck3c-v74-r3'
$python = Join-Path $install 'runtime\python.exe'
$config = Join-Path $install 'settings\paths.toml'
$work = Join-Path $env:USERPROFILE ('Documents\ck3c-report-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null
& $python -I -B -X utf8 -m ck3chronicle.cli --config $config report-single latest `
  --handler-access reporting --log-dir (Join-Path $work 'logs') `
  --output (Join-Path $work 'single')
$singleExit = $LASTEXITCODE
& $python -I -B -X utf8 -m ck3chronicle.cli --config $config report-window --latest 3 `
  --handler-access reporting --log-dir (Join-Path $work 'logs') `
  --output (Join-Path $work 'window')
$windowExit = $LASTEXITCODE
```

For same-Run acceptance replace `latest` with the actual resulting Run ID; keep
the command's output, stderr and exit code. These substituted remote paths have
not been executed here. `--log-dir` avoids requiring write access to the owner's
default runtime logging directory. Outputs must be new writable directories.
The reporting account also needs read/execute access to the installed runtime
and config, and read access to durable native review files returned by the
handler. A pipe SID grant does not confer filesystem permissions. Source-context
coverage depends on access to the captured playset's source paths; missing source
evidence remains a report limitation. Reporting never opens SQLite directly.

This non-starting public API probe reports the exact selected endpoint and
transport details without relying on the control-only `handler-status` command:

```powershell
@'
import json, sys
from pathlib import Path
from ck3chronicle import config
from ck3chronicle.pipeline.request_handler import HandlerClient
config.configure(Path(sys.argv[1]))
client = HandlerClient(config.watcher_settings().database, access='reporting')
print(json.dumps({'access': client.access, 'endpoint': client.address,
                  'observation': client.inspect(timeout=2)}, indent=2))
'@ | & $python -I -B -X utf8 - $config
```

The address is `\\.\pipe\ck3chronicle-database-<database-path-sha256>-reporting`.
Inspect success alone is not report acceptance: an actual report must pass
identity admission, read stored evidence and produce its outputs.

| Observation | Interpretation / next action |
| --- | --- |
| Reporting `absent`, WinError 2 | That endpoint was not found. Check exact database path, owner readiness and SID configuration; the report does not start a host. |
| `inaccessible`, WinError 5, `open_pipe` | Access denial, not absence. Check actual account, selected endpoint and owner authorization; do not start a replacement. |
| Identity mismatch | Use the handler's exact installed Python/configuration. Pipeline/owner handles any necessary maintenance. |
| Permission error naming a file | Check the named config, journal/output or review/source path permissions separately from pipe authorization. |
| Unresponsive/unavailable | Preserve the observation; it does not prove absence or justify replacement startup. |

## Evidence and limits

Local verification evidence is retained outside Git at
`.ck3chronicle/wip/reporting-b03-20261119/`. Verification uses the extracted r5
interpreter and installed application, an isolated copy of the genuine three-Run
6a acceptance database and its native review files, and the public handler.
No invented histories, mock clients, ingestion, live grants or live service
changes are involved. The local host and client use the same sandbox Windows
account; this cannot establish distinct-account acceptance on the other machine.

The first verification helper mishandled `handler: null` while the new host was
starting, then attempted cleanup before readiness. Its wait expired. The isolated
host was subsequently stopped through supported `runtime-stop`, which confirmed
`stopped`. This is a verification-helper error, not a product failure. Its evidence
is retained; the corrected helper uses a fresh `attempt2` directory.

`attempt2/verification.json` records the completed r5 check:

- `report-single 20261110-RG18N5`: exit 0, 92 stored records, 96 eligible
  occurrences and four native review emissions.
- `report-window --latest 3`: exit 0; genuine Runs G2Z7O9, QXFZGF and RG18N5,
  all dated 20261110; 8,854 stored records and 110,406 eligible occurrences.
- Exported Run, diagnostics, playset and review metadata match fresh public
  reads through both endpoints. Both reports preserve defaults 5/3/20/5 and
  produce HTML, report.json, stored-records.json and reports.zip.
- Before host startup, the actual report exits 1 with “reporting handler absent”,
  WinError 2 and owner-authorization guidance, explicitly saying not to start a
  replacement and that the request was not submitted. No report directory or
  replacement host was created by that command.
- The isolated host exits 0 after public shutdown; reporting endpoint is absent.
  Source and copied SQLite SHA-256 remain identical to the starting hash
  `6807b99b3f7fe825a59995cd47b60f77b319d6e27e881366013db9035fbf4889`.

This verifies stored collection and current output generation; it does not claim
fresh visual acceptance, complete source availability or unrepresented field
coverage. Raw stdout/stderr and per-stage logs are retained beside the receipt.

Pipeline CMT-616 separately supplies fresh actual cross-account access evidence
on the local **r4e** runtime: control denied at open_pipe, reporting ready, 21
COMPLETED public reads over five genuine Runs on the same host instance. Reporting
consumed that delivery and its technical handoff rather than duplicating live
reads. The transport modules match current source/6a, but the whole application
and config differ. This strengthens the access diagnosis without turning r4e
reads into r5 or remote rendering acceptance.

October's genuine cross-account evidence in
[Pipeline's access handoff](HANDLER_REPORTING_ACCESS_20261020.md) establishes that
earlier tested configuration only. It does not close B03 for this installation.
Pipeline's current disposition and L&D's actual authorized-account same-Run
observations remain distinct from Reporting's local result.
