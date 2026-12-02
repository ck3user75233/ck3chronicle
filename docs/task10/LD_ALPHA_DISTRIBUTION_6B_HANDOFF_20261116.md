# Action 6b — exact Windows ZIP and manual

Launch & Distribution, TREK-10/11, 16 November 2026. The new candidate is
`ck3c-v74-r3`; final installed acceptance belongs to TREK-16 / Action 6c.
Delivery: **TREK-10 CMT-589 / TREK-11 CMT-591**; checkpoints **CMT-588/590**.
Exact-candidate handoff to **TREK-16 CMT-592** does not claim 6c acceptance.
Owner's current clarification makes Action 5a/TREK-23 unrelated to this build.
Its outcomes, retention reviews and deletion decisions neither gate nor support
this delivery. Earlier startup references are historical; valid assembly is preserved.

## Exact artifact

Evidence root: `C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-action6b-20261116-v1`.
All paths below are relative to that root unless stated otherwise.

| Item | Actual identity |
| --- | --- |
| ZIP | `dist/ck3c-v74-r3.zip` |
| Size | 13,587,653 bytes |
| ZIP SHA-256 | `07efd60aa4430f0efbb64dc99e35174fbc1f594a16cf270358bd9ebbf49833ff` |
| Enclosing folder | `ck3c-v74-r3` (previously `ck3chronicle-v74-win-x64-r2`) |
| Manifest | `dist/ck3c-v74-r3/release-manifest.json` |
| Manifest SHA-256 | `5f735ea12df40a1d3e574b02a52e805971d7ffd7bc55b8c9636fdfd232204e84` |
| Manual revision | `manual-20261116-alpha-r3` |
| Manual hash index | `manual-inventory.json`, SHA-256 `1bf2bd999f8b799f872e8279596887e0badffa7fae293e88a7b30dba455a80a0` |
| ZIP receipt | `dist/ck3c-v74-r3.receipt.json` |

The manual hash index binds all 28 documents and two notices individually.
The manifest binds those same bytes to this archive. `RELEASE_NOTES.md` adds the
actual archive label, wheel hash and manual revision to the received Action 5
content; `manual-binding-delta.json` preserves the exact before/after pins.
The ZIP hash is external to the archive, avoiding a circular self-hash.

## Inputs actually consumed

- Pipeline Action 6a **TREK-9 CMT-576**, received by L&D **CMT-581**:
  [wheel technical handoff](PIPELINE_ALPHA_WHEEL_6A_HANDOFF_20261116.md).
  Exact wheel is `pipeline-action6a-20261116-v1/application/ck3chronicle-0.0.3-py3-none-any.whl`
  under the sibling evidence root, 864,806 bytes, SHA-256
  `090a779eba5ac97b90470565feb89a019a1fbb99b73bcb5a545ad6edcd17881f`.
  Its `application-input-6b.json` and all 178 installed correspondence rows are consumed.
- Action 5 **TREK-10 CMT-536 / TREK-11 CMT-537**:
  [supplementary content handoff](LD_ALPHA_SUPPLEMENTARY_5_HANDOFF_20261115.md),
  frozen outer fragment, 30 candidate dispositions, utilities and manual sources.
  All 30 shipping destinations remain; this build does not expand them.
- Advisory **TREK-21 CMT-524**, existing L&D receipt **CMT-535**:
  [settled caller receiving handoff](ALPHA_CALLER_REVIEW_RECEIVING_4E_20261115.md),
  original inventory, application/outer plans, separate ledger and exclusion cohorts.
- Pipeline 4d **CMT-505**, actual component receipts **CMT-501/502** and Scheduler
  repair **CMT-459** remain the received contracts. The installed Scheduler hash is
  `39a8beec48a583111da2fcdba9578d448d9c7b528cbab5b582ad3d188ea8f6fb`.

`input-plan.json` freezes actual build inputs. `authenticated-inputs.json` records
startup authentication; its historical storage-document row is not a build input
or prerequisite. `owner-scope-clarification.json` and **CMT-585/586** record the
superseding Owner instruction. No storage decision is consumed as build authority.
The owning `packaging/windows/build.py` was unchanged, SHA-256
`bf98eb3108ab7c4f0263d5702f4d0d8d40393137489387bcd00c6bd998454260`.

## Reconciliation and paths

`actual-member-inventory.json` lists every archive member, actual size/hash and
source-to-final destination. `original-member-reconciliation.json` accounts for
all 1,612 originals. `change-ledger.json` is separate from that inventory:

| Original role disposition | Count |
| --- | ---: |
| Retain identical bytes at the same path | 637 |
| Replace at the same path | 12 |
| Regenerate metadata/wrappers/_pth/manifest | 17 |
| Relocate unchanged Learner bytes | 49 |
| Exclude | 897 |

