# TREK-17 shutdown handoff — 10 November 2026

**SUPERSEDED continuation:** Owner resumed, then explicitly discarded the older
comparisons/59 regression cases from this CK3 1.20 release assessment. Do not
execute the historical investigation, restoration or gate instructions below.
Use [current recent80 report](LEARNER_PRODUCTION_COMPARISON_20261110.md) and the
latest CURRENT_HANDOFF/TREK-17 comment. The remaining text is the dated pause record.

Owner explicitly requested documenting next steps before shutdown. Stop after
saving this handoff/checkpoint. No build or investigation continues in background.

## Latest Owner correction

Withdraw the proposed PARAM for the single localization break character. The
Owner did not request a new CHARACTER field type. Leave ordinary variation
learning in place; KEY could be acceptable, but this field is low priority.
Prioritize correct LOCATOR recognition and investigate why the whole diagnostic
has no match. The earlier L80 PARAM proposal is not approved and must not be
implemented from an older report/checkpoint. No entire symbol in this break
character slot has been demonstrated.

## Verified production comparison found before stopping

All frozen recent80 public Run records pin operational package
`4ac4e8ee92346e6d14eacfbf`, manifest
`839548e8c8143e01b63059848557dc94e9fe66f5e1924f6026442f7331a8ba9f`.
Their input hash set is identical to the last80 trial; observed-unit totals agree.

| Outcome on identical recent80 logs | Operational production | Held last80 candidate |
|---|---:|---:|
| Complete | 3,527,999 | 4,497,751 |
| Provisional | 307,632 | 16,193 |
| No-match recovered messages | 677,851 | 0 |
| Unresolved parser units | 595 | 133 |
| Review units | 678,446 | 133 (offline routing projection) |
| Observed diagnostic units | 4,514,077 | 4,514,077 |
| Review units / observed units | 15.02956% | 0.00294634% |

Production unmatched/recovered rate is 15.01836%; candidate is 0%. Provisional
assignments are stored records, not review-shard units. Review-unit count follows
`pipeline/review.py`: no-match + unresolved recovery + input failures. Production
input failures are zero. Production review shard contains 671,115 source emissions
out of 4,485,215 (14.96283%); emission and diagnostic-unit counts differ. Candidate
shard-emission deduplication has not yet been independently reconciled. Do not
describe the unit percentage as a byte-size percentage or a number of log files.

This is a substantial recent coverage improvement. The earlier summary obscured
that by emphasizing narrow regressions and comparing mainly with fresh50/v66.
But it is training/development evidence, not independent accuracy or installed
candidate ingestion acceptance. Do not predict an exact rate for future Runs.

Historical results must remain visible: on the older historical73 native stream,
production has 2 no-matches and the fresh80 candidate has 639,131. On October7,
production has 136,730 and candidate61; on November5, production4,555 and
candidate0. These scopes differ and overlap the newer evidence; do not aggregate
them into one headline or imply recent gains eliminate historical losses.

Machine evidence: `.codex-tmp/learner-last80-20261110/production-rate-preliminary.json`,
`public-last80.json`, `inputs.json`, `latest80-fresh50-comparison/comparison.json`.
Historical production evidence:
`.codex-tmp/learner-release-20261108/v64-decision/comparison.json`.
Historical candidate evidence: `older85-fresh50-comparison/comparison.json` under
the last80 directory. Reuse these authenticated results; do not rerun full builds.

## Resume here

1. Retrieve Learner team state, TREK-17 and later comments using the absolute
   protected pilot helper. Read this handoff and current last80 report/pins.
2. Finish the no-match technical trace, not merely a comparison of display strings.
   For all59 genuine older localization_reader target contexts, inspect parser
   pieces, recognizer LOCATOR ranges, family/context eligibility, complete-pattern
   rejection and selector input. Show exact mismatching literals/constraints and
   whether rejection occurs before selection. Existing hypothesis: overly narrow
   learned literals (offending character, key name, column) reject whole messages.
   It has evidence from definitions, but the full internal rejection trace has
   not yet been completed. Investigate any deeper mechanism found.
3. Show exact LOCATOR ranges even when the message has no complete assignment,
   distinguishing recognized ranges from persisted selected captures. Whole-message
   no-match currently produces no stored field assignment. Avoid implying that
   having LOCATORs in a definition alone proves every failed message's recognition.
4. Complete a readable production4ac4-versus-held66ed report with percentages,
   denominators, gains/losses, occurrence versus distinct evidence, per-Run counts,
   parser recovery and review-shard accounting. Recent80 production metadata and
   candidate evaluations are already available. Reconcile candidate review-emission
   spans and show historical losses separately. State training overlap.
5. Correct the older L80/report recommendations to reflect the Owner's rejection
   of break-character PARAM. Continue the already-agreed bounded semantic fixes
   after diagnosis; preserve F002 whole-expression PARAM and the numbered S-group
   dispositions. Do not silently approve every old KEY or create universal rules.
6. Finish the original operational4ac4/v64 decision deliverable and repository2b
   empirical baseline without attributing later successor changes to v64. Preserve
   the fixed October evidence and authorized bounded November review separately.
7. Final immutable model/package and executable pins, inventory, verification and
   limits remain due. Supply Pipeline receiving and Reporting meaning references;
   their named technical receipt/consumption remains outstanding. No activation,
   historical Run rewrite or production DB reset is authorized.

## Retained state

Held candidate `66edc23d26ed5f03d40cae4d`, manifest
`7c896b9e312b0075908f66194e2f345387fd86e7b8339046f85ebf0925e5de15`.
Same v73 executable as fresh50, release
`d7c267793bff90f966d30d51dcbba8174667d1296117c9607e8705b3554298ba`.
[Full experiment and pins](LEARNER_LAST80_EXPERIMENT_20261110.md).
35 Owner cases and909 role witnesses pass;59 older localization target misses
remain;7 of21 prior field groups recover. No source inference changes this turn.
No new learner build, selection, activation or production mutation.

Inspection entry points already identified: retained package
`matching_primitives.py` methods `location_piece_ranges`, `analyze_match_pattern`,
`applies_to_record`, `match_record`; `native_matching.py` `inspect_record` and
`match(..., inspect=True)`. Genuine inputs/expected spans are in
`.codex-tmp/learner-v71-20261108/genuine-boundary-records.json`;
last80 `boundary-review.json` and `package-target-checks.json` retain actual
outcomes. Do not modify retained package bytes to instrument a published artifact.
