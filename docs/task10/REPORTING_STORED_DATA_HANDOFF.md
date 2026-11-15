# Task 10F / TREK-20 — stored diagnostic reporting delivery

**11 November file-focus revision:** new single reports now share the recent
report's 5-diagnostic / 3-whole-mod / 20-file / 5-syntax-file workflow. Syntax
sections expose every diagnostic for the selected file. See
[the superseding source/worked-report delivery](REPORTING_FILE_FOCUS_HANDOFF.md).
The original CMT-415 pins below remain immutable historical delivery evidence.

11 November 2026. Reporting source, resources, worked reports and command
documentation are ready for Pipeline receipt. This implements the Owner's
11 November clarification and the additional reusable-report/mod-addendum request.
Pipeline owns the combined wheel; L&D owns final manual/installed receiving.

## Input received

Consumed TREK-20 CMT-405, TREK-9 CMT-409/407/406 and TREK-17 CMT-403/383,
including their later clarification comments and linked technical handoffs.
The supplying application is the installed interpreter/configuration in
[Pipeline's receiving handoff](PIPELINE_V74_RECEIVING_HANDOFF.md), wheel SHA-256
`be8f66e9498a712d1bbe12baa8805d4fce66673f81e20b3e0a23d0be6391892d`.

Named v74 consumption: package `af67c265afaa6deda0cce90c`, manifest
`57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925`.
These identify the supplied genuine evidence; they are not runtime report guards.
The development field-meaning reference was read without creating any package
lookup or replay dependency in Reporting.

## Delivered behavior and source

- `report-single` renders stored parts/values without model reads or a fixed ID
  guard. Classified rankings and complete native-review evidence have separate
  accounting. Full definitions, typed values and original provenance are retained
  in deduplicated JSON; HTML exposes complete variants, raw spelling and spans.
- The general syntax preset uses its nine existing conditions through supported
  source-family/message predicates. The triage inventory retains the later token,
  empty-key and lexer selections. `raw_value` predicates distinguish present NULL
  spelling; absent values remain separate. Full-ID and numeric VALUE roles are
  preserved. The existing explicit general-query package/history scope remains.
- `report-window` generalizes the recent latest-five file reports: selected/latest
  Runs, latest-zero review list, syntax files, named-mod addendums, full native
  appendix, JSON and ZIP. Each Run uses its own playset. Mod names/JSON replace
  fixed mod defaults; optional symbol prefixes stay separate from attribution.
  Local providers without a Workshop stable ID use the captured physical root,
  preserving EDGY's identity separately from unresolved attribution.
- Existing source search remains the owner of lookup. An exact-path prefilter
  avoids repeatedly testing every enumerated file against hundreds of requested
  paths. Prior source evidence is retained by identical Run ID/input/playset and
  per-path observation time. Missing current files remain explicit.
- [Reporting tools and editable templates](../../tools/reporting/README.md)
  provide standalone generation/query/verification entry points. The old
  single-report stages are compatibility delegates to the product component.
  Patch-submission selectors now retain raw NULL spelling when present.

Source owners: `src/ck3chronicle/reporting/`, report-only registration in
`src/ck3chronicle/cli.py`, `tools/reporting/` and reporting compatibility helpers.
The source package includes only Task 10F changes/references and a bounded CLI
patch against the pre-task bytes. It preserves prior Pipeline/Watcher edits.
Existing setuptools package discovery/data patterns include the new modules and
single-report HTML/JSON resources; no additional dependency is introduced.

Ready-to-integrate manual contribution:
[command and query reference](REPORTING_STORED_DATA_REFERENCE.md).
L&D should replace the old fixed-package requirements in the single-run and syntax
sections with this content and add `report-window` plus the worked example.

## Artifacts and worked examples

Artifact root:
`C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\reporting-task10f-20261111`.

`delivery/source-manifest.json` pins exact final source/resource/reference bytes;
`delivery/source.zip` contains those files; `delivery/cli-task10f.patch` isolates
the shared CLI change. `delivery/verification-manifest.json` pins the worked
reports and verification artifacts. Prior product/tool bytes are under `before/`.
Runtime evidence stays outside Git.

Primary worked example: `window-v74-final/report.html`, `supplement.html`,
`review-appendix.html`, JSON sidecars and `reports.zip`. It contains all three
supplied Runs and addendums for Send Gift Options, Holy Roman Triumph Continued
and Show Player Opinion. The latter exercises classified records and four native
review emissions in the same source-associated inventory, attributed to the
actual overriding provider. Original recent production report packages remain
unchanged; their standalone renderers were used as development examples.

Single examples: `single-G2Z7O9/`, `single-QXFZGF/` and fresh final-source
`single-native-final/` for RG18N5. `present-null.html` and `syntax.json`,
`syntax.text`, `syntax.html` demonstrate ordinary query exports. Character/house
full-ID and absent OPTIONAL_KEY exports are retained alongside them.

Reproduce with the supplied installed Python and configuration:

```powershell
$python = 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-v74-20261110\installed\runtime\python.exe'
$config = 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-v74-20261110\acceptance-r2\paths.toml'
& $python -I -B -X utf8 tools/reporting/run.py --config $config window `
  --run 20261110-G2Z7O9 --run 20261110-QXFZGF --run 20261110-RG18N5 `
  --mod 'Send Gift Options' --mod 'Holy Roman Triumph Continued' `
  --mod 'Show Player Opinion' --handler-access control `
  --output '.codex-tmp\receiving-report'
```

The standalone consumer loads checkout Reporting with the unchanged installed
configuration/contracts/HandlerClient. Its bootstrap explicitly loads the consumer
package before its eager imports. Runtime admission is unmodified. The supplied
isolated config exposes the normal connection, not a separate reporting endpoint;
use `--handler-access control`. No delivered application files were modified.

## Observed verification

All reads use the public supplied handler; no SQL or historical reingestion.

| Genuine Run | Stored records | Classified occurrences | Review emissions | General syntax preset records / occurrences |
|---|---:|---:|---:|---:|
| `20261110-G2Z7O9` | 4,785 | 9,891 | 0 | 0 / 0 |
| `20261110-QXFZGF` | 3,977 | 100,419 | 0 | 4 / 4 |
| `20261110-RG18N5` | 92 | 96 | 4 | 0 / 0 |

`verification-single-r2.json` and `verification-window.json` reconcile all 8,854
records: unchanged public reads, full definition/value/provenance round-trip,
rendered messages, binding byte lengths/spans, counts, typed queries, general
syntax selection and exact shard body/ordinal accounting. Window file-ranking
counts independently reconcile to the retrieved cases.

Field inventory: 12 present-NULL PARAMs with empty raw spelling; 47 absent fields;
9,045 KEY, 10,045 PARAM, 71 VALUE, 115 CHARACTER_FULL_ID and 3 HOUSE_FULL_ID
bindings. Ordinary exports additionally select 2 character-ID records, 1 house-ID
record and 5 absent OPTIONAL_KEY records / 12 occurrences. NULL HTML displays all
12 records with raw spelling and source spans.

`supplement-verification.json` reconciles source-associated stored counts:
SGO `19/19/0`; HRT `40/36550/16`; Show Player Opinion `3/3/12`, with separate
native counts `0/0/4`. It verifies prior source candidates/winners and check times
by Run ID, exact ZIP content and typed exports. Symbol associations are separate.

Local Chrome checks verify unique/live anchors, complete native/diagnostic text,
and desktop/mobile layout for the final three window pages and single reports;
screenshots are retained under `browser-window-final/`, `browser-single-r3/` and
`browser-single-null/`. Visual inspection of the rendered overviews passed.
Runtime logging ownership, Python parsing and scoped `git diff --check` pass.
The historical CLI unittest module imports successfully but its 12 tests skip
without their old evidence environment; those skips are not acceptance evidence.

The three Runs are ordered by receiving ingestion completion, with different
source capture times/playsets. This is a worked receiving window, not a claim of
game-session chronology or independent classifier accuracy. Nine current source
paths have no resolved provider; stored diagnostics and native messages remain
complete. Single-space NULL, blank KEY and a literal `ID` binding type are absent
from this evidence. Full-ID types are exercised; unrepresented forms remain
unverified. No synthetic histories, mock clients or injected failures were used.

## Failed checks and corrections retained

Initial reporting-endpoint reads failed because that endpoint is absent in the
supplied config; normal public control reads succeeded. One harness call used a
nonexistent start convenience method and was replaced with ordinary `list_runs`.
An intermediate renderer source encoding error was corrected to UTF-8. An initial
consumer bootstrap eagerly loaded the installed query module, which rejected the
new raw-value field; explicit consumer loading fixes this. Browser comparison
found Windows text newline translation doubling CRLF; HTML now writes UTF-8 bytes.
The first house-ID export attempted a query file for a Run without that witness;
the actual QXFZGF house-ID record supplied the corrected query. The failed error
export remains as `HOUSE_FULL_ID-report.failed.json`. These are disclosed failed
attempts, not additional product requirements or invented acceptance scenarios.

## Receiving next

Pipeline: authenticate the delivery manifest, apply the report-only CLI patch and
Reporting source/resources, build the final application, and verify its installed
`report-single`, `report-window` and ordinary syntax/NULL exports through the
public handler. Record receipt or concrete corrections on TREK-20.
L&D: consume the command contribution and worked example for manual and final
installed acceptance. No new Learner study is requested. Production selection,
configuration, database, services and historical Runs were not changed; no commit,
push, publication or activation is part of this delivery.
