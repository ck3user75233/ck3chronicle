# Learner — incremental CK3 1.20 model refresh with regression control

> Current Owner direction, 2026-11-07: finalize TREK-17 for release and perform a
> bounded recent-shard review. Follow the [current Learner continuation](TASK10_LAUNCH_COMPLETION_20261107.md#learner-continuation--trek-17).
> Fresh latest-five-Run lineage still selects operational 4ac4…; TREK-17 adoption
> is not established. Broader template-reconsideration research is not a launch gate.

Prepared for Owner issuance, 2026-10-14. Recipient: **Learner team**.
Checkout: `C:\Users\nateb\Documents\ck3chronicle`.

## Outcome and authority

The Owner wants the production release candidate updated from recent genuine
CK3 1.20 evidence **before final Task 10 acceptance**. Use error logs generated
over the last two to three days to improve the existing model incrementally,
with tight control over regressions in settled templates. More input or a higher
match rate does not by itself establish a better model.

When issued, this authorizes input inventory, the existing incremental-learning
workflow, genuine baseline/candidate evaluations and export of a new immutable
model package into isolated delivery storage. Deliver the candidate and concrete
Pipeline receiving instructions. Do the work, not just propose another study.

The new package is intended for the production release under review. Learner
delivery is followed by Pipeline application integration and Launch & Distribution
bundle/affected acceptance updates. This chat does not activate the live system,
rewrite stored Runs, change production selections, restart services or publish
to Git/remote hosting. No CK3/mod source edits are authorized. Existing deferred
ingestion/retry and Watcher diagnostics/startup work remain deferred.

## Retrieve current work and avoid a duplicate learning exercise

Read root instructions, `tools/template_learning/AGENTS.md`, current plan/status/
handoff, `docs/RELEASES.md`, `docs/TASK09_RELEASE_BASELINE.md`,
`docs/task09-deliverables/RELEASE_BASELINE_LEARNER.md`,
`docs/user/RELEASE_REFERENCE.md`, and current Learner/Pipeline technical handoffs.
Read `docs/LEARNER_RECLAMATION_RECEIPT_20261009.md`: some historical native candidate
payloads were deliberately retired, while production artifacts and original
training inputs were preserved. Do not assume every old registry base still loads.

Also read `docs/LEARNER_REVIEW_SHARDS_INCREMENTAL_PROMPT.md` (October 13). It targets
an older fixed five-Run set. This assignment expands the learning objective to
the current recent-log window and tightens regression controls. Reuse valid
prior work and disclose any overlapping input/build already underway; do not
launch competing builds against the same registry or duplicate its delivery.

Use only the protected tracker helper and canonical store:

```powershell
$pilotNode = 'C:\Program Files\nodejs\node.exe'
$pilot = 'C:\Users\nateb\Documents\ck3chronicle\tools\work_state\pilot.mjs'
& $pilotNode $pilot team-state learner
& $pilotNode $pilot task-list
```

Read the actual relevant task IDs and later comments with `task-show`, including
existing learning work, Pipeline and Task 10 packaging/acceptance records. If this
learning assignment has already been enrolled, continue it. Otherwise, on Owner
issuance enroll this real assignment under `team:learner`, producer Learner,
receiver Pipeline using the pilot's documented syntax; record the returned ID.
Do not repurpose TREK-14's documentation contribution or invent a task ID. Tracker
operations are serial. Checkpoints must distinguish candidate, export, receiving,
production adoption and activation. No dispatch of other teams is implied.

## 1. Freeze the input window and release baseline

Use **the 72 hours ending at the initial inventory observation** as the default
interpretation of "last 2–3 days". Record that fixed start/end in UTC and Hong
Kong time. Do not keep expanding the corpus as new sessions arrive mid-build.
Select by genuine session/source-log/capture times; explain the chosen basis.
Processing timestamps, Run-ID dates and copied-file modification times are not
interchangeable with the time the CK3 log was generated.

Start navigation with `.codex-tmp/last-five-analysis-20261014/runs.json` and
`REPORT.md`. That review lists `20261012-Z1OQUS`, `20261012-7YAQCI`,
`20261013-YKKUEA`, `20261014-Y596S4` and `20261014-0ZU471`, captured October 12–14
Hong Kong time. These are pointers, not a complete or permanently fixed input
list. Check protected captures for further in-window inputs, including captures
without stored Runs. Never train on a still-changing live CK3 log.

For each input record full path, full-file SHA-256, size, relevant timestamps,
capture/Run IDs where available, playset association and CK3 build/version
evidence. Verify 1.20 from associated debug/version evidence where available;
the Owner identifies 1.20 as the target, but date or a mod's name alone does not
prove the game version. Mark unavailable version evidence honestly. Deduplicate
identical full-log hashes, not distinct Runs with superficially similar messages.
Preserve full native bytes, headers, wrappers, continuations and locations.

Distinguish the baseline in the release candidate from the package that processed
historical Runs. At preparation, repository selection is model
`2b12932103f3a3111a4e1880`, manifest
`02c70654c3ffa9678df80108985206a12c92bb67b0c36311fbec393b329e1505`;
the recent five stored Runs record older package `4ac4e8ee92346e6d14eacfbf`.
Refresh actual pins and compatible Learner/parser/rule identities. Compare new
coverage against the **candidate's current model**, not only old stored shard
counts, which may already be improved by that baseline. Do not infer live
process identity from repository selection.

Use explicit paths/isolated state. Inspect command effects before invocation:
Learner operations can write journals and registry state, while product clients
may start a database handler. Existing metadata and protected files suffice for
input discovery; do not start production services to fill inventory gaps.

## 2. Use shards for investigation; full protected logs for the cumulative workflow

The supported registry inventories protected complete `error.log` inputs,
maintains parser-bound feature caches, and builds against a prior native model
with cumulative evidence. Its additive path keeps settled definitions available
and returns evidence without a unique complete supported assignment, including
provisional/unresolved members, to discovery. Verify those semantics against the
exact retained executable selected, not merely today's editable source.

**Default route:** continue the compatible production-lineage registry/native
candidate with its prior evidence and the selected new complete logs. Use native
review shards/manifests to prioritize unexplained families and trace their
original context. Do not learn a replacement model solely from shard fragments,
report group labels, SQL-rendered strings or a handful of representatives.
Shards omit already classified evidence and cannot establish preservation of
settled behavior. A historical shard is also specific to its processing package.

Authenticate the required previous native bundle, registry, caches and retained
input inventory before building. A compact runtime model alone is not necessarily
a valid incremental seed. Keep the same Learner implementation, parser, rules
and threshold required by the existing additive contract. Do not edit registry
JSON, forge identities or mix cross-version caches to bypass compatibility checks.

If the required previous native evidence has been retired or is inaccessible,
finish input/regression inventories and identify the exact missing base and the
smallest supported reconstruction path from retained genuine inputs. Do not
silently start a fresh whole-corpus model or resurrect deleted experiments.
If a distinct supported shard-derived learning route is proposed, document its
baseline-preservation mechanism and native evidence requirements before choosing
it; it must still pass the full-log regression checks below.

Use an isolated copy of valid working registry state and fresh output locations,
preserving the original. Sync new evidence as `candidate`, review its inventory,
then admit only the selected hashes to training through the supported commands.
Keep original corpus/roles and record exact addition order and batch boundaries.
Use small, attributable batches with comparisons at each checkpoint; do not keep
building after the first regression and hope a later batch hides it.

## 3. Protect settled meanings, especially variable-versus-literal boundaries

Before admitting new input, capture a baseline contract inventory and genuine
evaluation results. Use the retained production build's **73-log evidence basis**
where readable, plus the new logs evaluated with the unchanged baseline. Reuse
exact applicable prior results; identify gaps rather than manufacturing evidence.
Refresh the original inventory from the baseline handoff, not a new directory
scan that happens to contain 73 files. No unrequested holdout split is required;
state which evaluation evidence was also used for learning.

For every changed/added/retired definition and every changed assignment, compare:

- Literal wording, slot positions/types/boundaries and captured values; pay
  particular attention to keys, names, locators and variable-length reasons.
- Source/emitter applicability, context/wrappers, continuation/supporting-entry
  structure and exact native reconstruction.
- Complete selected assignment, template/provisional/unresolved status, diagnostic
  identity and aggregation/occurrence accounting. New definitions can change
  selection even if old template bytes were preserved.
- Gains, losses and changed interpretations separately, by log and affected
  family. Separate harmless provenance/model-ID differences from semantic changes.

**A repeated variable value must not become a literal merely because it dominates
the new sample.** Show actual distinct values/formulations and supporting logs
separately from occurrence volume. Historical genuine alternate values are
regression witnesses. Likewise prevent established diagnostic wording from being
swallowed by a broader variable slot, unrelated families being merged, or settled
records losing complete assignments. Existing valid variable boundaries remain
protected even if recent logs repeatedly contain only one value.

The recent analysis includes highly repetitive families, such as missing-faith
messages dominated by particular faith names. Inspect the actual evidence; a
large frequency is not independent evidence of literalness, diversity or certainty.
Do not invent reweighting, duplicate-stripping or new sampling/inference rules
to solve this within an ordinary model refresh. Preserve complete input and use
the existing inference/retirement safeguards; surface an algorithm defect if those
safeguards fail.

Required release disposition: **no unexplained or unapproved regression in settled
behavior**. A net coverage gain cannot offset a loss hidden elsewhere. Review all
semantic differences, with before/after genuine examples for each affected
definition/family. Proposed corrections to a previously wrong settled definition
need an explicit documented disposition; do not disguise them as preservation.
Unknown/provisional outcomes are acceptable when evidence is insufficient.

If a batch fails, preserve its identity and evidence and stop it advancing toward
production. A safe narrower candidate may be delivered with explicit excluded
inputs and remaining limitations; do not claim the full requested refresh passed.
Report any required algorithm/parser/rule change as bounded follow-up rather
than patching a retained release, hand-editing templates, weakening thresholds
or inventing synthetic cases. Model-only learning does not require a new Learner
release; changed executable/rule bytes do require their normal new identity.

## 4. Control output growth and deliver the new model

Use one bounded experiment root with a file/size inventory. Preserve original
logs, the authenticated baseline, candidate/rollback evidence and compact reports.
Reuse valid caches and avoid duplicate full-model/evaluation dumps. Record growth
at each batch and identify disposable intermediates; no new deletion or retention
policy change is authorized. The previous reclamation does not justify discarding
the baseline needed for this regression review.

Deliver `docs/LEARNER_CK3_1_20_INCREMENTAL_HANDOFF.md` containing:

1. Exact baseline and new input inventory/window, with game-version evidence and
   any unreadable/missing inputs; rationale for the full-log/shard roles used.
2. Retained Learner/parser/matcher/selector/rules identities, compatible registry
   base, settings, ordered additions, commands and actual build/journal receipts.
3. Definition/assignment regression report, especially variable-to-literal drift,
   and coverage gains/remaining unresolved cases with genuine examples. Include
   older-log preservation results separately from recent-log gains.
4. New immutable model package ID/manifest hash/payload correspondence and
   compatibility, exported through the existing procedure; no edited old release.
   Describe observed CK3 1.20 coverage, not a claim of exhaustive version support.
5. Exact Pipeline receiving inputs and prior-package rollback pins. Pipeline
   integrates the reviewed model into a fresh application artifact; L&D builds
   a new identified Windows candidate and updates version/model/manual references.
   Final acceptance uses that combination, rechecking affected paths and retaining
   valid unchanged evidence. Do not accept the old package as satisfying this
   newly requested refresh or infer that local registration activated production.

Keep corpora, registries, native evidence and evaluation payloads ignored. Deliver
readable findings and exact artifact pointers on the actual producer record;
receiving belongs separately to Pipeline and L&D. Do not require the Owner to
relay evidence already in the handoff/tracker. If receiver continuation needs
issuance/resumption, identify its precise action without dispatching it yourself.

This new Owner direction adds a reviewed model refresh before final acceptance;
older "no new model work for Task 10" statements do not override it. It does not
reopen the unrelated deferred ingestion/startup redesign. End with the candidate's
actual readiness, regressions (including zero if demonstrated), evidence limits
and the concrete next receiving action.