The original keep-role total remains 715; the one added adjacent authoring HTML
makes **716 actual ZIP files**, including the manifest. The manifest lists 715
payloads and excludes itself from its hash inventory, as its existing format requires.
Every original exclusion is absent. All 178 application-wheel members match the
received installed hashes; all 66 chardet members remain. Three replacement
catalogs, 49 v74 relocations, 15 full-ID model files, seven operations and six
authenticated shared copies are preserved.

`exclusion-cohorts.json` preserves the separate **121 / 82 / 154** outer cohorts.
The two fetchers are within 154. CMT-464's genuine runtime evidence concerns only
the first 121; the 82/154 caller decisions have static evidence. New installed
workflow checks below supply bounded reduced-runtime evidence, not universal coverage.
The builder receives 424 filtered runtime files and generates `_pth`; its empty
`excluded_runtime_inputs` does not mean the received exclusion list was empty.

`member-path-matrix.json` gives every archive member, prefix, intended destination
root, full path/length and observed build location. Longest archive member is
111 characters; longest **observed builder-output path is 196**. A proposed
destination parent `C:\CK3Chronicle` produces a **computed maximum of 127** under
`C:\CK3Chronicle\ck3c-v74-r3`. That destination has not been used or observed.
The longest member is the retained `template_learning/incremental_template_registry.py`
under shared Learner v74. `assembly-verification.json` lists the ten longest paths.
Owner's original failing source/destination strings remain unspecified. These
measurements do not claim successful Explorer extraction/copy.

## Verification

The exact commands and outcomes are in `commands.json`, `assembly-verification.json`,
`wrapper-verification.json`, `resource-verification.json`,
`authoring-verification.json`, `verification.json` and the recorded stdout/stderr.
`verification-adaptations.json` pins the genuine Pipeline check scripts and their
bundle-path adaptations. No synthetic histories, mock clients or injected failures.

Assembly verification checks the ZIP CRC and every archive/filesystem/manifest
hash, every application member against 6a, all original dispositions, Scheduler,
manual inputs and **182 local manual link targets**. Action 5's 72 anchor checks
carry forward for unchanged targets; the new release-note binding adds no anchors.
Installed public model/Learner resolution, 48 authoring payloads, six shared
copies, CLI help, exact current Learner recreation and genuine saved-candidate
visual review pass. Eight wrapper routes, ripgrep version, actual Scheduler
identity-only operation and default installed setup-model resolution pass.

Genuine reporting passed for **8,854 records / 110,406 occurrences**, including
12 present-NULL records and four native emissions. Three single reports, one
window report, stored-record/ranking comparison, JSON/text/HTML NULL exports and
saved-report commentary passed through the public handler. Defaults remain
5/3/20/5 and the syntax/whole-file witness remains 12/44,199. The source and
copied database hashes are unchanged; the isolated handler is stopped/absent.
`single_space_null`, `blank_key` and `ID` cases are absent from this genuine
history and remain unverified. `verification-summary.json` records the final result.
The post-workflow archive/manifest/filesystem comparison also passed unchanged.

The interruption occurred after reporting had been launched; its complete saved
result was retrieved on resume without rerunning reports. A protected read met
a busy Trekker lock; it made no mutation and the lock was left untouched.
A final documentation check corrected a manually stated archive-member length
from 112 to the measured 111; the path matrix and artifact bytes were unchanged.
No natural CK3 lifecycle, new training, specialized diagnostics HTML/compare,
scheduled registration/sign-in or console-lifetime observation is claimed here.
No runtime source changed, so the runtime logging ownership checker was not required.

## Exact receiver and remaining observations

TREK-16 / Action 6c receives this exact ZIP, receipt, manifest and manual. Begin
with `START-HERE.txt` and `docs/user/WINDOWS_STARTUP.md` inside it. Record actual
Windows account/OS, ZIP source, extraction parent, resulting full path and copy
source/destination. At each actual destination, run:

```powershell
Get-FileHash -LiteralPath '<actual ZIP path>\ck3c-v74-r3.zip' -Algorithm SHA256
& '<actual extracted folder>\Verify.cmd'
```

Compare with the exact SHA above and receipt; capture successful extraction/copy
or actual error details. Use the shipped setup and Startup controls for the
Owner-issued acceptance scope. `acceptance-observation-matrix.json` records the
remaining work: actual final-ZIP Windows extraction/copy, ordinary setup, scheduled
route and natural sign-in, console/Codex-closure survival, fresh-machine observation
or explicit Owner disposition, and affected installed workflow observations there.
CMT-460/461 remain evidence only for their original instrumented-r2/corrected-source
conditions and cannot accept this changed artifact.

No new product defect or unresolved build prerequisite has been identified.
Unrepresented genuine cases remain unverified, with component repair ownership
unchanged. Deferred organization/utilities remain the separate Action 5 housekeeping
list. Release acceptance, production activation and publication remain Owner decisions.
Prior candidates and evidence are preserved. Shared `codex/alpha-cleanup` was
checked once and preserved; Pipeline remains the sole Git executor.
