# Single-run compatibility tools

Use [the reporting-tools README](../reporting/README.md) for current generation,
named-mod addendums, window reports, JSON templates and verification.

`run.py` preserves the `Build-SingleRunReport.ps1` interface and delegates to the
same product implementation used by `report-single`. The copied stage files are
now thin compatibility entry points; they do not contain independent analyzers,
renderers, fixed model selectors or runtime package readers.

`prepare_patch_pilot.py` prepares editable submissions from legacy diagnostic-first
exports only. New single reports share the window format (`report.json` and
`stored-records.json`) for follow-up. The helper does not apply patches.
`agent-notes.example.json` remains a plain-text
commentary example. `check_browser.mjs` is the original November single-report
check; use `../reporting/check_browser.mjs` for the current native-review layout.

The packaged commentary example is
`ck3chronicle/reporting/single_run/agent-notes.example.json` under site-packages.
Copy it to a writable report-work directory, fill its plain-text fields, and pass
that copy with `--agent-notes`. It supports current single/window reports and
commentary re-rendering of saved legacy reports.

The old packaged `combine.py` and `select_files.py` generation stages are
superseded by the shared file-ranking workflow. Saved legacy reports re-render
through the retained `render_files.py` and template without those stages.
Syntax selections come from `ck3chronicle.reporting.syntax.syntax_query`;
the old `single_run/syntax-query.json` snapshot is redundant. Action 4b supplies
these three shipping exclusions to Pipeline; source retention is separate.

`build_mod_supplement.py` delegates the current reporting command interface;
use `--config PATH window --mod NAME --output NEW_DIRECTORY` or the editable
settings JSON described in the linked README. Complete source and review evidence
is collected by the command itself.
