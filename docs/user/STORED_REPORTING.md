# Reports from stored diagnostics

Application 0.0.3, v74 Windows bundle, 11 November 2026.
Use `ck3chronicle.cmd` for the command examples below.

## Stored representation

Reports retrieve definitions, template parts, typed slot values, occurrences and
provenance through `HandlerClient.read_diagnostics`. Template displays derive from
the stored parts. Processing lineage is descriptive metadata; no runtime model
package is opened for reporting. Existing `report` package/history filters remain
explicit query scope and do not govern whether a stored definition is renderable.

All exported records preserve PARAM, KEY, VALUE and stored full-ID types, optional
absence, present NULL and raw blank spelling. A NULL predicate is:

```json
{
  "refinement": {
    "bindings": [{"type": "PARAM", "present": true, "value": null, "raw_value": ""}]
  },
  "analytics": {"history": false, "include_absent": false}
}
```

`raw_value` is optional and restricts a present KEY/PARAM NULL to exactly `""` or
`" "`. Omission selects both raw spellings. Absence is `present:false,value:null`
without `raw_value`. Do not coerce identifiers to numeric VALUEs. HTML/text typed
tables show raw NULL spelling and original source byte spans; JSON retains the
complete values and provenance. Source spans are not HTML-character positions.

The general `syntax` preset is the nine documented source-family/message
conditions in `reporting/syntax.py`, expressed through supported query selectors.
There is no package/model-ID guard. The file-triage commands additionally retain
the recent unexpected-token, explicit empty-key, lexer escaping/open-brace and
invalid-date selections. These are explicit inventories, not an exhaustive
syntax taxonomy. Native-review syntax evidence stays separate from classified
rankings. Unknown/provisional meanings are not promoted or reclassified.

## Single Run

```text
ck3chronicle --config PATH report-single [RUN_ID|latest]
  [--database PATH] [--output DIRECTORY] [--agent-notes JSON]
  [--handler-access reporting|control] [--render-only] [--log-dir PATH]
  [--top-diagnostics N] [--top-mods N] [--top-files N] [--top-syntax N]
  [--settings JSON] [--mod NAME ...] [--file PATH ...]
  [--prior-report DIRECTORY] [--evidence-report DIRECTORY ...]
```

`latest` uses ingestion completion and Run ID as tie-breaker, across packages.
The report contains top-five diagnostics overall, top-three whole mods,
top-20 error-producing files by occurrence count and top-five syntax files.
Every selected file includes its complete stored inventory, including syntax
files' non-syntax messages; selection is independent of the top-five diagnostics.
Whole-mod detail covers all located records, including files outside the top 20.
Native counts never inflate classified ranks. Complete definitions/values are
deduplicated in `stored-records.json`; `review-appendix.json` and
`review-evidence.json` retain native messages and emission evidence. `report.json`
contains the rankings, complete selected variants and commentary. Both single
and window use this shared output format, with `reports.zip` for delivery.
Retained review shard bytes/manifests support offline reuse. Legacy single exports
can still re-render their commentary, but new builds use the shared file layout.

Output must be a new directory unless `--render-only` is selected. Offline
rendering preserves the selected Run and source validation and may update escaped
plain-text commentary. Original CK3 error.log and model files are unnecessary.
The initial build still needs durable native review references from the handler.

## Run window and named-mod supplement

```text
ck3chronicle --config PATH report-window --output DIRECTORY
  [--run RUN_ID ... | --latest N] [--settings JSON] [--mod NAME ...]
  [--prior-report DIRECTORY] [--database PATH]
  [--handler-access reporting|control] [--render-only] [--log-dir PATH]
```

Default: up to five latest completed ingestions across packages. Explicit Run IDs
are sorted by ingestion completion. This is an ingestion-ordered report window,
not an assertion about game-session chronology. Each Run uses its captured playset;
the playsets need not be identical.

