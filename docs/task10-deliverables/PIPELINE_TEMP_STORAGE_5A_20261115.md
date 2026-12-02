# Action 5a — Pipeline temporary-storage rationalization

Owner: **Pipeline**, in a separate maintenance record. Advisory coordination:
**TREK-21**. Prepared for Owner issuance **after Action 5 and before Actions 6a/6b**.
This brings forward the storage work previously deferred to Action 7 in the
[cleanup plan](../task10/ALPHA_CLEANUP_PLAN_20261113.md). TREK-22 is the completed
assessment input, not the maintenance assignment.

## Outcome and startup

Measure `C:\Users\nateb\Documents\ck3chronicle\.codex-tmp`, identify space that
can be recovered without losing needed work, deliver a concrete removal manifest,
then execute only the Owner-approved batch. The November 11 measurement of
195,402,087,910 logical bytes is historical, not current usage or a recovery target.

Read root instructions, current plan/status/handoff, source baseline, development
environment and protected Trekker pilot guidance. Preserve `codex/alpha-cleanup`.
Refresh `team-state pipeline`, task-list and TREK-21/22/9/10/11/16; read actual
later delivery/receiving comments and linked technical handoffs. Find the existing
maintenance record if one has since been created; otherwise register this
Owner-issued assignment with `team:pipeline`, producer Pipeline and receiver
Advisory. Link TREK-21, TREK-22 CMT-443/444 and this prompt. Do not reopen TREK-22
or treat TREK-9's application build as storage-cleanup authorization.

Use the delivered Action 1 map, source-preservation evidence, latest received 4e
shipping plans, current Pipeline 4d inputs and actual Action 5 outputs. Read later
L&D caller-review results as relevant, including CMT-519 or its successor; a
shipping exclusion does not authorize deleting its original artifact.

## Inventory and protection before deletion

1. Keep all reports, manifests, approvals and receipts in a dedicated ignored
   `.ck3chronicle/wip/` directory outside `.codex-tmp`. Record its absolute path.
   Inventory only the named target; other large directories may be reported as
   out-of-scope observations, not added to a removal batch.
2. Before deeper traversal identify registered Git worktrees, nested repositories,
   reparse points/junctions, active processes and runtime/install paths. Exclude
   these from ordinary recursive cleanup. Measure immediate child directories,
   then investigate the largest relevant groups: file counts, logical bytes,
   modification ranges, ownership and purpose. Distinguish logical totals from
   measured volume free space; do not claim duplicate bytes or recovery from size
   alone. Report inaccessible entries rather than assume they are disposable.
3. Build an explicit protected-input list from Pipeline's exact payload/source
   allowlist and assembly recipe, L&D runtime/tools/manual inputs, Action 5's final
   source mapping and retained evidence references. Resolve links to actual files
   under `.codex-tmp`: some active inputs and genuine traces still live there.
   Preserve their paths as well as bytes while downstream consumers use them.
   Exclude active writing areas; coordinate with the owning team before any batch
   could overlap current work. Do not silently relocate referenced inputs.
4. Classify exact paths **Keep**, **Remove candidate**, or **Unresolved**. Each
   candidate records absolute path, file count/bytes, owner/purpose, references,
   specific reason it is no longer needed, and verified retained replacement where
   applicable. Split mixed directories. Old age, a temp name, nonshipping status,
   or absence from a search alone is insufficient. Reuse the dependency map; this
   is a retention/active-use/uniqueness review, not another architecture analysis.
5. Preserve unique source or evidence, immutable deliveries without an explicit
   retention disposition, Git recovery archives, installations, rollback material,
   genuine acceptance/training traces and all current build inputs. Preserve the
   complete canonical Trekker store and `.ck3chronicle/retained-releases/`, both
   outside this target. Keep historical worktree `.codex-tmp/pipeline-inspection`
   excluded unless separately assigned a Git-aware retirement. Use metadata and
   current handoffs first; historical source or rejected designs are not execution
   instructions and should not be opened without a bounded stated need.

## Concrete approval and execution

Deliver the exact proposed removal manifest, expected logical recovery, protected
paths and unresolved/deferred items. Finish reference/replacement verification
before asking for approval. **Stop for Owner approval of this exact manifest before
deleting**, preserving the original maintenance contract's requirement. This
sequencing change does not approve any deletion or infer approval from elapsed time.

After approval, recheck candidate identities, active use and owning-team updates.
Resolve every absolute target strictly beneath the named `.codex-tmp`; reject the
root itself, escapes, reparse traversal, protected overlaps and registered worktrees.
Use native PowerShell `Remove-Item -LiteralPath` for validated approved targets;
do not compose deletion across shells. If a target changed or a check fails, skip
or stop and report it; do not expand the batch or replay an uncertain operation.

Verify approved targets gone, protected inputs still present with required hashes,
and Git working-tree/index/ref state unchanged by cleanup, accounting for any
coordinated concurrent source changes rather than claiming an atomic snapshot.
Report actual successes, failures/skips, logical bytes removed and observed volume
free-space change separately. No minimum number of bytes must be reclaimed.

## Delivery and sequencing

Record inventory, exact manifest/approval, execution receipt, verification limits
and deferred paths on the maintenance record for Advisory. Name any measured
storage constraint affecting builds. Action 5a may finish with a safe approved
batch, no safe candidates, or an explicit Owner deferral; uncertain retention cases
remain protected and do not become product dependency blockers.

Tell Pipeline TREK-9 and L&D TREK-10 which input paths are preserved and whether
the batch is complete before builds resume. Actions 6a/6b still need their actual
component/manual inputs. Action 7 later accounts for anything deliberately deferred
until after builds/acceptance; it does not repeat the inventory or silently extend
the deletion approval. No build, service activation, source cleanup or new runtime
installation is part of this maintenance assignment.
