# Task 10F — file-focused single and window reports

11 November 2026. This revision supersedes the source selection in TREK-20
CMT-415 while preserving that delivery and its evidence. It implements the
Owner's correction: top **5 diagnostics overall**, **3 whole mods**, **20 files
by occurrence count**, and **5 syntax-producing files**. Pipeline receives on
TREK-20; final application packaging remains TREK-9, manual/installed acceptance
remains with L&D. Named v74 consumption remains TREK-17 CMT-414.

## Implementation and interface

Built on the existing [recent-report work](CONFIGURABLE_RANKINGS_HANDOFF.md).
`report-single` and `tools/reporting/run.py single` now select one Run and use
the same collector, source validation, ranking engine and renderer as `window`.
They no longer seed file selection from the top diagnostic groups.

- Ranking sizes default to 5/3/20/5. Complete file inventories are independent
  of the top-five diagnostic list. Whole-mod inventories include all located
  records attributed to each winner, even outside the top-20 files.
- Syntax files retain syntax-only ranking counts but expose **every diagnostic
  for the file** in HTML and JSON. `whole_file_cases`, `whole_file_counts` and
  `whole_file_count` distinguish this complete scope from the ranking's `cases`,
  `counts` and `count`. Complete stacks remain intact; file totals may overlap.
- Native review bodies appear alongside the selected file/mod records, with
  separate counts, and remain complete in the native appendix. They do not
  inflate classified rankings. Unlocated evidence is retained.
- `--mod NAME`, `--file PATH`, ranking limits, `--settings JSON`, source continuity
  and offline retained exports work for both commands. Single-run settings omit
  Run selection keys; use the positional Run ID or `latest`.
- `templates/ranked-single.json` supplies an editable starting point.
  `--agent-notes JSON` supplies escaped plain-text commentary in either report;
  `--render-only` can update it without handler/source reads. Commentary also
  appears separately in JSON.
- New single reports share `report.json`, `supplement.json`, native appendix,
  stored records, source inventory and `reports.zip` with window reports. The
  old `agent-report.json` format is historical. Existing diagnostic-first reports
  can still re-render notes. `prepare_patch_pilot.py` remains a legacy-export
  helper, documented as such; it does not consume the new format.

Current command reference: [Reporting tools](../../tools/reporting/README.md),
[component contribution](REPORTING_STORED_DATA_REFERENCE.md), and bounded edits
to the user CLI/workflow references. L&D retains final editorial/installed
receiving responsibility.

## Genuine evidence and observed results

All output below is under `.codex-tmp/reporting-file-focus-20261111/`.
The three fresh single builds used the exact CMT-405 installed interpreter and
`acceptance-r2/paths.toml`, with public `--handler-access control`. Public reads
verify unchanged Run metadata, playsets and full diagnostics; no SQLite reads.

| Report | Records | Classified occurrences | Native emissions |
|---|---:|---:|---:|
| `single-G2Z7O9` | 4,785 | 9,891 | 0 |
| `single-QXFZGF` | 3,977 | 100,419 | 0 |
| `single-RG18N5` | 92 | 96 | 4 |
| `recent-single-PFPHD4` (retained) | 1,906 | 3,918 | 2,085 |
| `recent-five` (retained) | 11,208 | 143,312 | 72,050 |

`verification-public.json` passes all supplied 8,854 records / 110,406
occurrences, all 12 present-NULL PARAM records, 47 absent fields and four native
emissions. KEY/PARAM/VALUE and real full-ID fields retain their roles, raw
spellings and source spans. Syntax queries and complete rendered messages
reconcile with handler records. `final-public-state.json` records normal shutdown
of the disposable supplied handler and confirms it is absent afterwards.

Each new report's `ranking-verification.json` passes exact ranking calculations,
whole-file and whole-mod scope, message rendering, shard hashes and winning
provider attribution. The QXFZGF syntax witness is
`common/subject_contracts/contracts/kuzhu_warlord.txt`: **12 syntax occurrences**
rank the file, while its detail contains **44,199 total classified occurrences**.
This directly exercises the whole-file correction on genuine evidence.

Worked recent reports reuse the public-handler exports from the preceding
Data Intelligence report, preserving their source checks and native shards:

- `recent-single-PFPHD4/report.html`, `supplement.html`, `review-appendix.html`
  and `reports.zip`; includes the requested Holy Roman Triumph Continued addendum
  with actual winning-provider attribution.
- `recent-five/` preserves the 4HHTEL / FZS6QR / 0FTXAU / LLLQTA / PFPHD4 window.
  These are retained exports, **not a new live latest-run selection**. The report
  explicitly discloses that no live freshness check was made.

Browser evidence is in `browser-QXFZGF`, `browser-RG18N5`, `browser-PFPHD4`
and `browser-five`: full classified/native text, complete selected-file case
sets, unique anchors and desktop/mobile layout. RG18N5 also verifies commentary
re-rendering; `legacy-native` verifies compatibility rendering on a copied prior
genuine export. Product CLI help and standalone help expose the shared options.
Source parsing, scoped whitespace checks and runtime-logging ownership pass.

## Remaining limits and receiving

Missing source paths do not acquire inferred winning providers. The fresh
G2Z7O9/QXFZGF/RG18N5 reports retain 5/6/0 unresolved paths respectively. Retained
PFPHD4/five-run reports retain 3/8 unresolved paths. Source checks describe
validation time, not historical game-session bytes. Single-space NULL, blank
KEY and literal generic ID types remain unrepresented in the supplied evidence.
No synthetic records, model replay, production changes, installed edits or
Git publication were performed. A CLI-help attempt used the package without its
`.cli` entry point and failed; the corrected documented invocation passed.

The revised source package and exact pins are in
`.codex-tmp/reporting-file-focus-20261111/delivery/`:

- `source.zip` and `source-manifest.json`: full reporting subtree/resources,
  tools and bounded documentation contributions, including the preceding recent
  rankings implementation.
- `cli-task10f.patch`: cumulative reporting-only change against the original
  pre-Task10F CLI; `cli-file-focus.patch`: incremental change against CMT-415.
  Use the patch appropriate to the receiving state; preserve other teams' edits.
- `docs-file-focus.patch`: bounded user CLI/workflow edits for L&D to merge;
  full document snapshots are references, not replacements for later shared work.
- `verification-manifest.json` and `delivery-pins.json`: artifact paths/hashes.

Pipeline should authenticate these pins, integrate the reporting source and
appropriate CLI patch, verify the shared single/window layout and record its
separate receipt on TREK-20. L&D should use the revised format and worked example
for the final manual and installed acceptance. This delivery does not claim
receipt of the final combined application.