`--mod` takes exact captured names, case-insensitively, and repeats for several
mods. JSON accepts `runs` or `latest`, plus `mods` containing strings or objects
with `name` and/or `stable_id`, and optional `symbol_prefix`. Name lookup must
resolve to one captured identity (stable ID or local physical root); conflicting or duplicate selections fail explicitly.
The four-mod recipe and editable JSON templates are in
[editable report settings](templates/ranked-single.json).

Outputs: main `report.html`, `supplement.html`, `review-appendix.html`, corresponding
JSON, complete stored/native exports, per-Run evidence, source inventory and
`reports.zip`. Full message bodies and all recorded frames remain available.
The mod supplement includes all source-associated diagnostics, not only ranked
messages. Winning and underlying providers remain distinct; symbol references
are separate associations and do not assign source ownership. As in the recent
reports, BOM warnings are omitted from the supplement only.

Main file ranks count stored occurrences once per distinct path. Multi-file stacks
therefore overlap across files and are identified separately. The latest-zero
review list holds earlier/combined top-20 files with zero classified occurrences
in the last selected Run; these are excluded before the final main top-20 ranking.
Zero is not a resolution claim. Native-review counts and full message details
appear beside matching file sections and in the complete native appendix.

`--prior-report` preserves source evidence by exact Run ID and identical captured
playset, including per-path check times. Newly encountered paths are checked now.
It does not guess historical ownership from later mod contents. Missing roots,
missing files and post-capture changes remain visible evidence limits.

`--render-only` reads the retained report without handler/source access. Omit mod
options to keep addendums, or pass `--mod` / a JSON object containing only `mods`
to replace them using the existing complete evidence. Run/source-selection flags
are rejected in offline mode.

## Connection, outputs and failures

The default `reporting` connection requires a running accessible reporting
endpoint. Explicit `control` uses the normal public handler API and honors saved
on-demand/external hosting. In managed background mode, start the registered
services first. Reports do not stop services or ingest data.

Both product commands accept the ordinary invocation-journal option. They write
report artifacts and stage logs. Success returns 0 and JSON output paths; invalid
input returns 2; handler/evidence/generation failures return 1. Failed builds may
retain partial evidence/logs; select a fresh directory for a new collection.
Missing current sources do not turn stored diagnostics into zeroes or prevent
offline rendering. No source files, stored Runs or model selection are modified.

The Windows package includes these commands. Run them through its
`ck3chronicle.cmd` launcher with the configuration used by its handler.

## Worked installed example

The final wheel's receiving database contains three genuine stored Runs:
`20261110-G2Z7O9`, `20261110-QXFZGF` and `20261110-RG18N5`.
These IDs describe the supplied evidence; use your own Run IDs in your installation.

```powershell
.\ck3chronicle.cmd report-single 20261110-QXFZGF --handler-access control `
  --output 'data/reports/single-example'
.\ck3chronicle.cmd report-window --run 20261110-G2Z7O9 `
  --run 20261110-QXFZGF --run 20261110-RG18N5 --handler-access control `
  --mod 'Holy Roman Triumph Continued' --output 'data/reports/window-example'
```

The three Runs contain 8,854 records and 110,406 classified occurrences;
12 records have present-NULL PARAMs, and four native recovery emissions remain
separate review evidence. The syntax-ranked file
`common/subject_contracts/contracts/kuzhu_warlord.txt` has 12 syntax occurrences,
while its complete file detail contains 44,199 classified occurrences.
This illustrates why the syntax rank and the whole-file inventory differ.
Source validation describes current files; missing paths remain disclosed.

Open `report.html`, follow the file inventory and mod supplement, and retain
`reports.zip`. Both single and window outputs include `report.json` and
`stored-records.json`. Counts describe this evidence, not a required result
for another CK3 session. The distribution receiving record identifies the exact
installed-package reproduction and its remaining Windows observations.

[Manual contents](README.md) · [Windows controls](WINDOWS_STARTUP.md)
