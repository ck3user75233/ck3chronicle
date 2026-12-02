# Reporting tools

Use these entry points for reusable reports from stored CK3 diagnostics. The
implementation lives in `src/ck3chronicle/reporting`; the scripts use that consumer
with the installed application's configuration, contracts and public HandlerClient.
They do not read model packages or open SQLite directly.

## Choose a report

| Tool | Purpose |
|---|---|
| `run.py single` | One Run: top 5 diagnostics overall, top 3 whole mods, top 20 error-producing files, top 5 syntax files, complete native review evidence and optional commentary. |
| `run.py window` | The same file-focused rankings across up to N latest Runs or explicit Run IDs, with a latest-zero review list and named-mod/file addenda. Replaces the recent one-off five-Run scripts. |
| `query.py` | Installed `runs` / `report` CLI with current query/preset/export consumer; text, HTML or JSON. |
| `templates/` | Editable recent-five, named-mod, syntax and present-NULL query JSON. |
| `verify_stored.py` | Reconcile generated reports with genuine stored records through the public handler. Never ingest or invent histories. |
| `check_browser.mjs` | Local headless Chromium checks, full-message comparison and desktop/mobile screenshots. |
| `../single_run_report/prepare_patch_pilot.py` | Historical patch-submission helper for legacy diagnostic-first exports; new reports use `report.json` and `stored-records.json` for follow-up. |
| `../build_reporting_examples.py` | Offline index/rendering of previously saved general-query examples. |

The old `../Build-SingleRunReport.ps1` and `../single_run_report/run.py` are
compatibility launchers for `single`. Their stage files delegate to the owning
product implementation. New automation should use this directory. Existing
`../check_reporting_*.py` tools are historical acceptance exercises, including
ingestion/fixture tools; they are not report generators or prerequisites for use.

## Runtime and connection

Use the Python belonging to the handler application, with its exact configuration.
For the supplied CMT-405 receiving application:

```powershell
$python = 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-v74-20261110\installed\runtime\python.exe'
$config = 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-v74-20261110\acceptance-r2\paths.toml'
$reporter = 'C:\Users\nateb\Documents\ck3chronicle\tools\reporting\run.py'
& $python -I -B -X utf8 $reporter --config $config single 20261110-RG18N5 `
  --handler-access control --output '.codex-tmp\my-single-report'
```

`--handler-access reporting` is the default and requires an already accessible
reporting endpoint. `control` uses the normal public connection and honors the
configuration's on-demand/external hosting mode. The supplied receiving config
uses on-demand hosting and has no separate reporting endpoint. No reporting tool
stops a handler, ingests data, changes selection or modifies mod files. A different
application/configuration still fails the handler's normal admission check.

For a separately authorized Windows account, use the reporting route with the
runtime owner's exact installed interpreter/configuration and an explicit
`handler.reporting_client_sids` grant. `handler-status`, legacy `runs`/`report`,
and a default `HandlerClient` select control. See the
[B03 account-specific instructions and evidence limits](../../docs/task10/REPORTING_B03_ROUTE_20261119.md)
for a non-starting reporting probe, writable journal/output paths and the
separate filesystem permissions needed for native review evidence.

## Recent Runs and mod addendums

### Configurable diagnostic, mod, file and syntax rankings

Both `single` and `window` default to top **5 diagnostics**, **3 whole mods**, **20 files**
and **5 syntax files**. Set `--top-diagnostics`, `--top-mods`, `--top-files` or
`--top-syntax` to change those sizes; zero omits a ranking. Whole-mod counts
consider every located stored record, not only the top files. A record contributes
once to each distinct winning mod in its locators; cross-mod stacks can overlap.
Base-game files are excluded from the mod ranking. Unlocated records remain
eligible for the overall diagnostic ranking.

File selection is independent of the top-five diagnostic list. Every selected
file includes all its stored diagnostic records, complete stacks and associated
native review messages. Syntax files rank by syntax occurrences but expand to
the same complete file inventory, including non-syntax messages. This supports
work on the whole file rather than only its most frequent diagnostic.

For a single Run, use the positional Run ID (or `latest`) and
`templates/ranked-single.json`. That JSON contains ranking limits, `mods` and
`files`; Run selection belongs on the command line. Mod inputs work in both tools:

```powershell
& $python -I -B -X utf8 $reporter --config $config single latest `
  --settings tools/reporting/templates/ranked-single.json `
  --mod 'Holy Roman Triumph Continued' --output '.codex-tmp\ranked-single'
