# Action 3b — L&D: outer-package shipping inventory

Responsible team: **Launch & Distribution, TREK-10**. Receiver: **Advisory,
TREK-21**. Prepared for Owner issuance **after Pipeline delivers Action 3a**.
Authority: [cleanup plan](../task10/ALPHA_CLEANUP_PLAN_20261113.md),
[common instructions](WORKING_AGREEMENT.md) and current owner decisions.

## Start and inputs

Read root AGENTS.md and the [source baseline handoff](../task10/SOURCE_BASELINE_HANDOFF_20261115.md).
Continue on `codex/alpha-cleanup`. Through the absolute protected pilot helper,
refresh team-state launch-distribution and TREK-10/9/21/11/16. Read Pipeline's
actual Action 3a delivery and CMT-480 overlay; record their consumption on their
producer records without replacing earlier receipts.

Use the [mechanical map](../task10/DEPENDENCY_MAP_HANDOFF_20261115.md),
[ownership overlay](../task10/FUNCTIONAL_OWNERSHIP_OVERLAY_20261115.md) and
[Windows package handoff](../task10/LD_V74_PACKAGE_HANDOFF.md), plus:

- `.ck3chronicle/wip/alpha-cleanup/action3a-pipeline/`: `application-inventory.json`,
  `member-boundary.json`, additions, questions and summary from Action 3a.
- `.ck3chronicle/wip/alpha-cleanup/r2-archive-members.json`: original 1,612-member
  r2 inventory, including the outer manifest.
- `.ck3chronicle/wip/alpha-cleanup/action1-20261115/`: `native-imports.json`,
  `powershell-sites.json`, `processes.json`, `trace-identities.json`, routes and
  frozen outer-build/plan evidence identified by the handoff.
- `.ck3chronicle/wip/advisory-action2-20261115/`: ownership and question files.
- CMT-464, [focused review](../task10/ALPHA_FOCUSED_REVIEW_20261112.md) and
  `.codex-tmp/alpha-runtime-trim-20261112/verification.json`; CMT-459 Scheduler repair.

## Work

1. Join Pipeline's claimed member paths to the exact original r2 inventory.
   Inventory every remaining outer-supplied member: Python runtime/standard
   library/native dependencies, separately supplied chardet/ripgrep, launchers,
   setup scripts, guide/notices, operating utilities and the outer manifest.
   Use actual build/input provenance to resolve any boundary conflict. If an
   application's dependency is supplied by the outer builder, L&D inventories
   those bytes and links Pipeline's requirement; its functional owner is unchanged.
2. Assign **keep / exclude / uncertain** to each outer member. Carry forward the
   121 CMT-464 exclusions with their evidence. Preserve established dependencies;
   third-party status or non-observation alone does not establish disposability.
3. Resolve inventory-level O5–O7 questions using shell/native/resource edges and
   build inputs. Distinguish shipped files from Windows/COM/.NET prerequisites
   and user/generated data. Record material unresolved questions for the actual
   component owner. Keep O8's installed acceptance with TREK-16.
4. Identify additions/replacements, including the corrected Scheduler helper,
   and their source identity where available. Record supplementary-content
   recommendations for Action 5. Actual package builds remain Action 6b.
5. Compare the union of Pipeline and L&D original-member lists with the original
   inventory. Report missing members, duplicate claims, boundary conflicts and
   differing dispositions explicitly. Proposed additions remain separate and
   cannot conceal an omitted original member.

## Deliver and completion

Save outputs outside `.codex-tmp` in
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\alpha-cleanup\action3b-ld\`:

- `outer-inventory.json`: exact original archive path, SHA-256, producing input,
  functional owner, supported route/dependency, keep/exclude/uncertain, rationale,
  evidence references and recommendation for each outer member.
- `proposed-additions.json`, `component-questions.json`: same roles as Action 3a,
  including unavailable hashes explicitly for future bytes.
- `member-reconciliation.json`: exact set comparison of original members against
  both contributions, with counts and explicit missing/duplicate/conflict lists.
- `summary.md`: dispositions, boundary resolutions, OS prerequisites, evidence
  limits and continuation, with commands or adapter used for reconciliation.

Completion means every outer member is accounted for and the combined set comparison
is delivered; unresolved substantive decisions remain explicit for later work.
Record delivery on TREK-10 for Advisory. The next explicit resumption is
[Action 3c](ADVISORY_ALPHA_CONSOLIDATION_3C_20261115.md). Advisory retrieves **both** deliveries,
settles any remaining accounting conflicts and consolidates the all-member
inventory on TREK-21 before preparing exact Action 4 batches. Neither contribution
replaces the other's ownership or authorizes implementation, deletion or activation.
