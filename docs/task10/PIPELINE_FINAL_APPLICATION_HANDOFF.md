# Final combined launch application — 11 November 2026

Pipeline TREK-9 combines Reporting **TREK-20 CMT-419** with the received v74,
Watcher early-playset/exit capture, setup and runtime-control implementation.
This is the application delivery for L&D TREK-10/11/16 to package and receive.
Owner acceptance, the Windows distribution and operational activation remain
separate. The [early receiving application](PIPELINE_V74_RECEIVING_HANDOFF.md)
remains intact as the reference for CMT-403/404/405 and setup CMT-402.

## Exact application

Artifact root:
`C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-final-20261111`.
Paths below are relative to that root unless stated otherwise.

| Artifact | Identity |
| --- | --- |
| `application/ck3chronicle-0.0.3-py3-none-any.whl` | SHA-256 `f9b89cd4b5974a274dee9c9886d2828287b6097f1e775570a4ec634099a1f2dd`; 3,380,848 bytes |
| Application source revision | `application-source-sha256:8ba22e6047344f06ee3f5f9c80e92900ae5f094983b955f7f0b4709b4c86e6cb` |
| `source.zip` | SHA-256 `be627d39e74daedd324048e411af532365077d4f7eefcef77890fca4bde2b08e`; 724 frozen input files |
| Default model | v74 `af67c265afaa6deda0cce90c`; manifest `57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925` |
| Retained learner | `697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b`; manifest `eef3a57f551126f898c1952826149cfea263908fc62e1630840853d3ea6fa29c` |

Display version remains **0.0.3**; use the wheel hash, not that version alone.
Consume this wheel for the final Windows build. `artifact.json` identifies all
717 installed wheel entries, their hashes/source correspondence, the dependency
wheel and resource pins. `source-pins.json`, `build_final.py` and `source.zip`
retain the exact build inputs and recipe; generic checkout packaging selectors
are not a substitute for this frozen composition. `delivery-manifest.json`
authenticates the wheel, evidence, checks and current technical references.

Reporting's ZIP `19baafcab730b990bd092012dd414d39aab986434ca55ab4a71c8634b3b66328`
and manifest `5e20b4cbb8489fb7b256e20aaaf3d020deb7f240c88645061e0e250f111d8dce`
authenticate all 66 delivered files. The cumulative `cli-task10f.patch` applies
exactly to the early frozen CLI and produces the delivered CLI snapshot.
Only `_register_reporting` and `main` change in that shared file. Sixteen existing
source/resource files change and five are added; all are reporting or its CLI
wiring. Every other early application, learner and resource input is unchanged.
The application and learner source also match the checkout at receiving time.
Exact evidence: `integration-authentication.json`, `checkout-correspondence.json`
and `final-correspondence.json`. No component implementation repair was needed.

## Installed reporting and worked example

Installed interpreter: `installed/runtime/python.exe`.
Disposable receiving configuration: `acceptance/paths.toml`.
The latter points to a byte-for-byte copy of CMT-405's genuine database and native
review files. All diagnostic, Run and playset reads use the public handler.
No ingestion or model replay is used for this verification. Processing lineage
remains descriptive; stored definitions and slot values supply report rendering
and queries.

| Genuine stored Run | Records | Classified occurrences | Native review emissions |
| --- | ---: | ---: | ---: |
| `20261110-G2Z7O9` | 4,785 | 9,891 | 0 |
| `20261110-QXFZGF` | 3,977 | 100,419 | 0 |
| `20261110-RG18N5` | 92 | 96 | 4 |

Each Run has an installed `report-single` output under `acceptance/single-SUFFIX`.
The installed `report-window` worked example is `acceptance/window-v74/report.html`,
with `supplement.html`, `review-appendix.html` and `reports.zip`. It contains the
same three Runs and a named **Holy Roman Triumph Continued** addendum. Each
report includes `report.json`, `stored-records.json` and retained source evidence.

Both commands use the shared layout and default to **5 diagnostics, 3 whole mods,
20 files and 5 syntax files**. Ranking checks independently reconcile complete
selected-file and whole-mod case sets, message/count totals and actual provider
attribution. The genuine QXFZGF witness
`common/subject_contracts/contracts/kuzhu_warlord.txt` ranks with **12 syntax
occurrences** while its expanded inventory contains **44,199 classified
occurrences**. Native bodies remain complete and separately counted.

The public-handler reconciliation covers all **8,854 records / 110,406 classified
occurrences**, **12 present-NULL PARAM records**, **47 absent fields** and the four
native emissions. Typed raw spellings/source spans, syntax queries, rendering,
Run metadata and ordered playsets reconcile. The installed ordinary `report`
command additionally exports the 12 NULL records to JSON, text and HTML.
Single-report commentary re-rendering passes using retained report evidence.

