# r10.01 reporting access · Pipeline delivery

30 November 2026, TREK-9. Windows Setup now resolves the local `CodexSandboxOffline` account and saves its full Windows user SID for the existing read-only reporting pipe. Both the workstation and the laptop identified their agent by that account name. Windows assigned different SIDs to them. Setup uses the installing machine's account database. It works when the person running Setup is the handler owner.

## Wheel for Launch & Distribution

TREK-9 checkpoint CMT-682 and delivery CMT-683 identify this wheel. Distribution has the build request on TREK-10 CMT-684 and manual instructions on TREK-11 CMT-685. Reporting has the command receipts on TREK-20 CMT-686. Workstation acceptance is requested on TREK-16 CMT-687.

| Item | Delivery |
| --- | --- |
| Base ZIP | `ck3c-v74-r10.zip`, SHA-256 `ff75fb2b9f6cdfbde0de655d70300c376d3edd3a94e9e13e6c936a4e4a293474` |
| Application artifact | [.ck3chronicle/wip/pipeline-r10.01/application/ck3chronicle-0.0.3-py3-none-any.whl](../../.ck3chronicle/wip/pipeline-r10.01/application/ck3chronicle-0.0.3-py3-none-any.whl) |
| Wheel SHA-256 | `182fcde3b811701392ff55f019b961de8fdac04e779e7d07f80040d13225e08a` (865,910 bytes) |
| Build input | [application-input-6b.json](../../.ck3chronicle/wip/pipeline-r10.01/application-input-6b.json), replacement for the `application` entry in the r10 input plan |
| Selected model | v74 `af67c265afaa6deda0cce90c`, manifest `57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925` |
| Dependencies | Existing r10 runtime, chardet, bundled tools and Windows system DLLs. No additional installer or Python package. |

All 178 wheel members passed the distribution installer's RECORD checks. Five Python files and RECORD differ from the r10 wheel. The Reporting modules, selected model and retained Learner match r10 byte for byte. [Installed member inventory and exact differences](../../.ck3chronicle/wip/pipeline-r10.01/wheel-verification.json).

## Setup and first reports

1. **Fresh settings.** In the owner's normal Windows session, run the extracted bundle's `Verify.cmd`, open `Setup.cmd`, confirm the CK3 paths and save. Keep the desired login preference and choose **Launch now** to report immediately. **Finish without launching** requires a later managed start or enabled login. For a new history, allow a real CK3 Run to finish processing. For retained history use the intended saved settings and database.
2. **Already saved settings.** Use the r10.01 installation with the intended settings selected. If that registered installation is active, the owner runs `.\Startup.cmd maintenance` and waits for success. This briefly pauses observation, ingestion and reporting. Reopen `Setup.cmd`, retain the paths, history and login preference, save, and choose **Launch now**. For custom settings pass the same `--config` path to each launcher. Setup merges the locally resolved SID with existing readers. On every subsequent start the handler reads the saved grant.
3. **Agent session.** Use the same installed launcher and settings as the handler. Run the following in an agent-writable working directory. Set `$cli` to the actual installation and `$run` to the desired stored Run ID, or use `latest` for the single report. The timestamp supplies fresh output directories. The first report needs a stored Run and the window selects up to three.

```powershell
$cli = 'C:\CK3\ck3c-v74-r10.01\ck3chronicle.cmd'
$reports = Join-Path $PWD ('ck3-reports-' + (Get-Date -Format 'yyyyMMdd-HHmmssfff'))
$journal = Join-Path $reports 'journal'
$run = 'latest'
whoami /user
& $cli report-single $run --output (Join-Path $reports 'single') --log-dir $journal
if ($LASTEXITCODE -ne 0) { throw "Single report exited $LASTEXITCODE" }
& $cli report-window --latest 3 --output (Join-Path $reports 'window') --log-dir $journal
if ($LASTEXITCODE -ne 0) { throw "Window report exited $LASTEXITCODE" }
```

Both commands use the reporting pipe by default. Open `report.html` in each directory. The CLI also returns the supplement, review appendix, ZIP and selected IDs. For acceptance with workstation Run `20261129-3AFLMM`, set `$run` to that ID if available. If it falls outside the latest window, use `report-window --run $run` to include it explicitly. Existing owner invocations with `--handler-access control` continue to work.

For the TREK-16 receipt, the agent can capture the exact endpoint and worker identity before and after the commands using the bundled interpreter. Set `$cfg` to the same settings as the reports. A ready observation contains the pipe address, access type, handler instance and worker ID.

```powershell
$bundle = Split-Path $cli
$cfg = Join-Path $bundle 'settings\paths.toml'
& "$bundle\runtime\python.exe" -I -B -c "import json, sys; from ck3chronicle import config; from ck3chronicle.pipeline.request_handler import HandlerClient; config.configure(sys.argv[1]); print(json.dumps(HandlerClient(config.watcher_settings().database, access='reporting').inspect(), indent=2))" $cfg
```

