# Action 4e — received decisions and current shipping plan

## Current successor — completed caller review received

Use [the new 4e receiving version](ALPHA_CALLER_REVIEW_RECEIVING_4E_20261115.md):
TREK-10 CMT-519 received CMT-520; all 154 reviewed members excluded; consolidated
715 keep / 897 exclude / zero unresolved. The original artifacts and the dated
text below remain history. Next Owner issues/resumes Action 5, not another 4c
review or optional-feature choice.

## Current clarification — review actual callers

The Owner asks L&D to review the calls and their execution conditions. The 154
are a pending review set, not 154 established dependencies or proven blockers.
The earlier blanket blocker interpretation in CMT-506–509 and the frozen 4e
JSON plans is withdrawn; their exact inventories and completed receipts remain
valid. Apply the [standalone caller-review continuation](../task10-deliverables/LD_ALPHA_CALLER_REVIEW_4C_CONTINUATION_20261115.md).
L&D traces supported entrypoints through libraries/subprocesses, inspects guards
and computed/native targets, and decides keep/exclude. Only concrete unresolved
dependencies or genuine scope conflicts require escalation. No new optional
Python capability is proposed. No member disposition changes before that review.
The previous version of this handoff is retained under
`.ck3chronicle/wip/advisory-action4c-clarification-20261115/previous-documents/`.

Later L&D CMT-511/512 reports 48 keep, two exclusions and 104 unresolved. The
[continuation handoff](LD_ALPHA_ACTION4C_CONTINUATION_20261115.md) is a new input
to the corrected caller-review task, pending receipt. Original 154-member
accounting remains the review boundary; neither its keep-by-family reasoning nor
its 104 proposed Owner support choices is accepted automatically by this update.


Advisory TREK-21, 15 November 2026. The Owner issued Action 4e. The application
decisions are settled; **154 outer-runtime members remain unresolved**. Receiving
the delivered decisions does not settle those shipping questions or start builds.
This handoff supersedes 3c's current counts without changing its retained evidence.

## Received inputs and reconciliation

Consumed L&D **TREK-10 CMT-500**, its `summary.md`, exact member/group decisions,
closure evidence and limits; consumed Pipeline **TREK-9 CMT-505** and its
[4d handoff](PIPELINE_ALPHA_ACTION4D_HANDOFF_20261115.md), exact application plan,
catalog replacements, assembly recipe and checks. Pipeline's actual receipts are
**TREK-17 CMT-501** for Learner CMT-496 and **TREK-20 CMT-502** for Reporting
CMT-498. Both are present on their producer records. Advisory did not create or
replace them. CMT-503 is Pipeline's receipt of the 3c input.

Advisory's consuming receipts are **TREK-10 CMT-506** (4c) and
**TREK-9 CMT-507** (4d). Both preserve task status and unrelated tags/follow-ups.
Advisory checkpoint/delivery are **TREK-21 CMT-508/509**. L&D is the current
primary tagged receiver; Pipeline consumes the application plan for later 6a.
This does not overwrite Pipeline's historical CMT-503 receipt or dispatch work.

The Learner handoff's earlier “receipt pending” is dated delivery history, resolved
by CMT-501; the same applies to Reporting's delivery text and CMT-502. No substantive
component-decision conflict or missing original member was found. Prior receipts,
the 133 parser-recovery-unit follow-up and unrelated obligations remain intact.

| Original member boundary | Keep roles | Shipping exclusions | Unresolved | Total |
|---|---:|---:|---:|---:|
| Application | 177 | 540 | 0 | 717 |
| Outer | 538 | 203 | 154 | 895 |
| Current combined inventory | **715** | **743** | **154** | **1,612** |
| Preserved Action 3c version | 431 | 571 | 610 | 1,612 |

There are 456 changed dispositions: 284 uncertain-to-keep and 172
uncertain-to-exclude. All earlier 571 exclusions remain. The application adds
86 Learner exclusions, three Reporting exclusions and one Pipeline exclusion;
L&D adds 82 exclusions (75 lib2to3 files and seven demonstrations). L&D's separate
121 CMT-464 exclusions remain distinguishable. The 82 new decisions have static
closure evidence; CMT-464's genuine runtime checks do not test them.

“Keep” describes a role. It includes replacements, relocations and generated
metadata, and does not promise unchanged future bytes. No source/archive deletion
is authorized by a shipping exclusion. The original r2 ZIP remains SHA-256
`d573147cbbfbeb031d65a0c499502e6c58ab98df5660085d1c4825892245db2f`.

## Versioned evidence and current plans

