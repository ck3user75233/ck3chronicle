# Action 2 — functional ownership overlay

Advisory, TREK-21, 15 November 2026. Action 1 **CMT-476/477** is suitable for
ownership interpretation within its stated limits. The source-bound map is
received on TREK-9 as **CMT-478**. TREK-21 checkpoint **CMT-479** and delivery
**CMT-480** record this overlay. This delivery supplies Action 3 inputs, not either team's
shipping inventory. The [numbered cleanup plan](ALPHA_CLEANUP_PLAN_20261113.md)
and [team responsibilities](../team-governance/README.md) govern the split.

## Evidence and coverage

Input: [Pipeline's technical handoff](DEPENDENCY_MAP_HANDOFF_20261115.md) and
`.ck3chronicle/wip/alpha-cleanup/action1-20261115/`. Advisory authenticated all
34 entries in its `artifact-pins.json` and all 228 current source-file hashes
against `source-correspondence.json`. They still correspond to checkpoint
`9969fb4fb35d781ca88178821dd948b9f6b1f221` on `codex/alpha-cleanup`.
The committed/worktree comparison allows the producer's documented LF normalization.

Protected refreshes covered Advisory team-state and TREK-21/9/10/17/19/20/16,
including later comments. CMT-477 supersedes the old draft continuation.
CMT-464 runtime trimming, CMT-459 Scheduler repair, CMT-460/461 natural-session
limits, CMT-403/414 Learner receiving, CMT-404/431 Watcher receiving and
CMT-424/432 Reporting receiving remain in force. No initial integration is reopened.

Outputs live outside `.codex-tmp`, at
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\advisory-action2-20261115\`:

| Artifact | Use |
|---|---|
| `source-ownership.json` | All 228 source/packaging files: hash, functional owner, purpose, record, route IDs and indices into Action 1 `static-edges.json` |
| `ownership-overlay.json` | All 14,116 graph nodes assigned to a functional or external/evidence responsibility group; original IDs retained |
| `boundary-edges.json` | Cross-group static edges with original kind/status, source location and static-edge index; bookkeeping and unresolved edges remain labelled |
| `unresolved-ownership.json` | All 445 residual edges/sites retain exact source, line, expression, target and Q-group, with responsible component |
| `groups.json` | Group purposes and receiving records |
| `cross-component-questions.json` | The exact questions below, with site references and expected return evidence |
| `verification.json`, `artifact-pins.json`, `build_overlay.py` | Coverage, input authentication, output identities and reproducible overlay adapter |
| `trek*.json`, `team-state.json`, request/receipt JSON | Protected coordination evidence; snapshots are dated, refresh before consuming |

The adapter joins/interprets Pipeline's graph; it does not re-extract dependencies.
Source owners total 35 Pipeline, 16 L&D, 121 Learner, 44 Reporting, six Watcher,
three shared-decoder files and three shared-logging files. Source-level assignment
does not transfer ownership of another component's functions in a shared CLI.
External Python/OS/third-party nodes have integration stewards, not invented
first-party implementation owners. Unmatched observed artifacts/functions remain
in an evidence-routing group: originating-component attribution needs authenticated
identity, not a guessed current-source match. These are not unclassified shipping
members. Every original ZIP member still needs Action 3 reconciliation.

## Functional ownership and placement

| Group / mapped implementation | Functional interpretation and boundary evidence | Inventory responsibility |
|---|---|---|
| `pipeline/*`, config/setup/doctor, command envelope, application CLI and `pyproject.toml` | Pipeline owns production composition, contract conversion, storage, public APIs and selection. `cli.py` dispatches to owning components; its location does not make Pipeline owner of report, capture or learning algorithms. | Pipeline TREK-9 wheel/internal resources; component owners answer semantic questions. |
| `watcher.py`, `harvester.py`, `exit_observer.py`, `playset.py`, `watcher_control.py`, `watcher_processing.py` | Watcher owns observed lifecycle/playset facts, capture and automatic API callers. `watcher_processing.py:13-15` imports ingestion/request-handler/retention interfaces; implementation of those APIs remains Pipeline. `pipeline/playsets.py` validates/stores the delivered facts. | Pipeline inventories these wheel members; Watcher TREK-18/19 retains caller/capture repair ownership. |
| `tools/template_learning/*`, selected model/Learner manifests and executable payload | Learner owns algorithm and authoring behavior despite the `tools` location. Action 1 maps 62 selected manifest members and 47 authoring inputs, registrations for seven operations and selected imports. `research_matching.py` has genuine execution evidence (CMT-458); its name is not an exclusion reason. | Pipeline inventories application payload; Learner TREK-17 supplies the current authenticated payload/catalog plan at Action 4. |
| `reporting/*`, `tools/reporting/*`, `tools/single_run_report/*`, reporting checks/examples | Reporting owns stored diagnostic analysis, source context, ranking/rendering, exports and compatibility routes. `reporting/stages.py:23` launches package stages, including `single_run/render_files.py`; these resolved edges defeat a filename- or non-observation-based dead-code claim. | Pipeline inventories wheel/resources; Reporting TREK-20 resolves only material support questions. L&D incorporates command/reference contributions. |
| `decoder.py` and its two comparison helpers | Shared decoder originates in Task 08C / Data Intelligence; physical source detection differs from lossless known-UTF-8 fragments. `decoder.py:221` imports chardet on the detection path. Learner retains authenticated copies and consumes fragment decoding; Pipeline integrates the application dependency. | Pipeline application requirement/copy correspondence; L&D native chardet payload; component semantics remain the shared-decoder owner and Learner caller. |
| `runtime_logging.py`, `journal.py`, `check_runtime_logging.py` | Existing Pipeline/shared backend owns handler configuration, paths and rotation. Journal supplies caller-local observations through it. Embedded authenticated copies remain component inputs, not permission for competing handlers. | Pipeline wheel/shared backend, Learner authenticated-copy correspondence, L&D runtime bundling. |
| `packaging/windows/*`, CPython/chardet/ripgrep/native and manual inputs | L&D owns outer runtime, setup presentation and supported launchers. `setup_gui_backend.py` consumes application setup; `startup.py`/`scheduler.ps1` operate supported process interfaces. Pipeline owns central configuration and runtime APIs. | L&D TREK-10 outer inventory, TREK-11 manual, TREK-16 exact installed observations. |
| Catalogs in `models/`, `packaging/models/`, `packaging/learners/` | Pipeline owns selection/catalog integration; Learner owns meaning and immutable model/parser/Learner identities. Checkout declarations and frozen wheel composition are distinct graph views. | Pipeline reconciles both in Action 3; receives Learner's coherent payload plan before Action 6a. |
| `tools/environment/*`, `tools/export_active_code.py`, comparison/review helpers | Execution/profiling/export support is distinct from the user runtime. Generic profiler targets are supplied by callers, not proof all possible targets belong in the bundle. Specialized learning/reporting helpers retain their component owner. | Pipeline/L&D identify actual original members and support relevance; Action 5 settles supplementary utility/manual content. |

Working misplaced code stays. No move is required by this overlay. The concrete
placement/purpose discrepancies are:

1. Broad package discovery includes learning helpers alongside supported authoring
   code. Directory membership cannot decide which to ship. The 78-helper pool
   remains provisional; the graph and exact inventory must drive bounded questions.
2. Old reporting wrappers can explicitly bootstrap checkout sources from a supplied
   runtime. `_compat.py:8-24` selects `CK3_REPORT_RUNTIME` and repository `src`;
   this is a different purpose from installed package stages. Preserve working
   wrappers pending the exact support/inventory answer; do not remove
   `single_run/render_files.py`, which the supported legacy renderer calls.
3. Shared decoder/logging source may appear in both application and authenticated
   Learner payloads. Copy placement does not transfer implementation ownership or
   authorize deleting a manifest member. Identity/manifest requirements remain.
4. Historical catalog payload declarations create the known shipping/copy problem.
   `pyproject.toml:157,288` explicitly lists the retired semantic-projection builder
   in two historical releases. This is metadata evidence, not evidence that the
   supported runtime executes that behavior. The 450 historical shipping exclusions
   remain required; immutable originals stay retained.
5. L&D's startup helper and Watcher's process control serve one workflow with
   separate owners. Carry CMT-459's actual Scheduler normalization fix into the
   later package; don't reinterpret Watcher's already received implementation as
   a new broad repair assignment.

## Exact unresolved cross-component questions

These are interpretation questions for Action 3 triage, **not dispatched Action 4
batches**. Action 3 adds exact archive members/hashes and materiality before
requesting a component decision. The JSON preserves machine-readable references.

| ID / owner and consumer | Exact question and evidence | Required return at the owning stage |
|---|---|---|
| O1 — Pipeline + Learner; L&D consumes | Which exact current catalog/resource paths and immutable identities replace the historical shipping entries while retaining all seven authoring operations? Use Q5, checkout/frozen build metadata, catalog-registration/manifest-member/authoring-input edges, and `pyproject.toml:28-40,157,288,417`. Which path changes address the demonstrated copy defect without breaking authenticated loading? | Action 3 member join and discrepancies; Action 4 Learner payload/selection plan with pins, Pipeline integration/path plan. Preserve 450 historical exclusions and original archives. |
| O2 — Learner to Pipeline | Are the caller-selected parser targets in `parsers/__init__.py:94` and `matcher_example.py:20-23`, plus `mirror_incremental_build.py:122`, needed beyond the already mapped selected paths for supported user authoring? Q2 retains seven exact expressions. Which remaining Q4 Learner helper targets materially affect shipping? | Exact supported input selectors, target members/identities and keep/exclude/uncertain rationale; genuine evidence only for material gaps. Do not infer support or obsolescence from helper names. |
| O3 — Reporting to Pipeline/L&D | Which original ZIP members, if any, invoke `_compat.py:24`, `tools/single_run_report/run.py:20` or `build_mod_supplement.py:8` under a supported installed or explicit-runtime route? Are required templates/settings packaged at those paths? Keep resolved package stages (`reporting/stages.py:23`) separate from these Q4 compatibility sites. | Inventory route-to-member correspondence, supported/legacy/development purpose and required resource paths. Preserve 5/3/20/5, full file inventories and shared JSON/ZIP; no historical-model lookup requirement. |
| O4 — Pipeline/shared decoder + Learner + L&D | Does the corrected inventory retain the decoder/logging copies actually required by authenticated selected manifests, with application chardet declared separately from bundled native bytes? Q1 resource sites and selected-correspondence/manifest-member edges locate the copies; `decoder.py:221`, `pyproject.toml:21` locate detection dependency. | Copy/member/hash reconciliation and consumer roles. Do not require detector execution on known-UTF-8 fragments or introduce separate decoder version/catalog machinery. |
| O5 — L&D with Pipeline interface input | Which final Windows members and OS prerequisites satisfy the shell/native edges, including Setup callback Q3 (`Setup.ps1:162,182`), Scheduler CMT-459 and supplied PE import names? The callback is assigned from `$Completed`; it is not evidence of a separately missing executable. | Outer member/native/runtime reconciliation and documentation of actual OS prerequisites. Resolve loader/material uncertainties using supported Windows evidence; PE names alone do not prove runtime resolution. Carry CMT-464 trim evidence. |
| O6 — Pipeline/L&D, component caller if implicated | Which of Q7's 50 unresolved analyzer edges / 72 missing nodes are real requirements of supported Windows routes rather than imported symbols or platform branches? | Match exact source edge/attributes to real module requirement and supplied member or OS dependency; retain uncertainty where unproved. Do not install or ship one package per missing symbol. |
| O7 — each component; Pipeline/L&D inventories | Which Q1/Q4 sites refer to packaged resources rather than user logs/corpora, config, SQLite/review state, generated exports or development comparisons? `unresolved-ownership.json` retains every exact site, including Watcher facts and Reporting exports. | Group by actual input/output role and supported route; report only material unaccounted members. Do not ship user data or dispatch 445 independent reviews. |
| O8 — L&D TREK-16; component defect owner | Which required final-artifact observations remain after Actions 6a/6b? Q6, CMT-460/461 establish instrumented r2 plus corrected source helper only. | Exact corrected ZIP/copy/extraction, scheduled route, sign-in, console/Codex closure survival and fresh-machine observation or explicit Owner disposition. This is existing acceptance scope, not a new graph-driven test campaign. |

## Inputs and next action for Action 3

Both teams use the same Action 1 directory, this overlay and the original
`.ck3chronicle/wip/alpha-cleanup/r2-archive-members.json` (r2 ZIP SHA-256
`d573147cbbfbeb031d65a0c499502e6c58ab98df5660085d1c4825892245db2f`).
Use [the all-file inventory](ALPHA_ALL_FILES_RELEVANCE_20261112.md) and its linked
`.codex-tmp/runtime-audit-20261112/alpha-all-files-relevance.json` as the earlier
1,612-member accounting, including the outer manifest. Earlier relevance/owner
labels are provisional where this functional overlay corrects them.

**Pipeline TREK-9:** `source-ownership.json`, `boundary-edges.json`,
`unresolved-ownership.json`, Action 1 `routes.json`, `static-edges.json`,
`selected-correspondence.json`, `frozen-build-metadata.json`,
`source-correspondence.json`, plus parent `build-metadata.json`,
`declared-build-resources.json` and `preservation-manifest.json`. Reconcile original
application/wheel code, resources and dependencies, with proposed additions.
The received wheel hash remains
`f9b89cd4b5974a274dee9c9886d2828287b6097f1e775570a4ec634099a1f2dd`;
its existence/receipt is not corrected-payload acceptance.

**L&D TREK-10:** the same overlay and original members, plus Action 1
`native-imports.json`, `powershell-sites.json`, `processes.json`,
`trace-identities.json`, outer plan edges and frozen build inputs. Consume
CMT-464 and [focused review](ALPHA_FOCUSED_REVIEW_20261112.md), including
`.codex-tmp/alpha-runtime-trim-20261112/verification.json`: 121 evidenced runtime
exclusions, not an application cleanup delivery. Track Scheduler CMT-459 as a
required later packaging input and include supplementary files/manifest/additions.

Each contribution returns member/path, hash, functional owner, keep/exclude/uncertain,
rationale, evidence and recommendation, identifying dependencies and material
questions. Advisory then reconciles their union against every original member
and proposed addition before preparing exact Action 4 batches. Action 5 settles
supplementary content; builds remain Actions 6a/6b. The owner issues those
assignments using the existing numbered prompts; readiness does not dispatch them.

## Limits

Verification is input authentication, graph/overlay coverage and documentary/source
interpretation. No runtime workflow or product acceptance was rerun. Static imports
overapproximate execution; identity does not establish necessity; non-observation
does not establish dead code. Unresolved computed paths, analyzer symbols and
native OS/COM/.NET closure remain visible. No new active banned behavior was
established by this review. No implementation, archive, package, runtime selection,
Git refs/index or deferred cleanup was changed. TREK-21 remains open for later oversight.
