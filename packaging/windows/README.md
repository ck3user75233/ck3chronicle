# Windows outer distribution

Managed startup source is `startup.py` with the JSON-only `scheduler.ps1` adapter.
Ship both through authenticated `gui_files` inputs. `Startup.cmd` invokes the
private interpreter synchronously; scheduled actions use pythonw and capture child
output through the application's runtime_logging owner. Design, exact task XML,
installed evidence and access limits: [startup handoff](../../docs/task10/WINDOWS_STARTUP_HANDOFF.md).

Owner: Launch & Distribution, Task 10B / TREK-10. Pipeline supplies the wheel;
this directory never rebuilds it or writes application configuration itself.

`build.py --plan <absolute input-plan.json> --output <new output directory>` runs
offline with the development Python. The plan pins every runtime file, wheel,
tool, launcher, document and notice with SHA-256. It installs wheel payloads using
the purelib/data scheme, verifies RECORD, records all installed member hashes,
generates ten CMD entry points, inventories the completed folder and writes a ZIP
and separate receipt. Existing candidate folders/archives are never replaced.

The input plan is private build evidence. The public manifest takes only the
component identity fields named in the builder. Handoff paths, task references
and producer notes belong in the internal handoff. Review each new outer guide
or notice for its public audience before adding it to `PUBLIC_DOCUMENTS`.
The builder reads the completed ZIP and checks member names and decompressed
contents for the private account name in UTF-8 and both UTF-16 byte orders
before giving the ZIP its final filename.

The current recipe targets Windows x64 CPython 3.12. Runtime input is an explicit
clean runtime inventory (no site-packages, developer tools or user settings).

Owner-directed alpha trimming (12 November): assembly excludes CPython's IDLE
editor, Turtle demonstration application and nine named native test fixtures.
The exact exclusion lists live in build.py; excluded input hashes are recorded
in the separate build receipt. Existing retained ZIPs and runtime inputs remain intact.
This does not exclude ordinary stdlib modules merely because they were unobserved;
their dependency questions are separate from the first-party code review.

The settled 15 November input selection is in the
[Action 5 handoff](../../docs/task10/LD_ALPHA_SUPPLEMENTARY_5_HANDOFF_20261115.md).
Action 6b must apply the exact separate 121 / 82 / 154 exclusion cohorts to its
runtime input plan; the current builder's built-in filter covers only the earlier
121. The two fetchers are already within 154. Preserve the full exclusion ledger
alongside the filtered plan. Use corrected source `scheduler.ps1` SHA-256
`39a8beec48a583111da2fcdba9578d448d9c7b528cbab5b582ad3d188ea8f6fb`
through `gui_files`. The old r2 source snapshot contains an obsolete adapter.
This selection is content input; corrected build and Windows copy acceptance
remain separate actions.
`python312._pth` restricts imports for launchers and application-spawned children.
The shipped runtime supplies stdlib/native DLLs; chardet is installed from its
received cp312 wheel. No user pip, Python, Git or download step is required.

The canonical input plan and build output are ignored evidence, linked from
[DISTRIBUTION_HANDOFF.md](../../docs/task10/DISTRIBUTION_HANDOFF.md).
Owner direction, 2026-10-12: preserve the existing working Python/ripgrep payloads
and included notices. Additional upstream verification, comparison downloads and
remote binary correspondence are outside Task 10. The retained acquisition script
and older acquisition instructions are historical; do not run them for this work.
Continue local bundle inventory/hashes and installed-product receiving. These
identify the actual delivery and its operation. Assembly uses the received
0.0.3 wheel and the complete corrected manual; exact pins are in the handoff.

`Setup.cmd` opens the Windows Forms wizard through the bundled `pythonw.exe`.
`Setup.ps1` owns presentation; `setup_gui_backend.py` passes JSON requests to
Pipeline's received setup/config/doctor APIs using the private Python runtime.
No GUI library is installed or downloaded. Windows PowerShell 5.1 and its .NET
Framework Windows Forms components are platform dependencies. Execution policy
Bypass applies only to that PowerShell process; no saved policy is changed.
`Setup-Text.cmd` retains terminal setup via `launcher.py`. The GUI selects healthy folders by default, rechecks edits, and confirms all
locations on its final Save settings page. Text setup retains explicit per-root
confirmation. Fixed helper locations are displayed as text, without disabled
Browse controls.
The central preview/Apply owns validation, defaults, selection and initialization.
`Start.cmd` invokes the existing foreground watcher; Ctrl+C is handled by that
component. `runtime-stop` remains an explicit application command.

`Place-And-Verify.ps1` runs setup once. Its optional `-VerifyRepeatSetup` switch
requests a clearly labelled additional preservation test. The receipt records
whether repeat testing was requested/performed; skipping it is not a failure.

For a documentation freeze, refresh the issued Docs record, agree exact content,
pin every document hash in a new plan, then build a new labelled archive. Keep
earlier candidates and receipts. Verify the completed archive again; never edit
an already delivered bundle or compete for Docs' source files.

Owner correction, 2026-10-14: application, settings and data stay within the
extracted folder. Bundle launchers supply settings/paths.toml and first-use data/
through existing application APIs. Verify permits generated state only in these
two reserved trees. Open-Logs.cmd and setup expose configured journal locations.
Place-And-Verify.ps1 now operates in place, with receipts under data/acceptance;
it has no copy destination. Old received test kits retain their historical bytes.