```

```powershell
& $python -I -B -X utf8 $reporter --config $config window --latest 5 `
  --exclude-crashes --exclude-run RUN_ID_CONFIRMED_BY_OWNER `
  --top-diagnostics 5 --top-mods 3 --top-files 20 --top-syntax 5 `
  --output '.codex-tmp\ranked-five'

& $python -I -B -X utf8 $reporter --config $config window `
  --settings tools/reporting/templates/holy-roman-triumph.json `
  --output '.codex-tmp\latest-hrt'
```

Omit `--exclude-run` unless a specific exclusion is needed. `--exclude-crashes`
uses recorded capture facts; it does not guess from error volume. Explicit
exclusions work even when capture facts say normal exit. Latest-N selection
backfills from earlier eligible runs and records exclusions in the report.

Use `templates/ranked-window.json` as the configurable template. JSON supports
`latest` or `runs`, `exclude_runs`, `exclude_crashes`, the four `top_*` limits,
`exclude_latest_zero` (default true), `mods`, and `files`. Files are exact
game-relative paths, for example:

```json
{
  "latest": 5,
  "exclude_crashes": true,
  "top_diagnostics": 5,
  "top_mods": 3,
  "top_files": 20,
  "top_syntax": 5,
  "mods": [{"stable_id": "steam_workshop:3816880939", "symbol_prefix": "HRT_"}],
  "files": ["events/HRT_events.txt"]
}
```

`--file PATH` appends an exact-path addendum. Every selected mod includes related
winning overrides (including EDGY) with their actual provider and full paths;
EDGY source cards also show lower same-path providers. Full diagnostics, all
recorded lines/stacks and separate native-review messages remain available.
Optional `selection_note` is plain text displayed at the top of each report.

### Offline retained exports

If the handler is unavailable, `--evidence-report DIRECTORY` imports existing
public-handler snapshots and retained source checks. It can repeat, with later
directories taking precedence for the same Run ID. It never reads SQLite.
The report explicitly says that live freshness was not checked. Original
native shards must be present in the prior directory or at their recorded
review references; copied shards are authenticated and retained in the new ZIP.

```powershell
& $python -I -B -X utf8 $reporter --config $config window --latest 5 `
  --evidence-report '.codex-tmp\prior-window' --exclude-run CONFIRMED_RUN_ID `
  --output '.codex-tmp\offline-window'
& $python -I -B -X utf8 tools/reporting/verify_rankings.py '.codex-tmp\offline-window'
```

Offline verification reconciles stored exports, ranking counts, full rendered
messages, shard hashes and winning-provider attribution. It does not establish
that the selected run is currently the newest in the database. Use `verify_stored.py`
for the additional live-handler check when available.

```powershell
& $python -I -B -X utf8 $reporter --config $config window --latest 5 `
  --mod 'Send Gift Options' --mod 'Holy Roman Triumph Continued' `
  --handler-access control --output '.codex-tmp\my-recent-report'

& $python -I -B -X utf8 $reporter --config $config window `
  --run 20261110-G2Z7O9 --run 20261110-QXFZGF --run 20261110-RG18N5 `
  --handler-access control --output '.codex-tmp\my-selected-report'
```

`--latest` selects up to N completed ingestions across stored packages, ordered
by `processed_at`, then Run ID. `--run` repeats to select an exact window; the
command orders it by ingestion completion. Do not supply both. Explicit unknown
or repeated Run IDs are errors. A selected Run may have a different playset from
its neighbours; each source lookup uses its own captured members.

Mod names match complete captured names, case-insensitively. A name must resolve
to one captured identity across the selected playsets. Local mods without a stable ID use their captured physical root. Use `stable_id` in JSON if names
are ambiguous. A mod absent from every selected playset is an input error;
absence from one Run is reflected in that Run's evidence, never an error-free claim.

Copy `templates/mod-addendum.json` into ignored local storage and edit it:

