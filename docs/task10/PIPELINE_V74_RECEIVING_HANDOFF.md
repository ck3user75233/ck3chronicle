# Pipeline v74 receiving application — 10 November 2026

Owner-issued TREK-9 continuation:
[receiving assignment](../task10-deliverables/PIPELINE_V74_RECEIVING_20261110.md).
This is the early receiving application for Reporting and L&D setup integration.
Final combined delivery remains dependent on Reporting TREK-20's model-aware
commands/resources. It is not a final distribution or production activation.

## Application and resources

The isolated artifact root is
`C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\pipeline-v74-20261110`.
`artifact.json` identifies the wheel, installed files and source correspondence;
`source-pins.json` pins the complete frozen build inputs. `build_receiving.py`
records the assembly recipe. Keep this root intact for consumer receiving.

Wheel: `application/ck3chronicle-0.0.3-py3-none-any.whl`, SHA-256
`be8f66e9498a712d1bbe12baa8805d4fce66673f81e20b3e0a23d0be6391892d`.
The installed interpreter is `installed/runtime/python.exe` beneath that root.
The display version remains 0.0.3; use the wheel hash and application source
fingerprint to distinguish it from earlier 0.0.3 applications.

The build's default package is `af67c265afaa6deda0cce90c`, manifest
`57542e2457157b7a70db14eefe730d9a9da58c0e275c77255d87113390c52925`, with
retained learner `697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b`,
manifest `eef3a57f551126f898c1952826149cfea263908fc62e1630840853d3ea6fa29c`.
Both are authenticated and registered into the isolated build catalogs. Existing
retained resource bytes are preserved. Source and production catalogs/selectors
are unchanged. The existing binder, preparation, renderer and Reporting NULL
support match all seven Learner consumer-source pins; no replacement implementation
was introduced. Parser v1.9 resources also accompany the current learner module.

## CMT-263 setup interface

Public `setup.prepare(path, inputs, accepted=())` and
`setup.apply_setup(path, inputs, accepted=())` accept
`inputs['handler_launch_mode']` with `on_demand` or `external`.
The CLI exposes `setup --handler-launch-mode on_demand|external` in preview and
apply modes. For example, with the installation's exact interpreter/config:

```powershell
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig setup --handler-launch-mode external --format json
& $appPython -I -B -X utf8 -m ck3chronicle.cli --config $appConfig setup --handler-launch-mode external --apply --format json
```

Omission or a `None` API input preserves the existing handler table and mode.
A new configuration without the table retains the existing effective default,
`on_demand`. Explicit selection changes only `handler.launch_mode`; unrelated
handler fields and other configuration values remain intact. The configuration
owner validates the mode before setup effects. `config.handler_launch_mode(document)`
validates a prepared document; its no-argument runtime use remains unchanged.
Setup diagnosis validates handler controls and returns the handler configuration.
Existing configuration lock, Watcher lease, handler maintenance checks, database
preservation and atomic serialization remain in force. No worker is started by setup.
L&D owns GUI selection, Scheduler hosting and supported-launcher wiring.

## Early-source receipt

Watcher manifest SHA-256
`85d6c5911c52f6f68580a04635ffa527fb54e53035c752347e4bd5411b5a22aa`
and all 21 source/reference/evidence entries authenticated before edits.
Pipeline implements the explicit branch in `pipeline.ingestion._read_playset`.
It requires the delivered `early_session` facts, matching nonempty session,
PID/image-name/creation identity and observation time, with observation <= early
capture <= exit capture. It accepts only the fixed `playset-source/debug.log`
and confined regular `playset-source/evidence.json`; evidence facts and ordered
members must agree. It hashes the early protected debug file and retains normal
final-error-hash/pair checks. The ordinary exit/manual branch remains unchanged.
There is no schema change, re-extraction or substituted timestamp.

The supplied genuine verifier now passes: source Run `20261110-5EVEPN` stores
127 identical ordered members, genuine early time/hash and final error hash,
without ingestion warnings. Direct manual Run `20261110-5R8044` also passes.
Exact results: `.codex-tmp/watcher-exit-20261110/genuine-6888b070/verification.json`.
This reuses genuine October28 files with actual verification capture times and
explicit historical process identity; it is not a newly observed lifecycle.
Early source attachments and session evidence remain retained outside raw-log
expiry. No cleanup policy was added.

## Installed receiving evidence and remaining limits

Application revision:
`application-source-sha256:9f3d217a256667afe9d1b95b0d67a52f967cad02f77a129f3f6f80def09c650c`.
All 712 wheel entries authenticate through RECORD; application and data files
match their frozen source and installed bytes. Current application/learner source
correspondence, unchanged production guards and unchanged Watcher CLI function
bodies are recorded in `final-correspondence.json`. Runtime logging ownership and
`git diff --check` pass.

