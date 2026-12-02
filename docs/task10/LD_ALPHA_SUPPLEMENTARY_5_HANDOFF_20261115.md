# Action 5 — supplementary shipping content

15 November 2026. Launch & Distribution, **TREK-10/11**. Owner-issued content
assignment delivered; builds remain separately issued Actions 6a/6b.

Artifact root:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-action5-20261115-v1\`.
It contains the actual frozen `content/` files, source/build-input snapshots,
inventories, ledger delta, verification and preservation mapping. Prior artifacts
and original input paths remain intact. No previous Action 5 artifact set was
found; startup checkpoints preserve that fact and this continuation root.

Consumed Advisory **TREK-21 CMT-524**, L&D **CMT-519/520**, coordination
**CMT-521**, Pipeline **CMT-505** and actual component receipts **CMT-501/502**.
Read Learner **CMT-496**, Reporting **CMT-498**, and Storage **CMT-527/528** and
later inventory-only **CMT-529/530/531**. Existing receipts remain valid; this
delivery neither repeats component integration nor receives for another team.

Actual protected records: Advisory consumption **TREK-21 CMT-535**; content
delivery **TREK-10 CMT-536**, manual delivery **TREK-11 CMT-537**; Pipeline 6a
input **TREK-9 CMT-538**; preservation input **TREK-23 CMT-539**; Reporting
editorial coordination **TREK-20 CMT-540**.

## Settled supplementary subset

All **30** original candidate destinations are retained roles: **nine replacements
and 21 byte-identical retained files**. Exact source, original member, destination,
size, SHA-256, disposition and reason are in `supplementary-inventory.json`.
Source pins authenticate inputs; every future assembled-destination hash remains
null until its owning build. New content snapshots are not new original members.

| Changed destination | Content change |
|---|---|
| `INSTALL.md` | Extracted folder is installation; destination correspondence and real verification; distinguish foreground shutdown. |
| `START-HERE.txt` | Remove r2 filename/count expectations; use actual receipt/manifest; explain enclosing folder and partial-copy response. |
| `RELEASE_NOTES.md` | Corrected selection, catalogs/paths, authoring resource, Reporting and Scheduler changes; prior observations remain dated. |
| `docs/user/INSTALLATION.md` | Replace the claim that short paths avoid all Windows errors with actual extraction/copy instructions. |
| `docs/user/PRODUCT_VERSION.md` | Manual edition `manual-20261115-alpha-content-v1`; preserve current v74 target and distinguish future ZIP identity. |
| `docs/user/RELEASE_REFERENCE.md` | Consume installed-source authoring guidance, exact layout and identities. |
| `docs/user/DISTRIBUTION_REFERENCE.md` | Add existing `Startup.cmd` to the entrypoint table. |
| `docs/user/WINDOWS_STARTUP.md` | Corrected exact-root task URI handling and supported stopped update route. |
| `docs/user/STORED_REPORTING.md` | Packaged notes example, current and legacy rendering/template guidance, dated genuine evidence and current render-only settings. |

The seven JSON examples and screenshot remain byte-identical. Preserve genuine
Runs `20261110-G2Z7O9`, `20261110-QXFZGF`, `20261110-RG18N5` as historical examples,
not a new user's expected results. Defaults remain **5 diagnostics / 3 whole mods /
20 files / 5 syntax files**, complete selected-file inventories, shared
`report.json` / `stored-records.json` / `reports.zip` and saved legacy commentary.

Reporting's component reference exposed one editorial inconsistency in the old
manual: render-only settings were described as mods-only, while the current
owner reference and `window.py` allow files/rankings and the documented retained
options. The manual now follows that contract; legacy reports remain
commentary-only. No Reporting implementation repair or new requirement is needed.
`tools/single_run_report/README.md` and `tools/reporting/README.md` are consumed
references, not additional shipping members.

## Exact application correspondence for Pipeline 6a

`application-payload-inputs.json` carries the unchanged **173-file** 4d allowlist;
`shared-copies-and-resource-pins.json` highlights the affected resources. Preserve
106 package files, 67 shared resources and five newly generated metadata members
(178 expected wheel members under the received recipe).
`application-supplementary-inventory.json` adds sizes and explicit dispositions
for the 71 carried application resources/renderers; it does not add shipping files
or change their received input bytes.

- `runtime/share/ck3chronicle/learners/catalog.json` uses Learner 4a
  `learner-catalog.json`, SHA-256
  `336228510bed86935c25f974c9a7676089258365e292c5e261f356f2a4c80262`.
- `runtime/share/ck3chronicle/models/catalog.json` uses `model-catalog.json`,
  SHA-256 `23d4f050755e0bfa9e3aa264ff45ec7115006cb0967a816edf65cb53ba4ab931`.
- `runtime/share/ck3chronicle/models/selection.json` uses `model-selection.json`,
  SHA-256 `5c0b5d23ad1ff81a9538d98e9f4bac0d67e96e743f38fd5c15fa968a12175c25`.
- Relocate 49 unchanged Learner members to
  `runtime/share/ck3chronicle/learners/releases/v74/`. Keep 15 model members at
  `runtime/share/ck3chronicle/models/releases/af67c265afaa6deda0cce90c/`.
- Add adjacent `runtime/Lib/site-packages/template_learning/template_review.html`,
  SHA-256 `43c89f40f3b4f8852a8b0b9a7eea8eb3ad4dc7da04753706ee57f64d7cca6d37`.
  The retained HTML serves a separate authenticated lookup.

Learner identity remains
`697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b`, manifest
`eef3a57f551126f898c1952826149cfea263908fc62e1630840853d3ea6fa29c`.
Model identity remains `af67c265afaa6deda0cce90c`, manifest
`57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925`.
Parser remains `ck3-lossless-v1.9`, implementation
`99b6db472f52b98fcba5f35243f70335031f6a04315e24a71c53ab7523ba7b95`.
Keep learn, registry, evaluate, publish, review, visual-review and compare, and
all six decoder/journal/runtime-logging copies across application and Learner.

**Action 5 application build-input change:** root `README.md` now points to the
current alpha content and describes early playset/one-exit capture. Its frozen
copy and SHA-256 are in `handoff-6a.json`. Use that copy as the isolated build
root's README so regenerated METADATA consumes it. **No Action 5 executable,
dependency, loader, setup or recipe change.** Use Pipeline's pinned
`pipeline-action4d-20261115/pyproject.proposed.toml` and exact assembly inputs;
the checkout's stale `pyproject.toml` is not the corrected build recipe.

## Notices, utilities and outer 6b input

`THIRD_PARTY_NOTICES.md` and ripgrep's MIT license remain byte-identical. Keep
`runtime/LICENSE.txt` and chardet's dist-info license through their received
runtime/wheel inputs. Existing versions/provenance and application license field
`TBD` are reported as supplied; no new license grant or upstream-download proof
is invented. No new notice or download is required by this content change.

`operating-utilities.json` retains all ten CMD entrypoint roles, setup, launcher,
startup controls and ripgrep. The corrected source `packaging/windows/scheduler.ps1`
is pinned at SHA-256
`39a8beec48a583111da2fcdba9578d448d9c7b528cbab5b582ad3d188ea8f6fb`.
Use it through `gui_files`, replacing original r2's `75130061...` helper.
Other utility sources remain unchanged. CMD wrappers and manifest are generated
roles; their source hashes are generator pins, not future output hashes.

`outer-input-fragment.json` supplies 28 documents, two notices, 424 retained
runtime file inputs (the 425th kept runtime role is generated `_pth`), corrected
GUI pins, existing chardet/ripgrep and exact model/Learner identities. It is
deliberately incomplete until 6a and 6b fill the fields enumerated in
`future-artifact-fields.json`; it is not a build dispatch or a verified bundle.

The existing outer builder can consume this filtered runtime input without a
code change. Its built-in exclusions cover only the earlier 121; supplying an
unfiltered old plan would reintroduce newer exclusions. Carry all three exact
cohorts in `received-exclusion-cohorts.json` and the release evidence; the
builder's `excluded_runtime_inputs` only records files actually supplied to it.
Regenerate its full manifest and ZIP receipt. `packaging/windows/README.md` now
states this and corrects the entrypoint count from nine to ten.

Original accounting stays **715 keep roles / 897 exclusions / zero unresolved**;
outer **538 / 357 / 0**, application **177 / 540 / 0**. The disjoint outer cohorts
are **121 / 82 / 154**; the two fetchers are already within 154. No U-group caller
review or Owner feature-choice prerequisite remains. Shipping exclusion does not
authorize deletion of source, archived packages or temporary evidence.

## Verification and preservation

`settle.py` authenticates all **1,612** original ZIP members and all **173**
application input pins, checks candidate dispositions, cohort accounting, current
runtime/tool pins, notes fields and six shared copies, and validates **182** local
manual link targets. Source command-help checks for report-single, report-window
and startup pass; no workers are started. `verification.json` and
`verification-details.json` record remaining checks and exact limits.

Reused genuine CMT-496/501/502/505 and Reporting CMT-424/432 evidence: 8,854 records,
110,406 occurrences, 12 present-NULL PARAM records, four native emissions and the
12/44,199 syntax/whole-file witness. Reused CMT-459/460/461 Scheduler/natural-session
evidence only for its corrected-source/instrumented-r2 conditions. No new learning,
report history, synthetic fixture, injected failure or installed acceptance run
was needed for documentation/input-only edits. Specialized diagnostics HTML and
compare, absent reporting cases, future reduced-runtime workflows, final ZIP
copy/extraction, sign-in/closure and clean-machine observations remain unverified.

`preservation-inputs.json` supplies **676** distinct exact source/input pins to
TREK-23, whole retained roots and referenced prior evidence locations. This task's
only active artifact-writing area is this Action 5 root; it writes no `.codex-tmp`
area. Preserve all original referenced paths until maintenance accounts for them.
That declaration covers this task, not other writers or all-process clearance.
The canonical Trekker store and retained releases remain protected.

An initial adapter assumption used `relative_path` in all cohort formats; it
stopped before output and was corrected to their common `archive_path` identity
and string subsets. Final accounting passes. No product check failed. Minor
discovery reads of nonexistent guessed paths were corrected to owning paths.

## Next actions and separate housekeeping

No unresolved **content** prerequisite remains. Existing **TREK-23** must record
its 5a outcome or the Owner's explicit deferral before builds; its inventory-only
empty removal manifest is not completion. Owner then issues/resumes Pipeline
**6a** using this actual delivery; L&D **6b** follows actual 5/6a deliveries and
the 5a disposition. `handoff-6a.json`, `handoff-6b.json` and
`future-artifact-fields.json` name every remaining producer/field. Final Windows
observations remain **TREK-16/6c**. Activation, publication and exact storage
deletion approval remain separate Owner decisions.

Deferred housekeeping is listed separately in `housekeeping.json`: L&D may
later consolidate operating/acceptance utilities after an Owner-issued review;
Pipeline and component owners may later organize development source/archive
helpers using the existing inventories. Preserve useful tools, including
`Place-And-Verify.ps1`, in their current source locations. It is not an automatic
shipping addition, and no consolidation or broad source move is required to ship
this content. Pipeline remains the sole Git executor; the shared
`codex/alpha-cleanup` checkout was preserved.
