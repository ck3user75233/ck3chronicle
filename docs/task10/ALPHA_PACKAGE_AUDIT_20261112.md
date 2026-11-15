# Alpha package audit — 12 November 2026

## Superseded as an activity assessment

The Owner requests measured real-workflow execution rather than static activity
inference. The inventory below remains packaging/provenance evidence only:
source equality identifies the revision; names/comments are investigative leads;
neither establishes use. The active/current counts are NOT measured active-code
counts and must not authorize cleanup. See
[runtime capability audit](RUNTIME_CAPABILITY_AUDIT_20261112.md) for observed
functions, processes, genuine inputs and explicit unexercised capabilities.

The Owner clarified that preserving historical releases does not authorize
shipping the archive in an alpha user package. Users must still receive current
Learner/parser/tools so they can build their own models. This is an inventory and
handoff, not a deletion or replacement-wheel delivery.

## Report and evidence

[Per-file inventory](ALPHA_PACKAGE_FILE_INVENTORY_20261112.md) classifies every one
of the r2 manifest's 1,611 payload files, with rationale and evidence for each.
The manifest itself is separately identified packaging metadata. The input ZIP
is r2 SHA-256 `d573147cbbfbeb031d65a0c499502e6c58ab98df5660085d1c4825892245db2f`.
The application wheel input is `f9b89cd4b5974a274dee9c9886d2828287b6097f1e775570a4ec634099a1f2dd`.

Reproduction: `.codex-tmp/alpha-inventory-20261112/audit.py`; detailed JSON
`inventory.json` includes hashes, source correspondence, incoming import/dispatch
references, filename flags and opening comments. `summary.json` contains counts
and the complete uncertainty list. No third-party static analyzer was installed:
Python stdlib AST analysis plus explicit dynamic-dispatch review supplies the
bounded evidence. No archived code was executed.

The three categories mean:

| Category | Files |
|---|---:|
| Active/current, including support payload | 1,065 |
| Deprecated/not-active historical distributions | 450 |
| Uncertain; owner review required | 96 |
| Total manifest payload | 1,611 |

- **Active/current:** current command/import graph, selected authenticated v74
  model/Learner closure, or support payload such as Python, dependencies, launchers,
  documentation and licenses. This does not mean every file executed in a test.
- **Deprecated/not-active:** 450 files in nonselected historical model/Learner
  distributions. Some remain usable administrative releases; this is an alpha
  exclusion candidate set, not a claim all are broken or forbidden. Two are
  explicitly retired semantic-projection generators.
- **Uncertain:** current repository tools/modules without an established reachable
  path in this bounded analysis, or unmatched source/resource cases. Their exact
  reasons are listed. Absence of a static reference is not proof of dead code.

## Findings requiring ownership review

The current model package and current retained Learner contain their own parser,
matcher, rules and authenticated helpers. They must remain coherent. Old release
directories are not dependencies merely because the catalog lists them. The
450 historical payloads include obsolete projection builders and the longest
archive paths; removal from shipping must preserve the development archives.

The wheel also includes numerous current `tools/template_learning` inspection,
audit, experiment, recovery and verification scripts because package discovery
includes `template_learning*`. Names and comments make these candidates for
scope review, not automatic removal. Examples include `evaluate_nlp_clues.py`,
`recover_large_candidate_export.py`, `report_production_semantics.py` and the
`verify_*` scripts. A semantic-looking name does not establish prohibited behavior.

Reporting's collect/analyze/source-validation/render stages are current dynamic
subprocess paths, explicitly traced through `reporting/window.py` and `stages.py`.
Other standalone reporting-stage modules remain uncertain rather than being
deleted on the strength of import scanning. Conditional imports can overstate
reachability; arbitrary strings, runtime imports and external CLI calls can
understate it. This is module-level analysis, not per-function runtime coverage.

Platform files are retained as the existing dependency distribution; this pass
does not decide which Python stdlib/testing helpers can be removed. Repository
files absent from the ZIP are outside this shipping inventory. The report
does not claim a whole-repository dead-code proof.

## User capabilities and documentation

The shipped guide already covers `learn`, incremental registry sync/build,
candidate evaluation, model-package publication, registration and selection in
[RELEASE_REFERENCE.md](../user/RELEASE_REFERENCE.md), especially its “Build
directly from protected logs,” “Maintain an incremental registry,” and “Evaluate
a candidate and export a model package” sections. Those commands are exposed by
the current retained Learner, alongside review/visual-review/compare. This review
confirms their documentation and dispatch; it does not freshly train a model or
claim every guide command was executed during this audit.

Updated the source Product Version page and START-HERE instructions to state the
Owner-confirmed **CK3 1.20** target and link to model training. This agrees with
the genuine v74 input metadata. The initial version typo has been corrected.
The immutable r2 ZIP has not been rewritten to include these documentation edits.

## Next ownership

[Learner cleanup handoff/prompt](LEARNER_ALPHA_PAYLOAD_CLEANUP_PROMPT_20261112.md)
assigns learning/model content decisions and the required training closure to
Learner. Pipeline owns wheel assembly, catalog integration and application
dependencies; L&D owns the outer Windows ZIP, documentation integration and
Windows copy verification. No substitute cleanup is performed by L&D here.