Receiving configuration: `acceptance-r2/paths.toml` beneath the artifact root.
It selects v74 and an isolated database. All disposable handlers stopped normally.
Reporting may use that config and the installed interpreter; no production
endpoint or database is needed. The following are genuine full-input ingests and
stored-record checks through the installed public handler:

| Input / stored Run | Verified result |
|---|---|
| Early/exit evidence, `20261110-G2Z7O9` | 4,785 records; 9,749 template + 142 provisional occurrences; all 127 early members/time/hash/pair preserved. |
| Genuine November6 blank-name input, `20261110-QXFZGF` | 3,977 records; 99,714 template + 705 provisional occurrences; 12 present-NULL PARAM records retain raw empty spelling and zero-width source spans. |
| Genuine October30 recovery input, `20261110-RG18N5` | 92 records; four unresolved recovery emissions retained byte-for-byte in the native shard, with stored review metadata. |

All 8,854 records reconstruct exactly by native region. Bindings retain exact
source spans and KEY/PARAM/VALUE/full-ID roles; optional absence remains distinct
from present NULL. Both main inputs passed duplicate ingestion with unchanged
records/playsets. The ordinary exit/manual playset path remains usable. Public
NULL query returns exactly the 12 stored witnesses; ordinary JSON/text/HTML report
exports preserve their messages. This is component/CLI evidence, not browser visual
acceptance or receipt of TREK-20's still-undelivered specialized model-aware reports.
Single-space NULL and blank KEY have no genuine witness in this receiving exercise;
those branches remain unverified. No synthetic history or injected failures ran.

The installed application also reads/renders 4,205 already-stored v1 records from
a copy of source-verification Run `20261110-5EVEPN` under its own 4ac4 lineage;
source and copied database hashes remain unchanged. This is stored-history
compatibility, not restoration of an older-model classification release gate.

Evidence under the artifact root:

- `acceptance-r2/verification-r4.json`: setup, public ingestion, records, spans,
  early membership, duplicate behavior and shutdown.
- `acceptance-r2/supplement-r2.json`: recovery preservation and ordinary report exports.
- `legacy-read/verification.json`: v1 stored-history compatibility.
- `watcher-authentication.json`, `artifact.json`, `source-pins.json`,
  `final-correspondence.json`: producer/build/source/resource correspondence.

Failed checker attempts are retained. The initial reconstruction assertion
incorrectly included log headers; the second used body-first storage order instead
of rendering order. Corrected checks compare each native region by name, then the
complete rendering. A resumption assertion incorrectly expected COMPLETED for a
duplicate ingest, whose correct result is NOT_COMPLETED; the report command first
used an invalid `--run` flag instead of its positional Run ID. These were verifier
errors, corrected without product changes or erasing failed evidence.

Natural early capture and stop evidence remains Watcher's named source receipt.
A complete new natural exit-to-Run lifecycle, actual installed Scheduler/startup
route, clean-machine and browser acceptance remain unverified. L&D owns supported
launcher zero-status recovery integration and installed-route acceptance.
Reporting TREK-20 remains prepared/todo without its model-aware source delivery;
resume it using this application. Final wheel/manual convergence follows that
delivery. No production configuration/selector/database, live runtime, immutable
release or historical Run was changed.

## Upgrade and rollback preparation

L&D can consume this wheel and setup interface now for isolated integration.
Reporting should use the identified installed interpreter and saved receiving
configuration recorded in the verification evidence, with ordinary `HandlerClient`
reads and the Run's own lineage. A missing model-aware Reporting delivery must
not be represented as successful specialized report compatibility.

For eventual Owner-authorized activation, first finish final application/manual
convergence, preserve the current immutable install and exact saved configuration,
and use the supported maintenance route to inhibit automatic starts and stop
Watcher, handler and observer with confirmed cleanup/exit. Install into a new
folder; authenticate all source/resource pins. Select the existing database and
new package through setup after maintenance, preserving other settings and roots.
L&D verifies its actual supported Scheduler/launcher route before acceptance.

If the new route fails, retain its journals and captures, inhibit its starts and
confirm all workers exited before restoring the previous installation/configuration
reference. Do not reset or restore an older database over new evidence. Stored
Runs retain their own lineage; keep the new resource release available for those
Runs. The old application is not assumed able to ingest or render new v2 NULL
records. Escalate a concrete compatibility failure instead of rewriting history.
These steps are prepared instructions; this assignment authorizes no live switch.
