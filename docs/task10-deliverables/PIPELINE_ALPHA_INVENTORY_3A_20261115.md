# Action 3a — Pipeline: application and wheel shipping inventory

Responsible team: **Pipeline, TREK-9**. Receiver: **Advisory, TREK-21**;
L&D TREK-10 consumes the member mapping for Action 3b. Prepared for Owner issuance.
Authority: [cleanup plan](../task10/ALPHA_CLEANUP_PLAN_20261113.md),
[common instructions](WORKING_AGREEMENT.md) and current owner decisions.

## Start and inputs

Read root AGENTS.md and the [source baseline handoff](../task10/SOURCE_BASELINE_HANDOFF_20261115.md).
Continue on `codex/alpha-cleanup`. Through the absolute protected pilot helper,
refresh team-state pipeline and TREK-9/21/10/17, including CMT-477/478 and CMT-480.
Read the [mechanical map handoff](../task10/DEPENDENCY_MAP_HANDOFF_20261115.md)
and [functional ownership overlay](../task10/FUNCTIONAL_OWNERSHIP_OVERLAY_20261115.md).
Record actual consumption of the overlay on TREK-21.

Use these existing inputs beneath the checkout:

- `.ck3chronicle/wip/alpha-cleanup/action1-20261115/`: `routes.json`,
  `static-edges.json`, `selected-correspondence.json`, `frozen-build-metadata.json`
  and `source-correspondence.json`.
- `.ck3chronicle/wip/advisory-action2-20261115/`: `source-ownership.json`,
  `boundary-edges.json`, `unresolved-ownership.json`, `cross-component-questions.json`.
- `.ck3chronicle/wip/alpha-cleanup/`: `r2-archive-members.json`,
  `build-metadata.json`, `declared-build-resources.json`, `preservation-manifest.json`.
- [Final application handoff](../task10/PIPELINE_FINAL_APPLICATION_HANDOFF.md):
  received wheel `f9b89cd4b5974a274dee9c9886d2828287b6097f1e775570a4ec634099a1f2dd`,
  its installed inventory and frozen composition. Use the earlier
  [all-file assessment](../task10/ALPHA_ALL_FILES_RELEVANCE_20261112.md) as evidence,
  correcting provisional ownership/relevance labels with the delivered overlay.

## Work

1. Mechanically join the received wheel/installed inventory to original r2 ZIP
   members by installed path and recorded content identity. Identify every
   application-wheel-derived member, including package metadata, templates,
   current and historical Learner/model resources and bundled first-party tools.
   Return missing, ambiguous or modified matches explicitly. Directory prefixes
   alone do not establish that a member came from this wheel.
2. For every identified member assign **keep / exclude / uncertain**, using the
   shared graph and ownership overlay. Preserve supported non-banned dependencies.
   Carry the 450 historical-file shipping exclusions forward while preserving
   archive originals. Keep packaging responsibility separate from Learner,
   Reporting and Watcher implementation ownership.
3. Join questions O1–O4/O6/O7 to actual members and supported routes. State only
   material unanswered questions for Action 4; graph absence or a helper filename
   is not exclusion evidence. Record package/native requirements supplied by L&D
   as cross-boundary dependencies rather than claiming their ZIP bytes here.
4. List proposed additions or replacements separately from original members.
   Identify source/resource path and purpose; where future bytes are not yet built,
   leave their hash unavailable explicitly. Reuse existing dependency extraction.

## Deliver and completion

Save outputs outside `.codex-tmp` in
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\alpha-cleanup\action3a-pipeline\`:

- `application-inventory.json`: one row per claimed original ZIP member with
  exact archive path, SHA-256, wheel/installed path, functional owner, supported
  route/dependency, disposition, rationale, evidence references and recommendation.
- `member-boundary.json`: exact claimed original-member paths and correspondence;
  ambiguous/unmatched joins separately. This is L&D's Action 3b boundary input.
- `proposed-additions.json` and `component-questions.json`: exact proposed paths,
  purpose and available identities; material questions with member/site references,
  responsible team and required return evidence.
- `summary.md`: counts by disposition, join coverage/discrepancies, evidence limits
  and exact continuation. Include the commands or adapter used for the joins.

Completion means every wheel-derived original member is accounted for, all joins
are supported or explicitly unresolved, and questions/additions are concrete.
Uncertain dispositions are a valid output for the later component-decision stage.
Record delivery on TREK-9 for Advisory and name L&D as the Action 3b consumer.
After 3b, Advisory receives both in explicit
[Action 3c](ADVISORY_ALPHA_CONSOLIDATION_3C_20261115.md).
This task delivers inventory and recommendations. Wheel repairs/builds are Action
6a; component decisions are Action 4; repository/archive deletion and temp cleanup
remain separate. Preserve all current implementation and retained artifacts.
