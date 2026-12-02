# Pipeline Action 4d — component receiving and application plan

15 November 2026. Pipeline TREK-9 completed the owner-issued
[Action 4d](../task10-deliverables/PIPELINE_ALPHA_DECISIONS_4D_20261115.md).
Advisory TREK-21 receives this plan in Action 4e. This is an exact input plan and
verified assembly, not a corrected wheel. The checkout remains on
`codex/alpha-cleanup`, based on the source checkpoint `9969fb4`.

## Actual receipts and accounting

Consumed Learner **CMT-496**, its [technical handoff](LEARNER_ALPHA_ACTION4A_HANDOFF_20261115.md),
all exact decisions, immutable inputs, replacement catalogs and evidence limits.
Receipt on **TREK-17 CMT-501** records actual integration and public-loader use.
Consumed Reporting **CMT-498**, its `DELIVERY.md`, member dispositions and
caller/resource evidence; receipt is **TREK-20 CMT-502**. No component defect was
identified. Receipt of Advisory's 3c input is **TREK-21 CMT-503**; this does not
claim Advisory's later 4e receipt. Prior receipts and unrelated follow-ups remain.

All evidence is retained at the exact root:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\pipeline-action4d-20261115\`.

| Original application members | Count |
| --- | ---: |
| Keep roles, including replacements and generated metadata | 177 |
| Exclude from shipping | 540 |
| Uncertain | 0 |
| Total, unchanged original accounting boundary | 717 |

The 540 exclusions are 450 historical resources, 78 development helpers, eight
older parser files, three Reporting files and one command-envelope helper.
Shared A3-L0's 517 rows remain context: 450 exclusions, 64 current resources and
three catalog roles. They were not counted as new uncertainties.

The planned assembly contains **173 payload files**: 106 package files and 67
shared resources. It includes the one added authoring template. Action 6a must
regenerate five metadata members, giving 178 expected wheel members under the
current recipe. The wheel version remains the existing recipe's 0.0.3; no new
wheel identity or hash is claimed.

## A3-P1 support decision

Exclude the original member
`runtime/Lib/site-packages/ck3chronicle/command_envelope.py`, SHA-256
`42de4169be9720507710ed9f27ea9658a11b080f0060b605e57cb0f492bed78d`, from this
alpha's shipping payload. Preserve its source and original archive bytes.

Task 06B's stated purpose was a neutral builder for the upcoming Task 08 handlers
([handoff](../TASK06B_DEPRECATED_CODE_CLEANUP_HANDOFF.md)). Task 08 has since
delivered its own public report serialization and failures in
`reporting/cli.py:_emit/_failure`; root CLI delegates to those handlers, and
current single/window reports use their delivered export contracts.
`pipeline.request_handler.HandlerClient` supplies the separate public request
result interface. Current user/API references describe these implemented routes,
not the generic `ck3chronicle.command-result` vertical-slice schema.

This is a bounded support decision based on the completed replacement interfaces,
not the export tool's public-API label or lack of observed execution. No current
supported caller needs migration. Arbitrary external/development imports are not
proven absent; the source helper remains available. `api-decision.json` and
`api-reference-search.txt` retain the exact decision and reference evidence.

## Settled catalogs, paths and identities

All destinations below are relative to the future distribution root. The exact
member-level correspondence is in `application-inventory.json`,
`payload-allowlist.json`, `expected-wheel-payload.json` and `change-ledger.json`.

| Original role/path | Settled destination / input |
| --- | --- |
| `runtime/share/ck3chronicle/learners/catalog.json` | Same destination; Learner 4a `learner-catalog.json` |
| `runtime/share/ck3chronicle/models/catalog.json` | Same destination; Learner 4a `model-catalog.json` |
| `runtime/share/ck3chronicle/models/selection.json` | Same destination; Learner 4a `model-selection.json` |
| `learners/releases/697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b/` under installed shared resources | Move all 49 unchanged members to `learners/releases/v74/` |
| `models/releases/af67c265afaa6deda0cce90c/` under installed shared resources | Keep all 15 unchanged members at the same full package-ID path |
| New adjacent authoring template | Add `runtime/Lib/site-packages/template_learning/template_review.html` from existing source |

Concrete replacement input hashes, in the catalog order above:

- `336228510bed86935c25f974c9a7676089258365e292c5e261f356f2a4c80262`
- `23d4f050755e0bfa9e3aa264ff45ec7115006cb0967a816edf65cb53ba4ab931`
- `5c0b5d23ad1ff81a9538d98e9f4bac0d67e96e743f38fd5c15fa968a12175c25`

The Learner full identity remains
`697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b`, manifest
`eef3a57f551126f898c1952826149cfea263908fc62e1630840853d3ea6fa29c`.
Model package `af67c265afaa6deda0cce90c` retains manifest
`57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925` and parser
`ck3-lossless-v1.9`, implementation
`99b6db472f52b98fcba5f35243f70335031f6a04315e24a71c53ab7523ba7b95`.
No component bytes changed, so no new immutable identity is required.
Catalogs preserve the received research/publication metadata; selection does not
manufacture production publication or independent accuracy.

`learner_loader.resolve_release` authenticates identity and external manifest pin
independently of directory basename. `pipeline.catalog.load_selected_package`
requires the model package-ID basename; preserving it avoids a runtime contract
change. Both public loaders successfully consumed the prepared assembly.
`setup.model_choices` already reads the shipped selection and catalog; existing
configuration continues to require an explicit package/hash pin. **No loader,
setup or configuration code correction is needed.** No active configuration was
written. User registrations retain existing full-ID directory behavior.

The new template input has SHA-256
`43c89f40f3b4f8852a8b0b9a7eea8eb3ad4dc7da04753706ee57f64d7cca6d37`.
Its adjacent installed-source lookup is required by `learner_loader.source_payloads`;
the retained template serves a different authenticated role. All seven operations,
complete current parser and six decoder/journal/runtime-logging copies remain.
Application and Learner copies are not deduplicated across authentication boundaries.

## Pipeline-owned wheel corrections for Action 6a

`checkout-comparison.json` compares all **453** checkout data-file declarations
with the frozen received composition and settled inputs: 450 historical entries
must leave shipping, and all three catalogs must be replaced. The 64 current
received resource paths are absent from checkout declarations. A direct build
from the unchanged root `pyproject.toml` would therefore use stale composition.

`pyproject.proposed.toml` is the concrete replacement recipe for an isolated build
root. `assembly-inputs/` contains only the authenticated 173-file plan. At Action
6a, place that recipe as the build root's `pyproject.toml` and copy the then-settled
README/build inputs beside it. Preserve the reviewed project metadata, entrypoints,
Python requirement and **chardet>=7.6,<8** requirement. Refresh source pins and any
Action 5 changes before building; use a fresh build directory and egg-info so old
module discovery cannot reintroduce exclusions. Root checkout declarations and
development catalogs are not overwritten by this decision delivery.

The recipe discovers modules only in the exact assembly tree. Package-data
filters alone cannot exclude Python helpers, `command_envelope.py`, `combine.py`
or `select_files.py`. Keep only the current v1.9 parser group; explicitly include
the authoring HTML and notes example, and omit `syntax-query.json`. Keep the actual
`render_files.py` and its template. Do not add source-only `_compat.py`,
`tools/single_run_report/run.py` or `build_mod_supplement.py`.

Regenerate `METADATA`, `WHEEL`, `entry_points.txt`, `top_level.txt` and `RECORD` in
Action 6a, then compare every actual wheel member to the plan and authenticate the
installed result. Input hashes are known; future built-member/wheel/ZIP hashes
remain explicitly null. L&D owns its separate 66 received chardet members and
outer runtime decisions; this plan changes no dependency requirement or outer bytes.

## Verification, limits and next receiver

`integrate.py` authenticates 67 producer pins, all 717 original ZIP members and
all 111 Learner inputs, joins exact decisions and prepares the input tree.
`check_recipe.py` verifies actual setuptools namespace discovery and data-pattern
expansion against all 173 planned payload destinations: none missing or unexpected.
Both catalogs resolve using unchanged public loaders. All 48 produced authoring
payloads, including launcher and shared inputs, equal the authenticated current
release. Six shared copies retain exact hashes. The longest application-relative
path falls from 173 to 99 characters; these measurements omit the distribution
folder and destination prefix and are **not Windows copy acceptance**.

The initial adapter assertion stopped before staging because Reporting uses
`exclude_from_shipping` while the combined inventory uses `exclude`; the adapter
now normalizes that vocabulary and final accounting passes. No component failure
or new requirement resulted. `verification.json` records the correction.

Reuse genuine CMT-403/414/424/432 and Learner 4a evidence within their original
limits. Reporting remains stored-data/public-handler based, with defaults
5/3/20/5, complete inventories, shared JSON/ZIP and legacy commentary preserved.
There was no runtime-source edit, new reporting/classification run, synthetic
history or failure injection. Runtime logging ownership remains unchanged; its
checker is not required for this input-plan/documentation-only work.

Advisory 4e receives this contribution and L&D CMT-500, updates the inventory and
settles remaining blockers. L&D's 154 preserved outer uncertainties are not
resolved here. Action 5 precedes affected Action 6 builds; exact installed/copy,
Scheduler/sign-in/console-Codex closure and fresh-machine observations remain
TREK-16. Source/archive deletion, temp cleanup, Git publication and activation
remain separate. All immutable originals and unrelated follow-ups are preserved.
