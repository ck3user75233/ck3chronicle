# v74 Windows package — 11 November 2026

## Owner-reported distribution defect - 12 November 2026

The r2 package is not ready for fresh-machine distribution: Owner reports a
Windows copy/path failure and obsolete semantic-projection source. Inspection
finds 201-character archive paths (295 in the delivered local extraction) and two
retired projection generators in historical Learner wheel data. Current v74 does
not import the retired projection runtime. [Diagnosis and repair boundary](V74_WINDOWS_PACKAGE_DEFECT_20261112.md).
Pipeline TREK-9 receives the wheel-content/layout correction; L&D TREK-10 is
reopened for outer packaging and actual copy verification. TREK-16 remains open.
Prior hash/runtime evidence remains valid within scope; no fixed ZIP is claimed.
No retained release or production data was altered.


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

[Download ZIP](../../.ck3chronicle/retained-releases/windows-v74-20261111-r2/ck3chronicle-v74-win-x64-r2.zip) · [SHA-256](../../.ck3chronicle/retained-releases/windows-v74-20261111-r2/ck3chronicle-v74-win-x64-r2.zip.sha256) · [Fresh-machine instructions](../../.ck3chronicle/retained-releases/windows-v74-20261111-r2/START-HERE.txt).

One verification attempt began before assembly completed and found no manifest. It was rerun after successful build completion; all final checks passed. No product repair was needed.


L&D resumed TREK-10/11/16 under the Owner's launch continuation. The final
combined application is packaged with its matching manual and existing notices.
Local package receiving passes. Actual ordinary-Windows observations below
remain open on TREK-16; this is not Owner acceptance or production activation.

Pipeline receipt is **TREK-9 CMT-430**; Watcher named consumption is **CMT-431**
on TREK-19 and Reporting documentation consumption **CMT-432** on TREK-20.
Package delivery/local receipt is **CMT-433/434** on TREK-10; manual delivery/local
receipt **CMT-436/437** on TREK-11. Both producer records are completed.
TREK-16 checkpoint **CMT-439** retains the actual Windows observations below.

## Exact deliverable

Artifact root: `.codex-tmp/ld-v74-20261111/` in this checkout.

| Item | Identity |
| --- | --- |
| [Windows ZIP](../../.codex-tmp/ld-v74-20261111/final/ck3chronicle-v74-win-x64.zip) | 21,529,931 bytes; SHA-256 `e8f8610270454b3a50984c3f04412032ba6ac58758c9e89c0752174437971104` |
| [Separate hash](../../.codex-tmp/ld-v74-20261111/final/ck3chronicle-v74-win-x64.zip.sha256) | Names that exact ZIP |
| Release manifest | SHA-256 `0edc2b5218ae9e7471fc0ca7d15d2e13603c60016b43503c265056ec110686e3`; 1,610 payload files |
| Pipeline input | TREK-9 CMT-425, unchanged wheel `f9b89cd4b5974a274dee9c9886d2828287b6097f1e775570a4ec634099a1f2dd`; 717 installed entries |
| Application source | `application-source-sha256:8ba22e6047344f06ee3f5f9c80e92900ae5f094983b955f7f0b4709b4c86e6cb`; display version 0.0.3 |
| Model | v74 `af67c265afaa6deda0cce90c`; manifest `57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925` |
| Manual | `manual-20261111-v74-r1`; 27 exact inputs, 177 checked links |

`plan-final.json`, frozen `source/packaging/windows`, `manual/`, `build.stdout`,
`final-checks.json` and the ZIP receipt retain the assembly inputs and checks.
The previously working Python, chardet, ripgrep and notice payloads are preserved.
The ZIP has no settings/data or runtime evidence. Setup creates folder-local
settings and data; existing explicit locations remain supported.

## Owning changes and input receipts

- GUI step 3 and text setup expose foreground/on-demand or managed/external mode.
  They call Pipeline's CMT-402 setup interface, preserve the saved choice and
  show commands for that choice. Registration and Start remain separate actions.
- `packaging/windows/startup.py` integrates CMT-393's exact recovery boundary:
  only unavailable Watcher/observer status, actual component lease, status reread,
  at most 65,536 empty/all-zero bytes, unique retained archive and re-observation.
  Held leases and other uncertain records remain protected; archive failure
  aborts. Handler status and intentional-stop inhibition are preserved.
- Manual receives CMT-421's 5 diagnostics / 3 whole mods / 20 files / 5 syntax
  files, complete selected-file inventories and shared `report.json`,
  `stored-records.json`, `reports.zip`. Installed commands replace the obsolete
  checkout-only direction. It documents early playset capture, one exit capture,
  stored definitions/values, startup/stop/restart and a genuine worked example.
- Pipeline/Watcher/Reporting application source is unchanged by L&D. Prior
  packaging/manual bytes are under `before/`; previous immutable releases and
  producer evidence remain intact.

## Receiving evidence

`verification.json`, `verification-public.json`, the two ranking checks and
`final-checks.json` record successful installed checks through public APIs.