All new machine-readable output is under
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\advisory-action4e-20261115\`.
The 3c root `advisory-action3c-20261115` and all producer artifacts are unchanged.

| Output | Use |
|---|---|
| `consolidated-inventory.json` | All 1,612 original identities, prior disposition, exact received decision and unresolved owner/effect/next action |
| `change-ledger.json` | Separate current application changes and outer Scheduler/manifest/manual/runtime decisions |
| `application-plan.json` | 717 originals, 173 exact payload inputs, expected wheel paths, recipe and five metadata roles |
| `outer-plan.json` | 895 originals, 21 runtime groups, changed assets, build prerequisites and acceptance boundary |
| `unresolved-decisions.json` | Nine exact member groups with responsible owner, effect and next decision |
| `disposition-transitions.json` | 456 changes from the preserved 3c version |
| `pipeline-component-receipts.json` | Actual CMT-501/502 comments retrieved through the protected helper |
| `verification.json`, `input-pins.json`, `artifact-pins.json`, `reconcile.py` | Independent verification, artifact identities and reproducible join |

Producer roots remain `pipeline-action4d-20261115`, `ld-action4c-20261115`,
`learner-action4a-20261115` and `reporting-action4b-20261115` under the same `wip`.
Use their exact technical artifacts; this summary does not replace them.

## Settled application inputs for Action 6a

Pipeline's `payload-allowlist.json`, `expected-wheel-payload.json`,
`pyproject.proposed.toml`, `assembly-inputs/` and `change-ledger.json` are the
delivered build inputs. All 173 payload sources were independently authenticated.
The existing root recipe has 450 historical declarations and three stale catalog
inputs. Pipeline must use the delivered isolated recipe and refresh changed
README/Action 5 input pins before building in a fresh directory and egg-info.

- Replace the three installed catalog/selection roles using Learner 4a's
  `learner-catalog.json`, `model-catalog.json`, `model-selection.json`, with hashes
  `336228510bed86935c25f974c9a7676089258365e292c5e261f356f2a4c80262`,
  `23d4f050755e0bfa9e3aa264ff45ec7115006cb0967a816edf65cb53ba4ab931`, and
  `5c0b5d23ad1ff81a9538d98e9f4bac0d67e96e743f38fd5c15fa968a12175c25`.
- Relocate 49 unchanged Learner files to installed shared
  `learners/releases/v74/`. Preserve full identity
  `697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b`
  and manifest `eef3a57f551126f898c1952826149cfea263908fc62e1630840853d3ea6fa29c`.
  Keep 15 model files at `models/releases/af67c265afaa6deda0cce90c/`, manifest
  `57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925`.
  No loader/configuration correction or identity change is required.
- Add `runtime/Lib/site-packages/template_learning/template_review.html`, source
  hash `43c89f40f3b4f8852a8b0b9a7eea8eb3ad4dc7da04753706ee57f64d7cca6d37`.
  This adjacent installed-source authoring input serves a distinct role from the
  retained authenticated template. Keep seven authoring operations and six shared
  application/Learner copies; no cross-boundary deduplication.
- Preserve Reporting's notes example, actual renderer/template, defaults
  5/3/20/5, complete selected-file inventories, shared JSON/ZIP and saved-report
  commentary. Exclude `combine.py`, `select_files.py`, `syntax-query.json` and
  Pipeline's superseded `command_envelope.py` only from shipping.
- Regenerate `METADATA`, `WHEEL`, `entry_points.txt`, `top_level.txt`, `RECORD`.
  The current recipe expects 173 payload + five metadata = **178 wheel members**.
  Keep `chardet>=7.6,<8`; the 66 outer chardet members remain L&D-owned.

Final built-member, wheel and ZIP hashes remain null. Pipeline's public-loader,
authoring-byte and recipe-discovery checks are delivered evidence, not a built or
installed corrected wheel. Its measured 99-character maximum application-relative
path omits the enclosing folder and destination; it does not prove Windows copy.

## Unresolved shipping decisions and build prerequisites

All nine groups below remain **Launch & Distribution / TREK-10** work. Their exact
members/hashes and rationale are retained in `unresolved-decisions.json`. Preserve
their bytes pending disposition. Each needs caller review before the final outer selection is reconciled.
Its unresolved label alone establishes neither a required dependency nor a build
blocker. None establishes additional application-payload uncertainty.

| Group | Members | Caller review focus (not a proposed feature) |
|---|---:|---|
| U1 Tk/Turtle | 18 | Trace any existing supported Tk/Turtle caller; setup uses Windows Forms. Supplied Tcl/Tk names lack `init.tcl`/script resources; names alone do not establish a working capability. |
| U2 environment/bootstrap | 14 | Check whether existing installed authoring invokes environment creation/bootstrap; treat venv, ensurepip, pip wheel, redirectors and scripts together. |
| U3 installer/audio/terminal | 11 | Trace existing supported callers and their native/host providers; Windows curses support is not established. |
| U4 async/unittest | 47 | Inspect callers and guards, including difflib self-test and lazy async test-class loading; a retained module alone does not make every optional branch required. |
| U5 inspection/profiling/packaging | 16 | Inspect utility callers and the conditional interactive `site -> rlcompleter` hook; retain only dependencies of supported routes. Genuine tracing alone does not require shipped profilers. |
| U6 server/mail/platform services | 19 | Trace existing server/mail/platform callers; internal imports alone do not justify shipping. |
| U7 media/legacy formats | 9 | Trace existing supported media/format callers and companions. |
| U8 storage/configuration/compatibility | 15 | Trace existing storage/configuration callers and guards; retain SQLite and logging ownership. |
| U9 IANA time zones | 5 | Check for existing supported IANA lookup callers and data inputs; no supplied tzdata bundle establishes full capability. |

L&D can make routine evidence-backed group decisions within its issued scope;
material support/scope conflicts go to the Owner with options and effects. A keep
decision needs its supported-group rationale. A task-complete label or provisional
physical retention does not answer the shipping question. Do not download new
dependencies or invent requirements simply to eliminate uncertainty.

Other pending prerequisites are explicit: Action 5's exact affected supplementary
plan; Pipeline's corrected wheel and installed correspondence in 6a; L&D's settled
outer plan, Scheduler copy and regenerated manifest in 6b; actual final-artifact
acceptance in TREK-16/6c. **6a may follow settled application-affecting Action 5
inputs without inventing an application blocker from outer-only questions. 6b
requires the reviewed outer selection**, plus 5/6a; only concrete residual
dependencies or genuine scope conflicts need an explicit disposition.

## Outer changes and affected manual subset

Action 6b copies `packaging/windows/scheduler.ps1`, SHA-256
`39a8beec48a583111da2fcdba9578d448d9c7b528cbab5b582ad3d188ea8f6fb`, replacing
original r2 hash `751300614ed698e4933bd713d21c19251a77d8ea6f3751c89ed14fcd25b71031`.
This input was authenticated again. Regenerate `release-manifest.json` from the
actual assembly. Preserve enclosing-folder rename/path correspondence as well as
all original member roles; no final root name or final ZIP hash is invented here.

Action 5 receives the delivered authoring text in `docs/user/RELEASE_REFERENCE.md`
and Reporting's notes-example reference in `tools/single_run_report/README.md`.
The latter is component reference input, not an automatic added shipping file.
Review only affected catalog/path/authoring instructions, artifact/version/hash
references, extraction/copy guidance and Scheduler instructions; preserve notices,
genuine examples and operating utilities. The 30 destinations in the 3c ledger
remain candidates, **not 30 required edits**. L&D returns the actual changed versus
retained subset and exact source/destination pins. README build metadata input
must be refreshed if affected. No complete manual rewrite is prescribed.

Actual final-ZIP extraction/copy at recorded Windows destinations, scheduled
route, sign-in, console/Codex closure survival and fresh-machine observations or
explicit Owner disposition remain **TREK-16 / Action 6c**. 6b hands over the exact
ZIP and measured member paths; documentary checks cannot replace those observations.

## Deferred work and exact continuation

Broad source organization, utility-command consolidation, archive/source deletion,
the 133 recovery-unit follow-up, Watcher snapshots/debug overlap and later
`.codex-tmp` reclamation remain separate. They do not resolve or replace the 154
shipping decisions. Action 7 retains its later exact-manifest Owner approval;
the complete canonical Trekker store and retained evidence remain protected.

**Next Owner-issued resumption:** L&D TREK-10's **Action 4c continuation** in the
[current prompt index](ALPHA_CLEANUP_PLAN_20261113.md), scoped to U1–U9; Action 5
on TREK-10/11 may proceed independently on settled content. Return the exact
decision delta on TREK-10 for the existing Action 4e receiving prompt on TREK-21.
Then issue 6a after application-affecting Action 5 inputs settle, and 6b after its
explicit prerequisites. These prepared prompts do not dispatch teams or add an
Advisory approval authority. Shared branch `codex/alpha-cleanup` is preserved;
Pipeline remains sole Git executor.

## Verification and limits

Independently authenticated 53 indexed input artifacts, all 1,612 original ZIP
members, all 173 planned application source inputs and corrected Scheduler source.
Compared 607 Learner/Reporting decisions with Pipeline's integrated plan; verified
exact group membership, unique coverage and all 456 transitions. Zero missing,
unexpected, duplicate, identity-conflicting or decision-conflicting members.
The adapter's initial relocation-label assertion used `relocate` instead of the
producer's `relocate_unchanged`; it stopped before outputs, was corrected, and the
final check passed. Initial guessed summary filenames were absent; actual linked
`DELIVERY.md`/technical handoff files were then read.

This is independent accounting/authentication and consuming oversight. Producer
runtime/recipe evidence is reused within its stated limits; no fresh product test,
native closure proof, corrected build, Windows acceptance, Git mutation, cleanup,
training, service activation or production acceptance is claimed.
