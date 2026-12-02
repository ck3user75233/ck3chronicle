# G01 current-format repair — TREK-17 / CMT-600

19 November 2026. This is the controlling repair disposition following the
Owner's clarification, recorded in CMT-625, and coordination CMT-626/627.
The separate [retained-v74 investigation](LEARNER_G01_PUBLISH_COMPATIBILITY_20261119.md)
records the original rejection and unchanged candidate-export verification.

## Disposition and cause

**Product/reference defect: the documented source-release operation reads an
obsolete envelope instead of the current package produced by publish.** This is
not an absent historical fixture and does not authorize backwards compatibility.
It is not evidence of bad CK3 logs, corrupted model definitions or a need to retrain.

The completed worksheet's L11 uses shipped package `af67c265afaa6deda0cce90c`,
manifest `57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925`.
L11-final uses L10's freshly exported `0681befa8546e3280d230a7d`, manifest
`faeb980c3daa8ae1fc32e14c5d634ad9169671a3ad95930d13154d6c55ea0ad1`.
Both are current matcher packages. L11-final's exact bytes are on the other
workstation; its identity/outcome are worksheet observations, not local hash checks.

The retained v74 publisher authenticates the supplied manifest, then checks for
`ck3chronicle.native-model-release` version 1. Its own `publish --bundle` writes
`ck3chronicle.native-matcher-package` version 1. Thus its output cannot be used
as its source-release input. Rejection precedes validation-log parsing.

## Current repair and supported contracts

`publish_native_model.load_release` now uses the owning authenticated
`matcher_loader.load_package`, including external manifest pin, exact payload
inventory and hashes, model/package identity, parser/rules agreement and current
bootstrap verification. It additionally requires a published model. The obsolete
reader is removed; there is no format conversion, dual reader or fallback.

| Route | Supported input |
| --- | --- |
| `publish --bundle` | `ck3chronicle.native-candidate-bundle` v2; `ck3chronicle.native-message-model` v6; candidate bound to its exact producing Learner. Existing behavior unchanged. |
| Repaired `publish --source-release` | `ck3chronicle.native-matcher-package` v1; native-message-model v6, published; matcher `ck3-native-matcher-v4`; selector `complete-assignment-v2`; authenticated current bootstrap and payload set. External manifest SHA-256 and at least one genuine validation log required. |
| Published output | Current matcher-package v1, newly identified with the executing Learner and fresh validation. Model revision/definitions and parser are preserved. Publication does not register/select/activate a model. |

Retained v74 Learner `697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b`
and all existing r3/r5 payloads remain unchanged. They still exhibit G01.
The correction is a new Learner, not an in-place patch to an immutable release:

- Release: `330e9a0a96aad744c9d892ea683b858822186e882a4e4d1c350bb9730fc37508`.
- Manifest SHA-256: `07c4e64714f3dd239db63b1fc6ca2e843ecdc90cdeb656f19a2d4c76e88fc1e0`.
- Learner identity: `c278d993edbf08da6cdf86ac363023f71351cf9d3ab229a543a25f615b3b50b4`.

## Other instances and bounded search

Searched source Python under `tools/` and `src/` for `native-model-release`,
`RELEASE_SCHEMA`, `load_release` and `package_release`, and source documentation
for the source-release instructions. Findings:

1. `recover_large_candidate_export.py` was another producer of the obsolete
   envelope. It now calls the owning current publisher after its existing full
   native export parity check, with its authenticated Learner execution identity.
   It remains a source-only specialist helper excluded from alpha shipping.
2. `docs/user/RELEASE_REFERENCE.md` and its owning contribution
   `docs/task10/LEARNER_DOCUMENTATION_HANDOFF.md` advertised a vague compatible
   source package. Both now name current schemas and the repaired-Learner boundary.
3. `docs/RELEASES.md` still described schema-5 repackaging. Corrected to current
   schema 6 and the new Learner; retained v74's limitation is explicit.
4. `tools/template_learning/README.md` contained a historical v26 `load_release`
   instruction. The coordinated retained-v74 investigation supplies the current
   top-level correction; that historical instruction is not current guidance.
5. The issue register and CMT-600 framed this as missing historical input. The
   register's current G01 rows are corrected. Tracker history is preserved and
   superseded by this disposition.

Earlier audit/handoff descriptions and immutable copies are historical evidence,
not current support requirements. No second live native-model-release reader was
found in the searched source closure. This is not an exhaustive audit of every
legacy parser/API branch or inaccessible external installation.

The same completed worksheet also reports two **different input-contract
mismatches**, L14 and L15. L14 supplied ordinary visual-review JSON to diagnostics,
whose code reads `previous_review['selected']`. L15 supplied that visual-review
JSON to compare, whose code reads `selection['logs']` (path/SHA rows) and later
asserts a 25-example specialized selection. Ordinary visual review instead emits
its own `selection`, `views`, `patterns` and `records` structure. These are not additional
native-release failures and the G01 repair does not repair or accept those
specialist routes. They remain separately unverified; their existing manual
limits name the specialized inputs. Do not recast them as a requirement to restore
historical compatibility. Determining whether those specialized workflows remain
required and repairing their full producer/consumer contracts is separate work.

## Evidence and packaged retest

