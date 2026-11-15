# Alpha package verdict — 12 November 2026

**Superseded file classifications:** use [Every alpha file: relevance assessment](ALPHA_ALL_FILES_RELEVANCE_20261112.md).
That report covers all 1,612 ZIP files individually: 338 relevant, 562 not relevant,
712 not sure, with rationale/evidence/recommendation/owner for each. The 1,062
provisional keeps below were not individually established as relevant and must not
be used as approval. The 78 helper exclusions remain recommendations within NOT
SURE until Learner resolves their use. The legacy render_files.py dependency is
now confirmed relevant. Separate IDLE/Turtle-demo payloads add 112 not-relevant
files beyond the 450 historical files. Earlier totals below are retained history.

**Yes: the proposed r2 alpha is over-inclusive. It ships explicitly retired code,
historical model/Learner archives and a separate pool of development helpers. It
should not ship in its current form.** The runtime tracing report was evidence
for this assessment, not the requested shipping verdict; this document supplies
that missing result.

## Shipping disposition

Exact scope: all 1,611 payload files in r2, ZIP SHA256
`d573147cbbfbeb031d65a0c499502e6c58ab98df5660085d1c4825892245db2f`.

| Decision | Files | Meaning |
|---|---:|---|
| Exclude historical releases | **450** | 379 historical Learner files across eight releases; 71 historical model files across five releases. Owner explicitly excludes archive retention from alpha shipping. |
| Proposed exclusion: development helpers | **78** | Extra Python scripts outside current Learner's declared self-contained distribution. Learner must confirm the final supported dependency closure. |
| Explicit unresolved decisions | **21** | Four application/reporting modules, eight old-parser files, nine native Python test-helper candidates. Named below. |
| Retain provisionally | **1,062** | Current application, selected model/Learner, supported authoring tools, platform/dependencies, launchers, guide and notices. Not a claim that every file executes or is irreducible. |

**[Every-file disposition, rationale and helper operands](ALPHA_SHIPPING_DISPOSITION_20261112.md)**
is the actual keep/exclude/review list. Machine-readable equivalent:
`.codex-tmp/runtime-audit-20261112/alpha-shipping-disposition.json`.
Exclusion means removal from the next wheel/ZIP, not deletion of development
archives or repository history. The 78-helper list is a shipping recommendation,
not a claim all 78 are obsolete or dangerous.

## Confirmed deprecated payload

Two archived copies of `build_semantic_projection_catalog.py` ship under:

- `runtime/share/ck3chronicle/learners/releases/bac89011106e2fcd8e48ebc5a14f9c3dd4304e68d35d79ac3401a7c749c76f0b/template_learning/`
- `runtime/share/ck3chronicle/learners/releases/cff09dcdc1ef6ea063c589850ad37d1d2711a52e7bc766877422ffda96e1452e/template_learning/`

This is confirmed retirement, not inference from a name: Task06B's removal list
explicitly names the generator, and BAN-004 rejects a separate runtime semantic
projection stage. These old scripts reference removed classification/parser
interfaces. No current supported execution was found; v74 uses its current
parser/matcher/contracts. Their presence proves obsolete source is shipped, not
that the banned stage is running in production. Exclude their containing historical
releases from the alpha; preserve immutable archive originals elsewhere.

The remaining historical files are nonselected archive content, not automatically
deprecated algorithms. Their exclusion follows the Owner's shipping scope.

## Confirmed extra helper pool

The wheel discovers `template_learning*` from `tools/`, so it includes more code
than `learner_loader.FILES`, the explicit current self-contained Learner payload.
The **78 extra non-parser Python scripts** are all outside that file set. AST
inspection found no imports of those extra modules from current application code
or that Learner file set; none appears in the measured real workflows. The full
table records their actual CLI operands and data-file references, not just names.
Dynamic or externally invoked specialist workflows still require Learner review.

Concrete code-based examples:

