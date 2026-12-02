# G01 publish compatibility — TREK-17 / CMT-600

19 November 2026. Learner disposition for L&D TREK-16. No retraining, retained
release rewriting, model registration or activation is part of this work.

The [current-format repair](LEARNER_G01_CURRENT_FORMAT_REPAIR_20261119.md) is the
controlling source-release disposition and new-Learner retest. This document
supplies the unchanged-r5 baseline and existing-candidate export evidence.

## Disposition

**Owner clarification CMT-625 supersedes the initial fixture framing.** G01 concerns
current inputs; no backwards compatibility or historical fixture hunt is required
(BAN-005). L11 and L11-final supplied current matcher packages to a documented
source-release route whose loader still requires an obsolete envelope.
The supplied completed worksheet names these inputs:

| Attempt | Input | Result and attribution |
| --- | --- | --- |
| L11 | Shipped model `af67c265afaa6deda0cce90c`, manifest `57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925` | Current native-matcher-package; reported rejected as unsupported native release. Fresh local r5 reproduction confirms this boundary. |
| L11-final | L10 output `0681befa8546e3280d230a7d`, manifest `faeb980c3daa8ae1fc32e14c5d634ad9169671a3ad95930d13154d6c55ea0ad1` | L10's candidate export produces the same matcher-package artifact type. Remote bytes are unavailable here; this row is worksheet evidence, not an independent hash verification. |
| L10 | Candidate `567a95d8b452fd8fdc0052f0` through `--bundle` | Worksheet reports exit 0. Its success does not make its output a valid input to the other branch. |

The rejection occurs after authenticating the source manifest and before parsing
the validation log. It is not a log compatibility, inference or training failure.
The current workflow has a code/reference format mismatch. The loader rejects
current published inputs even though the documented route describes retaining
published definitions with a chosen implementation. Existing checks explain the
failure; they do not establish a requirement to retain an obsolete format. The
initial “no product defect / absent compatible fixture” disposition is withdrawn.

There **is a reference gap**: the current manual and the earlier Learner
documentation contribution say “compatible published model” without identifying
the required manifest/model schemas. Their illustrative `source-package` path
can suggest the shipped matcher package. The owning README now names the exact
formats. L&D should replace that paragraph with the ready-to-integrate text below.

## Current formats and the stale loader check

Selected Learner:
`697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b`;
manifest `eef3a57f551126f898c1952826149cfea263908fc62e1630840853d3ea6fa29c`.

| Route | Required input |
| --- | --- |
| `publish --bundle DIR` | Manifest `ck3chronicle.native-candidate-bundle`, `schema_version: 2`; candidate model `ck3chronicle.native-message-model`, version **6**; matching selected Learner, rules and parser v1.9, valid revision and native evidence. |
| Shipped `--source-release` check (stale, not the desired compatibility contract) | Manifest `ck3chronicle.native-model-release`, `schema_version: 1`; model `ck3chronicle.native-message-model`, version **6**, `status: published`; matching revision/parser/rules, exact artifact manifest and external hash pin. At least one genuine complete validation log is required. |
| Published output | `ck3chronicle.native-matcher-package`, `schema_version: 1`, model version **6**, matcher API `ck3-native-matcher-v4`. Use the package evaluation/registration interfaces to consume it. |

The legacy source manifest must hash exactly:
`empirical_template_model.json`, `parser.py`, `parser-manifest.json`,
`owner_rules.json`, `native-validation.json`, `assignment.py`, `continuations.py`.
These are distinct from a current matcher package's larger executable payload.
Passing the schema check alone is insufficient: payload hashes, model revision,
parser/rule consistency and the selected implementation must also validate.

A bounded search inspected 2,532 manifest paths across `models`, retained
`.codex-tmp` and `.ck3chronicle/wip` locations. It found 30 legacy release copies,
all containing model version 3 or 4; none supplies the model version 6 required
by v74. Two unrelated manifest files contain lists rather than model objects.
Access was denied to older pending runtime directories and four numpy probe
directories, so this is not a universal absence claim. Search evidence is
`source-release-search.json` under the evidence root below.

**This historical search is retained as investigation history, not a requirement
or an acceptance blocker.** Do not manufacture a legacy fixture. The genuine
compatible input supplied below is for current **candidate export**; it is not
presented as coverage of L11. Repair/disposition of the current source-release
route is coordinated with the active owner-clarification session (CMT-625/626).

CMT-627 confirms the repair boundary: the other active Learner session owns
`publish_native_model.py`, the source-only `recover_large_candidate_export.py`
producer, a newly identified retained Learner, and
`docs/task10/LEARNER_G01_CURRENT_FORMAT_REPAIR_20261119.md`. It will use the
authenticated current matcher-package loader and remove the obsolete input path,
with no dual reader. That session owns current manual/issue-register corrections;
this handoff supplies the independent r5 baseline and existing-candidate export
evidence. New release identities require Pipeline/L&D incorporation; no r5
payload is patched in place.

## Existing genuine compatible candidate

