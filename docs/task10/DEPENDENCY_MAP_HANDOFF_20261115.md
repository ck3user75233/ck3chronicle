# Action 1 mechanical dependency map — Pipeline TREK-9

15 November 2026. The mechanical map is complete for Advisory's Action 2
interpretation under [the cleanup plan](ALPHA_CLEANUP_PLAN_20261113.md).
This delivers dependency evidence and explicit unresolved targets; shipping
dispositions and full dependency closure are not claimed.

TREK-9 checkpoint **CMT-476** and delivery **CMT-477** record the result and
limitations. The protected helper read back `receiver:advisory,handoff:pending`;
status remains `in_progress`. Advisory receipt is outstanding. CMT-430's earlier
L&D wheel receipt remains historical evidence and was not revoked.

Evidence directory:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\alpha-cleanup\action1-20261115`.
Start with its [readable map and reproduction instructions](../../.ck3chronicle/wip/alpha-cleanup/action1-20261115/README.md).
Generated evidence remains ignored. The original draft and raw traces are retained
in the parent directory; they are superseded as the current map, not overwritten.

## Source and mechanical coverage

All 228 analyzed source/packaging files correspond to commit
`9969fb4fb35d781ca88178821dd948b9f6b1f221` on `codex/alpha-cleanup`.
`source-correspondence.json` records committed/worktree hashes, exact byte and
LF-normalized equality, and later documentation changes. No implementation drift
was found. This handoff itself is a subsequent local documentation addition.

The map includes 26 supported route roots: the three console entrypoints,
seven Learner operations, ten Windows wrappers, three build views and three
runtime processes. Modulegraph2 2.3 expands imports; AST and current manifests
resolve registrations, selected executable payloads, resources and process
targets. PowerShell's parser records shell sites. PE import/delay-import tables
were read for 71 supplied native binaries, without loading or executing them.

Current v74 model and Learner external manifest pins verify. The selected payload
map includes all 62 manifest members and the 47 declared authoring inputs.
Authenticated model bootstrap, manifest-confined Learner imports, parser selection,
handler operation dispatch, reporting subprocesses, Windows GUI/Scheduler,
catalogs, package data and native helpers have separate evidence-bearing edges.
Checkout packaging declarations and frozen received wheel composition remain
separate views; neither is silently substituted for the other.

The unified graph has 14,116 nodes and 384,640 edges. It reuses 120 genuine
process profiles, retaining 243,248 pstats caller edges, 122,558 all-thread entry
observations and 99 child dispatch observations. Recorded trace hashes link to
93 byte-equal checkout Python files. Observed artifact paths remain distinct;
identity edges do not imply necessity or additional execution.

## Files for Advisory

- `nodes.json`, `edges.json`: full graph, with distinct static, observed,
  resolved-site bookkeeping and unresolved statuses. Shipping relevance and
  bounded dependency reachability are separate fields.
- `static-edges.json`, `observed-file-edges.json`, `routes.json`, `summary.dot`:
  compact inputs for ownership interpretation without loading every call edge.
- `source-correspondence.json`, `selected-correspondence.json`,
  `trace-identities.json`, `processes.json`: source/artifact/process identities.
- `questions.json`, `unresolved.json`, `site-resolutions.json`,
  `modulegraph-unresolved.json`: concrete remaining targets, source expressions,
  locations and grouped questions.
- `native-imports.json`, `powershell-sites.json`, `frozen-build-metadata.json`:
  native, shell and received build evidence.
- `verification.json`, `tool-versions.json`, `input-pins.json`,
  `artifact-pins.json`, the three extraction scripts: checks and reproduction.

There are 445 unresolved edges/sites, grouped into computed resource dataflow,
computed dispatch, shell callbacks, specialized helper targets and analyzer
missing imports/symbols. Two additional questions identify packaging composition
and trace/acceptance boundaries. Each site group supplies its exact members;
these are not 445 individually assigned component reviews. Modulegraph missing
symbols include imported attributes and optional platform branches, not just
potentially absent libraries.

## Verification and limits

Source correspondence, selected manifest/payload hashes, every retained trace
hash, graph endpoints and the pstats count against the draft pass. Python import
analysis and PowerShell parsing report no extraction failures; all 71 PE table
reads succeed. These checks verify the map, not product acceptance. No product
tests or runtime workflows were added or rerun.

Resource analysis is conservative rather than interprocedural path evaluation.
File-level imports overapproximate command execution; parser/model callers may
select other explicitly authenticated files. All-thread entries are not complete
caller graphs. Native import names do not establish native execution, OS loader
resolution, or COM/.NET transitive closure. Unobserved code remains unobserved.

The genuine evidence covers instrumented r2 plus the corrected Scheduler helper,
not final-ZIP/sign-in/console-closure/fresh-machine acceptance. Original archives,
captured evidence, runtime state and source implementations are unchanged.

Advisory next receives this delivery on TREK-9 and performs Action 2's functional
ownership overlay on TREK-21. Later inventory, component decisions, package builds,
installed acceptance and deferred cleanup retain their existing assignments.
TREK-9 remains open; earlier wheel receipts and unrelated follow-ups remain valid.

Final checkout readback also showed a new untracked `crash-analysis/` directory
(empty `runner.txt` and `symbols/`, timestamp 11:58 Hong Kong). It is not part of
this delivery, its origin is unestablished, and it was left untouched.
It is outside the analyzed src/tools/packaging source set. Existing unrelated
documentation changes were also preserved.