Evidence root (outside Git):
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\learner-g01-owner-correction-20261119`.
New Learner payload is under `learners/<release ID>` in that root.
`new-learner.json` carries the full path and pins. `bounded/commands.json` records actual
packaged command arguments, child PIDs, outputs, completion and exits.
`bounded/protected-inputs.json` records original installed resources, genuine log and
legacy rejection input hashes. `verify_repair.py` is the reviewable local verifier.

The genuine source is the shipped v74 model above. The genuine validation input is
`C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\learner-last80-20261110\inputs\075-20261108-MAKCNK\error.log`,
SHA-256 `005d6c07310a510d3a6b444c7887f4d50a15ee9e9f302d7e962bccbe97158f2b`.
No input log or model was fabricated, rewritten or retrained.

The initial 74 MB log attempt was explicitly cancelled during validation to use
this bounded complete genuine log. Its root `commands.json` and original
`commands-before-cancellation.json`, unfinished journal and output are preserved;
no success, product failure or injected-failure acceptance is attributed to that
cancelled attempt. Run `verify_repair.py --bounded` for the completed-check route.

For L&D, use a fresh output root and the packaged interpreter/launcher. Substitute
`$B` with the authenticated extraction, `$T` with fresh writable test storage,
`$L` with the delivered repaired Learner folder, and `$Log` with the genuine log.
Keep native stdout/stderr separate and record actual process exits (the local
Python verifier demonstrates this without PowerShell stderr conversion).

```powershell
$Learner = '330e9a0a96aad744c9d892ea683b858822186e882a4e4d1c350bb9730fc37508'
$LearnerPin = '07c4e64714f3dd239db63b1fc6ca2e843ecdc90cdeb656f19a2d4c76e88fc1e0'
$Model = Join-Path $B 'runtime\share\ck3chronicle\models\releases\af67c265afaa6deda0cce90c'
$ModelPin = '57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925'
& "$B\runtime\python.exe" -I -B "$B\launcher.py" learner register --root "$T\catalog" --source $L --manifest-sha256 $LearnerPin --log-dir "$T\journals"
& "$B\runtime\python.exe" -I -B "$B\launcher.py" learner run --root "$T\catalog" --release $Learner --receipt "$T\publish-receipt.json" --log-dir "$T\journals" publish -- --source-release $Model --expected-manifest-sha256 $ModelPin --validation-log $Log --output-dir "$T\published"
```

Require exit 0, authenticate the printed output manifest and every payload,
and compare model/parser/rules bytes to the source. Repeat source-release on the
new output with its exact printed manifest pin and a second fresh output root:
this checks the same output-to-input boundary implicated by L11-final. Require
the same model revision `e8e55709ae7036edc77556e9`; do not require the original
package ID, because publication identity and validation have changed. Verify an
existing obsolete envelope is rejected and creates no output package; do not
manufacture a legacy fixture. Original installed/retained resources must retain
their hashes. Reusing an original candidate with a different Learner is not the
retest route: candidate identity checks remain strict.

Pipeline receives source and the new Learner identity for packaging; L&D receives
this correction and retests the resulting exact ZIP when built. The freshly
repackaged model is verification evidence, not an instruction to replace the
production model/catalog or selector. Final ZIP acceptance and consumer receipt
remain separate from this component verification.

## Completed verification

`bounded/verification.json` records **passed**; verifier process exited 0.
The packaged r5 interpreter/launcher registered the new Learner only into an
isolated test catalog (exit 0), published current v74 (exit 0), then republished
that output (exit 0). Existing obsolete release `models/1d1d6e0389f7235f565b2504`
was rejected (exit 1) with no output directory. Its files remained unchanged.

| Output | Package ID | Manifest SHA-256 |
| --- | --- | --- |
| Current source package republished | `0d6669defb8dfe76f5f7e76a` | `e54020025a228f1598fe50c3e1518125c3b09ac0dfcf41ecd2f55b2cab183500` |
| That output republished again | `21f3b411c8624cb6b83631a0` | `72d17969ce1bd4fa586e187c8cf7bbfb1c6cc700864c62571289836f7bbb5aec` |

All **2,744 native units** from complete genuine `20261108-MAKCNK` have identical
full matching results across the original package and both new packages: 2,719
template assignments and 25 provisional assignments. Model, parser and rule bytes
are unchanged. All recorded protected source/log/installed-resource hashes remain
unchanged. This demonstrates bounded genuine behavior and publication round-trip,
not independent model accuracy or coverage of every CK3 emission.

`learner-delta.json` proves the new Learner changes exactly one retained payload,
`template_learning/publish_native_model.py`; parser and operation declarations are
unchanged. Changed Python source parses, runtime logging ownership check and
focused whitespace checks pass. The recovery helper's full research workflow was
not executed: existing candidates are bound to their original Learner and no new
candidate was trained. Its changed publication path was source-reviewed and
syntax-checked; its owning publisher is exercised above.

Consumed **CMT-630** and its retained-v74 baseline evidence without repeating it:
the unchanged v74 `--bundle` path recreates all 15 shipped package files exactly,
98,092 contextual evidence rows / 4,513,944 occurrences, zero changed matches or
outcomes. That separate result is compact-export parity and does not substitute
for the repaired source-release checks above.

The first oversized local attempt is cancelled, not passed; the bounded attempt
is complete. No test worker from either correction attempt remains running.
No retained release, live catalog, service, database, model selection, Git branch
or commit was changed. Existing 133 recovery-unit follow-up and unrelated team
obligations are preserved. Incorporation into a newly built distribution and
exact-final-ZIP acceptance are still receiving work, not claimed here.
