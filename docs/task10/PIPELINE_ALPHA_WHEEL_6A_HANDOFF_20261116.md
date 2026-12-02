# Action 6a — corrected combined application wheel

16 November 2026. Pipeline / TREK-9 delivers to Launch & Distribution for
separately issued Action 6b. The shared `codex/alpha-cleanup` checkout is preserved.
No source runtime change, production activation, publication or deletion occurred.
Recorded checkpoint: TREK-9 **CMT-575**; delivery: **CMT-576**.
L&D's consuming receipt remains pending.

## Exact artifact and consumption

Artifact root:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\pipeline-action6a-20261116-v1`.

- Wheel: `application/ck3chronicle-0.0.3-py3-none-any.whl` beneath that root.
- Version: **0.0.3**; size: **864,806 bytes**.
- SHA-256: `090a779eba5ac97b90470565feb89a019a1fbb99b73bcb5a545ad6edcd17881f`.
- Composition: **173 payload files + five generated metadata members = 178**.
- `application-input-6b.json` supplies the exact `application` input, including
  the fingerprint of the actual installed application source. Do not substitute
  the earlier wheel merely because its filename/version is identical.

L&D authenticates these exact wheel bytes, consumes that application input in its
new versioned plan, and uses the supported `packaging/windows/build.py` installer.
Use actual Action 5 outer inputs and preserve distinct 121/82/154 exclusions.
The disposable `installed/` directory here is verification evidence, not a final
outer distribution to copy. L&D records its consuming receipt on TREK-9 and owns
the new manifest, short enclosing-folder label, ZIP and ZIP hash. Final ZIP copy,
extraction and Windows observations remain TREK-16 / Action 6c.

## Received inputs and preservation

Consumed Pipeline 4d CMT-505 and its [technical handoff](PIPELINE_ALPHA_ACTION4D_HANDOFF_20261115.md),
actual component receipts TREK-17 CMT-501 / TREK-20 CMT-502, Advisory CMT-524 and
the [completed caller receiving handoff](ALPHA_CALLER_REVIEW_RECEIVING_4E_20261115.md).
Additional 4e consumption is TREK-21 **CMT-571**; existing receipt tags remain.

Actual Action 5 delivery is TREK-10 **CMT-536**, TREK-11 **CMT-537**, with input
coordination TREK-9 **CMT-538** and the
[supplementary handoff](LD_ALPHA_SUPPLEMENTARY_5_HANDOFF_20261115.md).
Actual 6a consuming receipts are TREK-10 **CMT-568** and TREK-11 **CMT-569**.
The only application build-input delta is the frozen README at
`ld-action5-20261115-v1/build-inputs/README.md`, SHA-256
`ab395698ce21eda0072fea2c32a496d951e1e287f55ea186cae259c7fc851cae`.
It is consumed into newly generated METADATA. No payload/dependency/recipe delta.

The frozen recipe at `build-root/pyproject.toml` is the received 4d proposal,
SHA-256 `c4b015502ba5c2594efc95cf125915778d5397ad5341ba0b2ea62ed5aed5ef67`.
It retains reviewed metadata, three entrypoints, Python >=3.11 and chardet>=7.6,<8.
The stale root checkout recipe was not used or changed. Fresh module discovery
matches the exact allowlist; no old egg-info or broad source tree was used.

TREK-23 **CMT-544** records the post-Action-5 bounded no-safe-candidates outcome;
its manifest hash is `430badd41671a7e3ad9e2acc5792fd023a88eb5f7e3884a27daf18b3e4b980bc`.
Later Owner **CMT-551/553**, Pipeline CMT-560 and Learner CMT-567 explicitly leave
6a independent of the continuing itemized retention review. Later TREK-9 CMT-572
also protects these build inputs while a separate deletion proposal is prepared.
This is not a claim
that the later deletion proposal is complete or approved. Storage consumption is
TREK-23 **CMT-574**. All 173 sources and 173 prepared copies, recipe and frozen
README were freshly authenticated and remain available. Current build evidence
must remain protected. No concrete build prerequisite remains unresolved.

## Complete correspondence and ledgers

`authenticated-inputs.json` records original input paths, hashes and sizes;
`additional-delivered-pin-checks.json` authenticates the received 4e and Action 5
plan pins. `ledger-delta.json` records this version's README/metadata delta
separately from prior unchanged plans and ledgers.

`actual-wheel-members.json` and `installed-correspondence.json` enumerate every
actual member, SHA-256, size, source, installed destination and action. No missing,
unexpected or duplicate member remains. The supported installer validates RECORD;
all installed bytes equal the wheel and every payload equals its delivered pin.
METADATA, WHEEL, entry_points.txt, top_level.txt and RECORD were regenerated.

Three catalogs/selection files use the exact received replacements. All 49
unchanged Learner members are at `share/ck3chronicle/learners/releases/v74`;
all 15 model members retain `models/releases/af67c265afaa6deda0cce90c`.
The adjacent installed authoring template has SHA-256
`43c89f40f3b4f8852a8b0b9a7eea8eb3ad4dc7da04753706ee57f64d7cca6d37`.
Seven authoring operations, v1.9 parser, six separately authenticated shared
copies, Reporting's notes example and real renderer/template remain intact.
The 717-original-member accounting remains 177 keep roles / 540 exclusions / zero
unresolved; these are original roles, not the new wheel member count.

## Commands and evidence

Scripts and full command/stdout/stderr records are in the artifact root:

1. Repository `.venv/Scripts/python.exe -B build.py`: authenticate inputs, stage
   fresh tree, run the existing setuptools build/bdist_wheel route. Exact command
   and tool output are in `build-command.json`, `build.stdout`, `build.stderr`.
2. `finish-build-verification.py`: finish member/metadata/install verification of
   the already built wheel after correcting the README comparison described below.
3. Repository Python `prepare-verification.py`: authenticate and copy the 424
   received runtime inputs and install the pinned chardet wheel into disposable
   verification storage. `verification-runtime.json` records those inputs.
4. Disposable `installed/runtime/python.exe -I -B verify-resources.py`: actual
   installed imports, public model/Learner catalog resolution, all 48 authoring
   payloads, six shared copies and CLI help. `default-resolution.json` additionally
   verifies default installed roots and authenticated setup model choices.
5. Same interpreter with `verify-authoring.py`: create the exact current Learner
   from installed source, then run compact-path visual review of existing genuine
   candidate `aceb60f747d68e431269590b`. Identity and manifest match the received
   full pins; `authoring-verification.json` and `visual-receipt.json` record proof.
6. Same interpreter with `verify-reporting.py`: the prior genuine public-handler
   checker, adapted only for this artifact's paths and installed import assertion.
   `reporting-check-adaptation.json` pins the old and adapted checker. It copies an
   inactive existing three-Run database into isolated storage, generates three
   single reports and one window report, checks public stored records/rankings,
   JSON/text/HTML NULL exports and commentary rendering, then stops its handler.
7. Repository Python `complete-evidence.py`: final installed-byte check, metadata
   entrypoints/top-level verification, prior implementation correspondence,
   application fingerprint, 6b input and evidence pins.

`verification-summary.json`, `verification.json`, `verification-public.json` and
`verification-window-public.json` are the final results. Genuine history contains
8,854 records / 110,406 occurrences, 12 present-NULL records and four native
emissions. Defaults stay 5/3/20/5; the syntax/whole-file witness stays 12/44,199.
Source and copied databases remain unchanged, and the isolated handler is absent
after shutdown. No synthetic history, mock client or injected failure was used.

## Repairs and evidence limits

The first post-build README comparison rejected CRLF in generated METADATA.
The checker now normalizes metadata line endings for comparison. The frozen README
and wheel were not changed or rebuilt. Setuptools emitted existing license-table
and setup/install deprecation warnings; build exit was zero. TREK-11 lacked
producer/receiver tags and TREK-21 was already received, so protected receipt
commands rejected without incomplete operations; consuming comments preserve the
existing record conventions. An early final-evidence invocation stopped because
the reporting completion file did not yet exist; it was rerun after completion,
without rerunning the reports or changing the wheel. Busy protected locks were left untouched and later
read back before successful writes.

The protected helper permits one receiver tag. The old Action 4d
`receiver:advisory` tag was changed to the Owner-assigned Action 6a
`receiver:launch-distribution` after a dual-receiver update was rejected without
mutation. Prior Advisory receipts and unrelated tags/follow-ups remain preserved.

`prior-execution-correspondence.json` authenticates retained package bytes against
the earlier combined wheel. Prior genuine Watcher, model, learning and legacy
Reporting evidence is reused only for unchanged retained implementations. No new
natural CK3 lifecycle, training, specialized Learner diagnostics HTML or compare
execution is claimed. Unrepresented Reporting cases remain explicitly unverified.
No runtime-source changes required the logging ownership checker.

This wheel verification does not establish final-ZIP copy or Windows acceptance,
Scheduler/sign-in/console-Codex closure, fresh-machine acceptance, production
activation or publication. Those remain separately owned. Current 133 recovery-unit
and storage-retention follow-ups, original archives and all previous plans remain.