```json
{
  "latest": 5,
  "mods": [
    {"name": "Send Gift Options", "symbol_prefix": "RBTSGO_"},
    {"name": "Holy Roman Triumph Continued", "symbol_prefix": "HRT_"},
    {"name": "All Under Heaven Plus", "symbol_prefix": "kuzhu_"},
    {"name": "Japan Better Ritsuryo", "symbol_prefix": "jbr_"}
  ]
}
```

Pass it with `window --settings PATH --output DIRECTORY`. CLI Run/latest options
override the corresponding JSON choice; conflicting Run and latest choices fail.
CLI `--mod` entries append to JSON mods; duplicate stable IDs fail. Symbol prefixes
are optional literal text searches, displayed separately from source attribution.
No prefix or mod identity is inferred from a display name. Source-associated
sections include overriding providers with their actual attribution and lower
providers listed. UTF-8 BOM warnings are omitted only from the mod supplement,
matching the recent reports; the main report and complete stored export retain them.

## Outputs and counting

Both commands create `report.html`, `supplement.html`, `review-appendix.html`, their JSON
exports, `stored-records.json`, `review-evidence.json`, source inventory, settings,
per-Run evidence and `reports.zip`. The ZIP includes retained native shards and
manifest evidence, so offline rendering does not depend on the original log.

Classified rankings use stored complete/provisional occurrences. Native-review
emissions have separate columns and full-message sections; they never increase
classified totals. Review bodies deduplicate exact bytes, preserving whitespace,
every emission identity, source span, hash and header in the evidence export.
One diagnostic naming several files contributes once per distinct full path;
file totals therefore overlap. Single-file versus stack counts remain explicit.

The latest-zero list contains earlier per-Run/combined top-20 files with no stored
occurrences in the latest selected Run. It is removed before the main top-20
selection. Zero is a review observation, not evidence of resolution. Review-shard
counts remain visible alongside those files.

Every stored record is available in `stored-records.json`, with definitions shared
by contract/model/template reference and original values/provenance intact.
PARAM, KEY, ID and VALUE remain distinct. `present:true,value:null,raw_value:""`
is a present blank PARAM/KEY; `present:false,value:null` is absence. A raw single
space remains distinct from empty spelling. Source byte spans retain their stored
meaning and are never replaced with offsets in the HTML.

## Offline updates and source continuity

```powershell
& $python -I -B -X utf8 $reporter --config $config window `
  --output '.codex-tmp\my-recent-report' --render-only --mod 'Send Gift Options'
```

Offline mod changes replace the selected mod addendums; `--settings` may contain
`mods`, `files`, ranking limits, `exclude_latest_zero` and `selection_note` in this
mode. Omit mod options to keep existing mods. Runs and source evidence stay
as exported. Normal builds require a new output directory. `single --render-only`
can update plain-text commentary through `--agent-notes`.

For a fresh window, `--prior-report DIRECTORY` preserves previously checked source
paths only for the identical Run ID and captured playset; newly encountered paths
are checked now. This prevents a later mod override from silently changing the
attribution in an already reported Run. Keep the complete previous report directory.
Source bytes describe validation time, not the historical game session. Missing
roots and files remain explicit; incomplete validation does not establish a winner.

## Query and verification examples

```powershell
& $python -I -B -X utf8 tools/reporting/query.py --config $config report 20261110-QXFZGF `
  --custom --query tools/reporting/templates/param-null.json --no-history `
  --format html --output '.codex-tmp\present-null.html'

& $python -I -B -X utf8 tools/reporting/verify_stored.py --config $config `
  --handler-access control --report '.codex-tmp\my-selected-report' `
  --output '.codex-tmp\report-verification.json'

& node tools/reporting/check_browser.mjs 'C:\Program Files\Google\Chrome\Application\chrome.exe' `
  '.codex-tmp\my-selected-report' '.codex-tmp\browser-verification'
```

Use the same browser-check command for new single and window reports. Add
`single` as the last argument only for historical diagnostic-first exports. Checks use
genuine retained records and local exported pages. Unrepresented field forms stay
unverified. General syntax uses the nine documented source-family/message
conditions; triage reports additionally include the established unexpected-token,
empty-key, lexer/escaping and invalid-date inventory. Both operate on stored text
and definitions without a package-ID restriction. The existing general `report`
package/history scope remains an explicit query choice.

Product command/reference and receiving evidence:
[Task 10F handoff](../../docs/task10/REPORTING_STORED_DATA_HANDOFF.md).
