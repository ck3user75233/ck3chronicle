# Incremental learning from the reviewed CK3 starts

Recipient: Learner team  
Prepared for owner issuance: 13 October 2026  
Related assignment: [Remove duplicate diagnostic content from analytical reports](REPORTING_EXPORT_DEDUPLICATION_PROMPT.md)

Use the existing incremental-learning workflow to enhance the current production model's coverage of genuine unmatched evidence found in the previously reviewed five CK3 starts. Produce a reviewed candidate and a concrete Pipeline receiving handoff, retaining existing supported behavior and honest unresolved outcomes.

Read the repository AGENTS.md, `tools/template_learning/AGENTS.md`, current project status/handoff, team responsibilities and current learner/package contracts. Use the existing learner, registry, matcher, review and packaging tools. Do not substitute a new inference implementation or create guessed templates from report labels.

## Fixed evidence scope

Use the five Runs already selected in the [review report](../.codex-tmp/review-last-five-20261013/report.html) and [selection manifest](../.codex-tmp/review-last-five-20261013/selected.json). Do not silently replace them with newer Runs.

| Run ID | Review emissions | Review units |
|---|---:|---:|
| `20261012-Z1OQUS` | 77,861 | 77,867 |
| `20261012-S09NTR` | 34 | 46 |
| `20261011-2Q2R25` | 1 | 1 |
| `20261008-LXLX0I` | 0 | 0 |
| `20261005-FJ0PS4` | 0 | 0 |

The five-Run total is 77,896 review emissions / 77,914 review units. The dominant Run, `20261012-Z1OQUS`, has 77,798 no-match units and 69 unresolved-recovery units. These are different failure boundaries and must remain distinguishable.

The largest report family, F01, contains 76,116 unmatched units with the wording `Failed to fetch a valid faith`, represented by 16 distinct complete raw body variants. It is the priority coverage opportunity. Its report-family label is an investigative grouping, not a learned template, a binding prescription or proof that one new template is sufficient.

Supporting artifacts:

- [Family evidence and representatives](../.codex-tmp/review-last-five-20261013/families.json)
- [Review-unit index](../.codex-tmp/review-last-five-20261013/review-unit-index.csv)
- [Raw F01 variants and original provenance](../.codex-tmp/run-Z1OQUS-fix-evidence-20261013/review-supplement.json)
- [Review verification](../.codex-tmp/review-last-five-20261013/verification.json)

Use `selected.json` to locate native shards/manifests and captured-input provenance. Learn from the complete genuine native evidence through supported collection paths, preserving headers, bodies, wrappers, locations, continuation/call-stack content and recovery boundaries. If the workflow needs complete protected captures rather than shard fragments, follow the recorded capture lineage to those inputs. Do not fabricate missing context or treat report representatives as the complete training corpus.

## Establish the correct production baseline

The reviewed Run records package `4ac4e8ee92346e6d14eacfbf`, manifest `839548e8c8143e01b63059848557dc94e9fe66f5e1924f6026442f7331a8ba9f` and model revision `789219fdbd81c8dab950bc93`.

At prompt preparation, repository `models/selection.json` selects package `2b12932103f3a3111a4e1880`, manifest `02c70654c3ffa9678df80108985206a12c92bb67b0c36311fbec393b329e1505` and compact revision `3bc531d578074e6a430c161e`. The [production baseline](TASK09_RELEASE_BASELINE.md) records correspondence of the 394 contract definitions across that release transition, apart from model revision.

Reconcile the currently adopted production package, operational selection and compatible incremental registry before learning. A repository selection is not proof of the running service's selection. Continue from the actual production lineage using the supported incremental mechanism; do not start a small shard-only model that discards established coverage. Record any implementation/version constraint that prevents direct continuation and use the existing supported path rather than inventing compatibility.

## Learning and review

Prioritize F01, then address the remaining genuine no-match families in the fixed evidence set. Preserve native distinctions and source-specific inference. Let observed evidence and the current learner determine literals, slots, bindings and complete assignments; do not hand-author generalizations merely to increase attribution.

For each substantial family, explain whether it lacked a definition, failed an existing candidate's complete-assignment conditions, was ambiguous, or remained blocked by recovery. Use current matcher inspection where needed. An empty stored assignment does not prove that no partial candidate existed, and a superficial resemblance does not establish a valid match.

Keep repeated occurrences separate from evidence diversity. A high-volume family dominated by a few raw variants does not independently justify broad slots or confidence. Preserve supported existing definitions through the established incremental process. Identify changed or retired definitions and their evidence rather than hiding regressions in a net coverage increase.

Treat unresolved recovery separately. If native recovery is the blocker, document the exact genuine examples and owning parser limitation; do not force them into new templates or invent recovered text. Any necessary algorithm/parser repair needs a clearly identified scope rather than being silently included as ordinary model learning.

## Verification and delivery

Use current learner verification tools and genuine retained production evidence to compare the baseline and candidate. Evaluate the targeted review evidence and established production coverage. Preserve unknown, ambiguous, partial and provisional outcomes honestly; do not pursue 100% classification by weakening assignment rules. Report whether evaluation evidence was used for learning; do not present training coverage as unseen-data accuracy or impose an unrequested holdout split.

Deliver an immutable candidate with hashes and baseline lineage, the exact added evidence inventory, changed-definition summary and a concise human-readable account of newly covered versus remaining cases. Include per-family occurrence and distinct-evidence counts, representative raw examples, and any regression or unresolved recovery limitation. Keep generated corpora, registries, shards and evaluation artifacts ignored or outside Git.

Prepare the concrete Pipeline handoff needed to receive the candidate into production through the existing publication/selection process. Learner candidate creation is not live activation. Preserve historical Run records and native evidence; do not re-ingest or rewrite them, replay stored generations, change operational model selection or restart services as part of this learning exercise.

This assignment improves recognition of CK3 errors. It does not repair the CK3/mod source bugs, implement cascade reporting, or change analytical report serialization; the latter has its own linked prompt.