| Observation | Actual result |
| --- | --- |
| Payload and archive correspondence | ZIP CRC, every archived byte, 1,610 manifest entries and all 717 application entries pass; notices preserved |
| Setup backend | Explicit external mode saved through the installed GUI backend; reopening returns it; repeat setup preserves exact TOML and genuine database bytes |
| Installed worked reports | Single QXFZGF and the G2Z7O9/QXFZGF/RG18N5 window with named HRT supplement pass through the shipped launcher |
| Stored evidence | 8,854 records, 110,406 classified occurrences, 12 present-NULL PARAMs and four native recovery emissions reconcile with the public handler |
| Whole-file syntax witness | `common/subject_contracts/contracts/kuzhu_warlord.txt`: 12 syntax occurrences rank the file; detail retains 44,199 whole-file occurrences |
| Shared output/defaults | Single/window 5/3/20/5, complete file/mod inventories, JSON/stored records and reports.zip pass |
| Data preservation | Source and copied genuine databases unchanged; report handler shutdown succeeds and endpoint is absent |
| Normal installed wrappers | Direct unregistered action plan: actual worker progress, Watcher graceful stop/restart, unchanged surviving handler/observer, genuine reads after stop; all wrapper exits 0 |
| Entry points and static checks | Verify.cmd and Open-Logs.cmd --no-open pass; Python/PowerShell parsing, scoped diff check and runtime logging ownership pass |

Worked installed reports are under
`final/ck3chronicle-v74-win-x64/data/local-check/reports/{single-example,window-example}`.
They are receiving evidence outside the ZIP. The report checks retain missing
source paths and unrepresented field forms; no fabricated history or source
ownership was introduced. Pipeline's browser evidence remains valid for the
identical Reporting payload; L&D did not repeat that browser exercise.

`wrapper-verification.json` records direct wrappers in the developer job
(`0x2800`), not Scheduler registration or independent console survival. The
local-check configuration has ingestion/retention disabled. CK3 was already
running; brief real attachment/stop does not establish a complete new lifecycle.
The exact CMT-393 producer evidence for the two genuinely damaged records is
retained at `.codex-tmp/watcher-status-recovery-20261106/verified-7a3yqe3s/results.json`.
L&D exercised normal status/start paths, not newly injected damaged records.
No synthetic/fault-injection test was added or executed.

A final shared-handoff whitespace check caught doubled CRLF introduced by the
documentation pointer writer. The writer was corrected to insert into preserved
original bytes, then the scoped check passed. No packaged payload changed from
this documentation-only correction.

## Remaining ordinary-Windows observations — TREK-16

The fresh read of Scheduler's root fails `0x80070003` as
`laptop-ktcgm1bt\codexsandboxoffline`. No registration was attempted after that
known access failure. `scheduler-access.json` records the result.

The [ordinary-session procedure](../../.codex-tmp/ld-v74-20261111/OBSERVE_MANAGED_ROUTE.md)
and `Observe-Managed-Route.ps1` target this exact extracted package's default
`settings/paths.toml` and `data/runtime`. Its independent copy of the three
genuine Runs is prepared with external mode, actual CK3 paths and enabled normal
ingestion. No workers or tasks were started for that route. The helper verifies
the exact package before each stage. Local-check evidence occupies separate
subfolders and does not change those default settings.

Still to observe against this package:

1. Actual wizard/Explorer display, repeat preservation and Open Logs in the
   ordinary account; backend receiving alone is not GUI observation.
2. Registration and real task settings/identities, scheduled Start/Stop/restart,
   intentional-stop persistence, trigger enable/disable, maintenance/removal.
3. Initiating-console and Codex closure survival, then a natural Windows sign-in
   without manual Start. Task XML and direct wrappers do not prove these.
4. Watcher ready before natural CK3 launch, early playset, one exit capture,
   actual stored Run/playset and a report for that same new Run.
5. Clean-machine installation or an explicit Owner disposition. This developer
   host cannot supply that observation. Prior C11 external evidence remains
   history; its missing stop journals and unknown exit-255 cause are not repaired
   by this package. C12/C13 valid receipts remain preserved.

The Owner has been given the prepared procedure while local receiving continues.
Do not mark these observations passed from elapsed time, lack of errors or
producer source checks. Runtime/packaging defects return to their actual owner.

## Prepared release, activation and rollback

The ordinary-session procedure contains the concrete release/activation sequence;
the installed [Windows guide](../user/WINDOWS_STARTUP.md) gives supported controls.
After final observations and the Owner release decision, distribute the exact
ZIP/hash and its included manual/notices. Before operational activation, inhibit
the old route, confirm graceful worker exits, preserve its installation/settings/
data, select the intended database/v74 pin through setup and verify the exact new
task targets. Do not change production from this receiving task.

Rollback preserves new Runs, captures and journals. Inhibit and stop the new
route, then restore the previous installation/configuration reference without
overwriting new data with an older snapshot. Keep v74 resources available; an
older application is not presumed to support new v2 NULL records. No production
selector/database edit, historical reingestion, Git publication or activation
has been performed here.