| Shipped helper | What its implementation does | Shipping recommendation |
|---|---|---|
| `evaluate_nlp_clues.py` | Requires external dataset/protocol/package identity/NLTK-data/dependency directories; imports NLTK from the caller-supplied dependency root. This is a separately provisioned analysis workflow, not included ordinary training. | Exclude from alpha; retain research source pending Learner decision. |
| `report_production_semantics.py` | Consumes named experiment products such as production-gain-traces.json, removed-template-analysis.json, training-corpus-comparison.json and inherited-key-witnesses.json. | Exclude the experiment-report helper; its name alone does not establish banned semantic projection. |
| `check_character_dates.py` | Requires experiment and baseline directories, reads corpus.json and baseline package manifests, inspects specific date/character evidence groups. | Exclude from ordinary user payload; Learner owns future reusable-check disposition. |
| `verify_gap_candidate.py` | Requires a preflight dataset and an original named three-message review shard; checks specific frozen candidate cases. | Exclude this bounded verification helper from alpha. |
| `recover_large_candidate_export.py` | Performs streaming recovery of a pinned research export, strips designated research-only fields, and invokes native export validation. | Exclude specialized recovery tool; do not mislabel this implementation as the banned semantic-projection classifier. |
| `location_candidate_experiment.py` | Reads an experiment root's config/catalogs, backs up SQLite and obtains stored evidence through HandlerClient; also supplies helpers imported by other experiment tools. | Exclude experiment orchestration from alpha; shared helpers make blind repository deletion unsafe. |

**77 of the 78 are tracked in Git; `evaluate_nlp_clues.py` is untracked in the
current working tree.** All 78 shipped bytes match their current source files.
Thus this is principally overly broad packaging, not files accidentally copied
from an unrelated temporary directory. Being tracked is not a reason to ship.
Being untracked is not alone proof of obsolescence; other uncommitted delivered
product code also exists in this checkout.

The helper pool exists. Its subdivision into disposable one-offs versus frequently
useful utilities is **not yet established** by invocation history. Learner must
make that source-maintenance decision. There is no evidence-backed proposal yet
to delete all 78 from Git or consolidate them all into a utility command.

## Keep current functionality

Retain the selected v74 model and current self-contained Learner, parser v1.9,
matcher, rules, logging dependencies and the public learning/registry/evaluation/
publication/review commands. Actual workflows entered `research_matching.py`:
its research-sounding name is not a reason to exclude it. Preserve unexercised
supported review modes through the authenticated FILES/operation contract.

## Remaining decisions, not hidden in the totals

- **Pipeline/Reporting:** `ck3chronicle/command_envelope.py` and
  `ck3chronicle/reporting/single_run/{combine.py,render_files.py,select_files.py}`.
  These shipped modules were not observed; current reporting runs different stage
  paths. Owner must establish supersession/external compatibility before exclusion.
- **Learner:** top-level `template_learning/parsers/v1/{parser.py,manifest.json}`
  and `v1_7`/`v1_8` each containing parser.py, manifest.json and recovery_rules.json.
  These eight files are outside selected v1.9. Resolve supported explicit parser
  selection before removing them. Historical *release-directory* parsers are
  already included in the 450 archive exclusions above.
- **L&D:** nine `runtime/DLLs/` candidates: `_ctypes_test.pyd`, `_testbuffer.pyd`,
  `_testcapi.pyd`, `_testclinic.pyd`, `_testconsole.pyd`, `_testimportmultiple.pyd`,
  `_testinternalcapi.pyd`, `_testmultiphase.pyd`, `_testsinglephase.pyd`. Names flag
  these for native dependency review; Python call tracing did not audit DLL use.

No other file is declared safe to delete merely because a trace omitted it.
No wider security/dangerous-code assessment has been established by this audit.

## Implementation ownership and next delivery

Learner receives this exact **450 archive + 78 helper** disposition, resolves its
eight parser files and supported command closure, and supplies Pipeline the
shipping file selection and matching catalog/pins. Pipeline owns wheel assembly
and the four application-module decisions with Reporting. L&D owns the native
runtime candidates, corrected Scheduler helper, resulting ZIP/manual and copy
verification. Re-run affected genuine workflows against the corrected exact
artifact. Catalogs and wheel RECORD must be regenerated coherently; never prune
authenticated releases in place.

[Learner handoff](LEARNER_ALPHA_PAYLOAD_CLEANUP_PROMPT_20261112.md) now starts from
this disposition. **No corrected wheel or ZIP has yet been delivered.**