All four outputs pass browser complete-message/full-file/unique-anchor checks,
with desktop and mobile screenshots, using local Edge. This is application report
verification on the developer host, not final Windows distribution acceptance.
Reporting's original recent PFPHD4/five-Run worked examples and their disclosed
freshness limits remain in the [producer handoff](REPORTING_FILE_FOCUS_HANDOFF.md).

Receiving command pattern, using absolute paths beneath the artifact root:

```powershell
$appRoot = 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-final-20261111'
$appPython = Join-Path $appRoot 'installed\runtime\python.exe'
$appConfig = Join-Path $appRoot 'acceptance\paths.toml'
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig report-single 20261110-QXFZGF --handler-access control --output (Join-Path $appRoot 'my-single-report')
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig report-window --run 20261110-G2Z7O9 --run 20261110-QXFZGF --run 20261110-RG18N5 --mod 'Holy Roman Triumph Continued' --handler-access control --output (Join-Path $appRoot 'my-window-report')
```

Use a new output directory. `control` honors the receiving config's on-demand
handler mode; `reporting` requires the separately configured reporting endpoint.
No report command stops a handler. The completed receiving exercise stops its
own disposable handler normally and verifies absence; the source and copied
database hashes remain unchanged.

Evidence: `verification.json`, `verification-public.json`,
`verification-window-public.json`, each output's `ranking-verification.json`,
`browser-*/browser-verification.json`, and retained command stdout/stderr.
`verify_installed.py` runs the delivered checker logic with only its checkout
consumer loader removed, so imports resolve to the installed wheel; adapted
copies are under `checks/`. Runtime logging ownership and `git diff --check`
pass. The build retains nonfatal setuptools deprecation/disabled-bytecode warnings.

## Current references and remaining work

- [Reporting delivery](REPORTING_FILE_FOCUS_HANDOFF.md),
  [command/workflow contribution](REPORTING_STORED_DATA_REFERENCE.md), and
  [tool/JSON settings reference](../../tools/reporting/README.md). Exact received
  snapshots are under `reporting-delivery/`; bounded user-document patches remain
  in CMT-419's delivery directory for L&D editorial receiving.
- [Setup launch-mode API, early-source validator and initial v74 evidence](PIPELINE_V74_RECEIVING_HANDOFF.md).
  These bytes are unchanged, so CMT-402/403/404 evidence is reused rather than
  claiming another lifecycle/ingestion exercise.
- [Runtime control interface](PIPELINE_RUNTIME_REFERENCE.md) and
  [Watcher runtime handoff](WATCHER_RUNTIME_HANDOFF.md).
- [Early-playset/exit capture](../watcher/EARLY_PLAYSET_EXIT_CAPTURE.md) and
  [manual paired capture](../watcher/MANUAL_COMPLETE_CAPTURE.md).

No application integration defect was observed. Genuine source resolution still
has 5/6/0 unresolved paths for G2Z7O9/QXFZGF/RG18N5 respectively; reports expose
these instead of assigning a winner. Source validation describes the check time,
not historical game-session bytes. Single-space NULL, blank KEY and literal
generic ID fields are unrepresented; those cases remain unverified. Real full-ID
roles remain in the reconciled exports. No synthetic records or failures were used.

L&D receives this wheel on TREK-9, integrates setup CMT-402 and supported-launcher
recovery CMT-393 on TREK-10, and receives Reporting's manual contribution CMT-421
on TREK-11. It then delivers an exact folder-local Windows ZIP/manual and verifies
setup/repeat preservation, actual sign-in startup, console closure survival,
health/graceful controls and a complete natural early-playset/exit-to-Run/report
lifecycle on TREK-16. Final external/clean-machine evidence or its Owner
disposition remains there. This application exercise does not satisfy those
unobserved installation conditions or dispatch another chat.

## Prepared upgrade and rollback

1. L&D assembles a new folder-local distribution using the exact wheel above,
   matching manual, existing pinned runtime/tools/notices and supported launchers.
   Authenticate its installed payload against the wheel/resources. Keep the early
   receiving application and current operational installation/configuration intact.
2. At Owner-authorized activation, inhibit automatic starts using the supported
   route. Preserve the current installation, saved configuration and data/evidence;
   stop Watcher, handler and observer through supported maintenance controls and
   confirm cleanup and process exits before changing references.
3. Select the intended existing database and v74 through setup, explicitly choosing
   the handler launch mode required by L&D's hosting route. Preserve other roots,
   settings and existing Runs. Authenticate the new installation/config reference
   and verify the actual scheduled/launcher route against that exact distribution.
4. If rollback is required, retain the new journals/captures, inhibit its starts and
   confirm worker exits. Restore the previous installation and configuration
   reference, preserving all newly stored data. Never overwrite the database with
   an older snapshot or rewrite Run history. Keep v74 resources available. An old
   application is not presumed compatible with v2 NULL data; return any concrete
   read/ingest compatibility failure to its owner before resuming that route.

These are prepared operating instructions. This delivery performs no production
activation, production database/configuration/selector change, historical Run
rewrite, Git publication or outer-distribution release.