Input directory:
`C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\learner-v74-20261110\native\aac4cdd1d83aa409760592bc`.

Manifest SHA-256:
`1322cc4d981862fbd19c2df3bd5224fd26df52c35bbe24d82b82e0d984c7655b`.
Model SHA-256:
`ddc7a5ffccc3f459ede49caab4cb05c11894c85597658291b06ab668688d6c1f`.

This is the retained genuine v74 build input from 10 November: 80 original logs,
507 templates and a `unique_messages` count of 97,916. The earlier native identity
records 4,513,944 recovered message occurrences and 133 unresolved emissions.
Those are retained build facts, not new learning or independent accuracy claims.
The candidate includes its native evidence; export does not need retraining or
the original log paths to be rewritten. Keep the whole directory intact when
copying it to a separately authorized workstation location.

## Packaged retest instructions

Use a new writable work directory and the current extracted package. The following
uses the local r5 extraction exercised for this task; substitute the actual
installation and copied candidate paths for another workstation. Every option
before `publish` belongs to the outer retained-Learner launcher.

```powershell
$bundle = 'C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-action6c-repair-20261119\sandbox-r5\ck3c-v74-r5'
$candidate = 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\learner-v74-20261110\native\aac4cdd1d83aa409760592bc'
$release = '697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b'
$work = Join-Path $env:USERPROFILE ('Documents\ck3c-publish-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $work | Out-Null
Get-FileHash -Algorithm SHA256 (Join-Path $candidate 'manifest.json')
& "$bundle\ck3chronicle-learner-release.cmd" run `
  --root "$bundle\runtime\share\ck3chronicle\learners" --release $release `
  --receipt "$work\publish-receipt.json" --log-dir "$work\journals" `
  publish -- --bundle $candidate --output-dir "$work\published"
$publishExit = $LASTEXITCODE
```

Compare the input manifest hash to the pin above before publishing. Preserve the
actual exit, stdout, stderr, receipt and journal. Informational “Learner journal:”
stderr is normal. Do not treat output-directory existence alone as success.
Expected output package: `af67c265afaa6deda0cce90c`, manifest
`57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925`.
The output has `delivery_status: candidate_not_activated`; do not install it merely
to complete this check. The immutable export guard rejects a same-ID directory
with differing contents; use fresh output instead of modifying existing releases.

## Manual paragraph replacement for L&D

> Current candidates use `ck3chronicle.native-candidate-bundle` version 2 with
> native-message-model version 6. Export them using `publish --bundle` under their
> matching retained Learner. The output and shipped current model use
> `ck3chronicle.native-matcher-package` version 1. The shipped v74
> `--source-release` route currently rejects that current format because its loader
> still checks an obsolete native-model-release envelope. This route has a known
> current-input mismatch pending correction; do not seek or manufacture historical
> fixtures as a workaround. Candidate export and model catalog registration remain
> distinct supported operations and do not activate runtime selection.

Apply this correction to `docs/user/RELEASE_REFERENCE.md` under “Evaluate a
candidate and export a model package” when assembling the next manual. The earlier
illustrative source-release command must not be presented as a working current
package example until the current-route correction is delivered and retested. Preserve the earlier documentation
handoff as dated evidence; this disposition supersedes its unspecified compatibility
wording. Source/retained publishers and immutable releases remain unchanged.

## Verification evidence and acceptance boundary

Evidence root:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\learner-g01-20261119`.
The runner uses the packaged interpreter and `launcher.py learner`, exactly the
Python invocation made by the shipped `.cmd`, with the installed retained v74
catalog. Native stdout/stderr are recorded separately, preserving actual exits.
`input-pins.json` authenticates the complete candidate and installed resource
files before execution; `commands.json` retains commands, process IDs and outcomes.

Fresh r5 rejection of the shipped matcher package is recorded in
`source-package-rejection.*`: exit 1, `unsupported native release` at
`load_release`, no output directory. The original remote L11-final package was
not available locally and was not reconstructed.

The fresh packaged **candidate export passed**, exit 0. `verification.json` and
`bundle-publish-receipt.json` record successful completion. All 15 output files
are byte-identical to the shipped v74 package, including manifest
`57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925` and package
ID `af67c265afaa6deda0cce90c`. Candidate inputs and every pinned installed
resource retained their pre-run hashes. The native validation records unchanged
matches and outcomes on 98,092 contextual evidence rows representing 4,513,944
occurrences. This is compact-export parity, not independent accuracy or new
training. Actual stdout, stderr, journals, receipt and output are retained.

`implementation-correspondence.json` records the pre-repair comparison of three
owning source files with installed retained v74; all matched then. The parallel
current-format repair deliberately changes the publisher afterward. Do not use
that earlier correspondence as a claim that current source still equals v74.

The remaining work for L&D is receiving the **current-input source-release**
correction/disposition and its actual packaged retest. Candidate export evidence
must be recorded separately; it does not close that mismatch or establish final
release acceptance or new model-quality evidence. The existing 133 recovery-unit follow-up
and unrelated TREK-17 obligations remain intact.