## Troubleshooting

| Observation in the agent session | Action |
| --- | --- |
| `reporting handler absent`, WinError 2 | Check the selected installation/config and whether its managed handler has started. A saved grant takes effect when the handler starts. |
| `reporting handler inaccessible`, WinError 5 | Record the printed reporting pipe, token, settings and OS error. Compare with `whoami /user` in the same agent shell. If the expected local user is missing from settings, the error supplies an exact PowerShell Setup command with the selected configuration and resolved account. The owner can run that command once during maintenance, then run `.\Startup.cmd update` and `.\Startup.cmd start` for the registered installation. If the token is already listed, check the active settings and session restrictions. |
| Setup cannot resolve its default agent user | Start the intended local agent and check its identity with `whoami /user`. If it uses another local account, use `.\ck3chronicle.cmd setup --reporting-user 'ActualLocalUser' --apply` against the intended saved settings during maintenance. The argument is the local user name from that token. An unresolved explicitly requested account prevents saving. |
| `ERROR [report journal]` with a filesystem path | Set `--log-dir` to a directory the agent can write. This error can occur before contacting the handler. |
| Filesystem error naming the report destination, or “Output directory already exists” | Choose a fresh `--output` path under an agent-writable directory. Existing output is retained. |

The listener's user-only ACL validation, client access mask, rejection of remote clients and read-operation allowlist retain their r10 behavior. The reporting client cannot start workers. The resolver uses Windows `NetUserGetInfo` on the local machine and validates the returned SID as a user. Up to 16 distinct authorized readers fit the existing configuration limit.

## Verification and receiving

The installed component tests used the r10 wrappers and runtime, the delivered wheel, and copies of genuine stored history. The local token was `CodexSandboxOffline`, SID `local agent SID ending in -1005`. The test host ran in a separate process under this **same Windows account**. Target-workstation and distinct-account hotfix acceptance remain open.

| Case | Result |
| --- | --- |
| No settings file | The shipped wizard backend previewed and applied with a genuine database selected. The packaged single and window commands returned 0 on the default reporting pipe. Explicit owner-control single returned 0. |
| Previously saved settings without readers | The r10 launcher created the settings. Before configuration, a real absent pipe produced exit 1, WinError 2, address, actual token and exact enrollment command. r10.01 Setup applied the grant. Every other parsed setting matched. An explicit repeat preserved the settings file hash. |
| Genuine reports and restart | Single selected `20261110-RG18N5`. Window selected `20261110-G2Z7O9`, `20261110-QXFZGF` and `20261110-RG18N5`. Both ran again after the saved-settings handler restarted without another Setup. The receipts include actual commands, exits, reporting addresses, before/after ready observations, output paths, readable file hashes and ZIP integrity checks. Source and copied history retained SHA-256 `6807b99b3f7fe825a59995cd47b60f77b319d6e27e881366013db9035fbf4889`. Workstation Run `20261129-3AFLMM` was absent from this history. |

[Fresh settings receipt](../../.ck3chronicle/wip/pipeline-r10.01/fresh/verification.json) · [Saved settings and restart receipt](../../.ck3chronicle/wip/pipeline-r10.01/saved/verification.json) · [Pre-enrollment agent diagnostic](../../.ck3chronicle/wip/pipeline-r10.01/saved/before-enrollment.stderr).

The wizard backend also created an empty first-use database and saved the same grant with no database override. In a separate PowerShell check against the genuine history, the documented `report-single latest` and `report-window --run 20261110-RG18N5` both returned 0 and produced readable reports for that Run. [First-use Setup](../../.ck3chronicle/wip/pipeline-r10.01/empty-first-use/apply.json) · [Reporting endpoint observation](../../.ck3chronicle/wip/pipeline-r10.01/first-report/ready.json) · [Single result](../../.ck3chronicle/wip/pipeline-r10.01/first-report/single.json) · [Window result](../../.ck3chronicle/wip/pipeline-r10.01/first-report/window.json).

Reporting owns consumer verification on TREK-20. L&D receives the wheel on TREK-9, builds the r10.01 ZIP on TREK-10, and replaces the first-report control example and related guides on TREK-11. Publish the exact ZIP filename, SHA-256, extracted Verify result and workstation steps with that delivery.

TREK-16 covers the actual separate workstation agent, fresh and saved settings, and repetition after normal enabled Windows login without enrollment. Capture the agent token, actual commands, endpoint, exits, selected IDs and readable artifacts. Capture owner-side managed status and worker progress before and after. Here the processes exercised only the external handler. The r9 Setup matrix and r10 enabled-login observation keep their original scope. Disabled-login observation is separately outstanding. [Workstation acceptance record](LD_ALPHA_ACCEPTANCE_6C_20261116.md).
