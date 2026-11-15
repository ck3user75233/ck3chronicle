# v74 Windows copy failure and obsolete bundled source — 12 November 2026

The Owner reports that Windows folder-to-folder copying fails with an apparent
path/name-length error and asks about semantic-projection Python source in the
package. Treat r2 as a failed distribution candidate pending correction. Earlier
byte-integrity and runtime checks remain valid for their recorded scope; they
did not establish Explorer copyability or an appropriate shipping inventory.

Inspected ZIP: `.ck3chronicle/retained-releases/windows-v74-20261111-r2/ck3chronicle-v74-win-x64-r2.zip`,
SHA-256 `d573147cbbfbeb031d65a0c499502e6c58ab98df5660085d1c4825892245db2f`.
Exact inspection: `.codex-tmp/ld-package-review-20261112/inspection.json`.
No application, retained release, archive or production data was modified during
this diagnosis. The Owner subsequently reproduced **0x80010135: path too long**
on the semantic-projection catalog generator, reporting that failure depends on
longer overall source/destination paths. This is an Owner-observed Windows copy
failure, not an agent reproduction. Exact directory strings remain unspecified;
the error and path-length dependency are now confirmed by the Owner.

## Path finding

The longest archive member is 201 characters including the enclosing bundle
directory. In the delivered extracted directory, its absolute path is 295
characters. The longest single path component is only 64 characters: this is
deep nesting plus long release directories, rather than a >255-character filename.
The longest members are blind-review tools inside historical Learner releases.
Full 64-character release IDs appear in their directory names. The outer label
adds 25 characters including its separator.

Windows' traditional MAX_PATH boundary is 260 characters including the null
terminator; long-path support depends on the API/application and opt-in.
[Microsoft path-length reference](https://learn.microsoft.com/windows/win32/fileio/maximum-file-path-limitation).
The Owner's reproduced error confirms the reported path-length failure. The
inspection identifies the package's excessive nesting; the exact path at which
the Owner's copy crossed the boundary has not been measured.
Python's successful assembly/read is not proof of Windows Explorer copy support.
Registry changes or asking users to preserve unusually short paths are not the
proposed shipping repair.

## Exact semantic-projection file

The ZIP contains two identical copies of **build_semantic_projection_catalog.py**,
51,044 bytes / 1,268 lines, SHA-256
`011f32d34f47adaa5ebd758febe7b772c34ab1038213599771f899dc83a712f8`.
They are under `runtime/share/ck3chronicle/learners/releases/`:

- `bac89011106e2fcd8e48ebc5a14f9c3dd4304e68d35d79ac3401a7c749c76f0b`,
  catalog Learner v41, historical production order 5;
- `cff09dcdc1ef6ea063c589850ad37d1d2711a52e7bc766877422ffda96e1452e`,
  catalog Learner v45, historical production order 6.

The script implements the retired separate semantic-projection design:

1. Reads candidate message samples and adjudicated semantic annotations from
   `--candidate` and `--oracle` JSON inputs, then runs the old classifier.
2. Groups classified samples by contract and tries to infer selectors from
   typed slots/template positions to primary file/line, referenced symbols and
   referenced objects. Selectors must reproduce every supplied row; it records
   ambiguous selections, gaps and unresolved rows.
3. Builds a second catalog mapping classifier contracts to accounting, category,
   error type, confidence and reference selectors. Model contracts without its
   reviewed entries receive separate preserved-unclassified mappings.
4. Writes a product-shaped conversion audit, a compatible projection-catalog JSON
   and a calibration report comparing projected outputs with the annotations.

The legacy builder imports `ck3chronicle.classification.catalog`,
`classification.projection_catalog`, `parser.log_blocks` and
`ck3chronicle.semantic_projection`. Those dependencies are absent from the ZIP.
There is no `ck3chronicle/semantic_projection.py` in the installed application,
and no semantic_projection reference in its current site-packages Python source.
The current v74 retained Learner does not contain this generator.
This is obsolete retained source accidentally included in delivery, not evidence
that current ingestion/reporting executes a hidden projection stage. It is still
an inappropriate shipping payload, not something to dismiss as a harmless name.

[BAN-004](../BANNED_IDEAS.md#ban-004--a-separate-semantic-projection-stage) puts
error type, typed slots, validation, rendering and identity in the contracts
themselves. Task06B lists both runtime semantic_projection modules and this
generator as removed. The old retained snapshots remained and `pyproject.toml`
still explicitly includes both generator copies as wheel data (lines 157/288 at
inspection). L&D's outer builder installed every authenticated wheel member.
This explains how the deprecated source reached the ZIP despite active-source
cleanup. The earlier packaging checks verified correspondence, not this scope.

## Repair boundary and continuation

### Owner's subsequent scope and ownership — 12 November

The Owner explicitly rejects historical-release retention as justification for
including those archives in the alpha. [The completed shipping inventory](ALPHA_PACKAGE_AUDIT_20261112.md)
separates current/support payload, nonselected historical distributions and
uncertain files with per-file evidence. [The requested Learner handoff](LEARNER_ALPHA_PAYLOAD_CLEANUP_PROMPT_20261112.md)
places learning/model/parser content decisions with Learner, preserving current
user training capabilities. Pipeline integrates that disposition into the wheel;
L&D rebuilds and verifies the outer package. This supersedes any implication below
that Pipeline should independently decide Learner content. No files were removed
and no corrected wheel/ZIP is claimed by this audit.

### Historical packaging rationale clarified

Further tracing after the Owner asked why these releases ship found the Task07C
retention/execution design. Its prompt requires keeping at least ten production
Learner versions and ten model revisions, preserving immutable releases, and
delivering retained releases through installed resources. The implemented
[Task07C handoff](../TASK07C_SELF_CONTAINED_RELEASES_HANDOFF.md) explicitly records
installed Learner snapshots and byte-identical preservation of historical source.
Task10's Pipeline handoff later verifies every available retained Learner in the
wheel. L&D carried that existing wheel inventory into the ordinary Windows ZIP.

Therefore, the historical releases were deliberately packaged under that earlier
release-management design. Calling their presence simply an accidental copy was
too broad. Their preserved obsolete generator is not a current runtime dependency
or evidence of executing BAN-004's prohibited stage. The shipping-boundary issue
is that the ordinary user package also carries historical development/evaluation
distributions. The proposed correction separates that purpose from the user
installation; it must not be interpreted as deleting retained history or
disregarding the earlier preservation requirement.

Pipeline TREK-9 owns the wheel's resource inventory, catalogs and authenticated
application layout. Return this concrete receiving defect on that record:
deliver a coherent shipping wheel without the retired projection generators and
other obsolete historical source that is not required by the current product.
Keep required v74 model/Learner functionality and development-retention archives
intact. Retention of immutable development releases is distinct from selecting
the payload of a fresh installation. Identify any actual current dependency
before removal; do not silently prune files from an authenticated retained release.

Pipeline also needs to supply a compact resource layout/catalog mapping that
does not require 64-character directory IDs wherever the existing contract permits
separating identity from location. Learner lookup already reads catalog
`retained_path`; model selection currently also checks the package directory name,
so do not shorten that name without handling its owning contract deliberately.

L&D TREK-10 is reopened for the resulting outer ZIP, shorter enclosing folder,
updated instructions and measured path inventory. Preserve r2 as evidence.
Verify the corrected exact payload through ordinary Windows extraction/copy and
installed operations. TREK-16 retains the actual fresh-machine/Windows lifecycle
observations. No corrected ZIP or fixed-copy claim has been delivered yet.
