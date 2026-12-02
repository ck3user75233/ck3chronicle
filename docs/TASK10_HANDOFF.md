## Owner-reported distribution defect - 12 November 2026

The r2 package is not ready for fresh-machine distribution: Owner reports a
Windows copy/path failure and obsolete semantic-projection source. Inspection
finds 201-character archive paths (295 in the delivered local extraction) and two
retired projection generators in historical Learner wheel data. Current v74 does
not import the retired projection runtime. [Diagnosis and repair boundary](task10/V74_WINDOWS_PACKAGE_DEFECT_20261112.md).
Pipeline TREK-9 receives the wheel-content/layout correction; L&D TREK-10 is
reopened for outer packaging and actual copy verification. TREK-16 remains open.
Prior hash/runtime evidence remains valid within scope; no fixed ZIP is claimed.
No retained release or production data was altered.

## Fresh-machine distribution r2 — 11 November 2026

Owner requested the complete ZIP and actual shipping instructions for a fresh
machine. Current artifact: `.ck3chronicle/retained-releases/windows-v74-20261111-r2/ck3chronicle-v74-win-x64-r2.zip`; 21,542,435 bytes;
SHA-256 `d573147cbbfbeb031d65a0c499502e6c58ab98df5660085d1c4825892245db2f`. Manual `manual-20261111-v74-r2` adds a plain-text
START-HERE guide covering fresh installation, setup, startup and first report.
The package contains 1,611 payloads and 28 manual inputs; no settings, databases
or test evidence. Application, launchers, runtime, tools, models and notices are
byte-identical to the received r1 payload, so its genuine runtime evidence carries
forward. Archive/member/link checks and shipped Verify/setup-help/report-help pass.

This revision changes documentation only. The Owner will install r2 on a fresh
machine; TREK-16 receives those actual observations. Use its included START-HERE.txt
and normal Startup.cmd controls there, not the prior machine-specific test helper.
No fresh-machine success or automatic-start observation is claimed in advance.
Earlier r1 artifacts, hashes and evidence remain preserved below.

## v74 Windows package delivered and locally received — 11 November 2026

L&D TREK-10/11 completes the final folder-local Windows package and manual:
ZIP SHA-256 `e8f8610270454b3a50984c3f04412032ba6ac58758c9e89c0752174437971104`,
21,529,931 bytes, 1,610 payloads; manual `manual-20261111-v74-r1` with 27 inputs.
The exact Pipeline CMT-425 wheel is unchanged. Setup-mode GUI/text selection,
CMT-393 supported-launcher status recovery and CMT-421 report documentation are
integrated. Installed genuine reports reconcile 8,854 records / 110,406
occurrences / 12 present-NULL PARAMs / four native emissions; complete file/mod
inventories and the 12/44,199 syntax witness pass. Setup/repeat preserves config
and database bytes. Direct normal wrappers pass stop/restart, surviving services
and all exits 0. Payload/manual/logging checks pass; test workers are stopped.

Package delivery/receiving: TREK-10 CMT-433/434; manual: TREK-11 CMT-436/437.
TREK-10/11 producer scope is completed. TREK-16 CMT-439 remains in progress for
actual Setup choices and managed CLI/Scheduler outcomes, console/Codex closure, natural
sign-in, complete early-playset/exit-to-Run/report and clean-machine observation
or explicit Owner disposition. Sandbox Scheduler root still fails 0x80070003;
direct wrappers do not establish those observations. The exact ordinary-user
environment and procedure are prepared, with no tasks/workers started for it.
Owner was asked to execute the existing scheduled route. No production change,
activation, publication, synthetic/fault testing or final Owner acceptance.

[Current receiving matrix and exact artifact](task10/LD_V74_PACKAGE_HANDOFF.md).
Earlier dated waiting/next-actor entries below remain history where superseded.

## Launch receiving continuation — 2026-11-07

Use [the current team deliverables](TASK10_LAUNCH_COMPLETION_20261107.md).
C13-r3 remains the latest recorded L&D package, not the final launch combination.
Receive finalized TREK-17, Watcher's early-playset/single-exit-capture revision,
lineage-aware reporting, CMT-263 setup integration and actual Windows startup
evidence on one new identified candidate. Prior valid receipts remain history.
Snapshot assembly is on hold for the next candidate; no runtime switch or completed
acceptance is claimed by this scope update.

## L&D startup continuation — C13-r3, 2026-10-19

Owner issued startup implementation; TREK-10/11/16 are in progress for this new
scope. Delivered intermediate C13-r3 ZIP d742ab13..., 1,516 files, combined runtime
r3 b9065707 and exact 19-input r6 manual. Source/member/manual/link checks pass.
Installed ordinary wrappers, progress, graceful stops, handler/observer survival,
genuine stored reads and both observer exits pass; all disposable workers stopped.
Three task XML definitions validate through Windows COM. Actual registration fails
0x80070003 in the sandbox; scheduled/session/job independence and controls remain
unverified. Pipeline setup-mode input is specifically requested on TREK-9 CMT-263;
L&D received its intermediate wheel CMT-265 and Watcher usage CMT-266.
Reviewed TREK-17 input, actual managed route/GUI/clean-machine and genuine final
lifecycle acceptance remain open. C11/C12 and separate local-cutover work preserved.
No production, dependency download or Git action. Exact current pins, source,
verification matrix and bounded ordinary-session procedure: [startup handoff](task10/WINDOWS_STARTUP_HANDOFF.md).

---

# Current C12 receiving — local-folder installation, 2026-10-14

Owner explicitly requires application, settings, Runs and journals to remain in
organized subfolders of the extraction location. This supersedes the C11 test
helper's automatic AppData placement. Journal discovery is a concrete usability
correction. Earlier C11 receipts and external installation remain valid history.

**Delivered C12:** [ck3chronicle-c12.zip](../.codex-tmp/task10-portable-20261014/final-utf8/ck3chronicle-c12.zip),
20,892,876 bytes, SHA-256
`a08a83ec7a5743f92f9143cdb33498c7d5b33c0e858cd2a0e31ca879f7409f96`.
Manifest SHA-256 `daa796c14f802e303a0b7c04098e1aad685cbab5f47b4d53922906006f28d35d`,
1,508 payload files. Application remains 0.0.3, wheel `f03afb5b...`, with unchanged
model, Learner, runtime, tools and licenses. Exact r5 manual has 18 inputs;
[manual manifest](../.codex-tmp/task10-portable-20261014/manual-edition-utf8.json)
SHA-256 `74f41fbc1464b83e5bb3d79814c3140b33f52c0e2e941190db803a7ce7b54e6b`.

Setup/Install-And-Setup and Start/CLI launchers use `settings/paths.toml` in their
own extracted folder; first setup uses `data/runtime` and `data/learner`. The
application is not copied elsewhere. Explicit config overrides remain for existing
setups. The bare Python entry point retains its original core default; no Pipeline
wheel or core configuration implementation changed. Verify checks all shipped
files and permits generated state in the reserved settings/data trees without
walking saved history. The acceptance helper now operates in place and puts its
receipts under data/acceptance; the new product archive needs no transfer helper.

**Open-Logs.cmd** displays the configured journal paths and opens their runtime
folder; `--no-open` prints only. Setup's completion page displays these paths and
an Open journal folders button. Both use the existing config/log-path APIs. The
manual explains extraction, folder layout, preservation during upgrades and both
journal directories. Saved paths remain absolute; this is installation in place,
not automatic migration of an already configured installation.

Local receipt: actual fresh setup using genuine CK3 paths through the installed
GUI backend, default CLI preview from C:/Windows, default doctor, Open Logs path
lookup, and Verify after generated settings/data pass. All final ZIP members and
18 manual inputs authenticate; 157 manual links/anchors, Python/PowerShell syntax
and runtime-logging ownership checks pass. Final CMD Verify, Install help and
Open Logs help/existing-config lookup pass. Final archive differs from the
exercised intermediate only in the manual date, release-note encoding and one GUI explanation sentence;
all executable Python and application/resource payloads correspond. Exact
[receiving](../.codex-tmp/task10-portable-20261014/delivery-receiving.json) and
[genuine setup evidence](../.codex-tmp/task10-portable-20261014/receiving.json).
No Watcher/handler was started; no capture/ingestion, production/Git action or
clean-machine claim. Same chat authored and received this revision.

**Remaining on TREK-16:** interactively receive C12 setup and Open Logs on the
Owner's other machine (fresh extraction to a short final path; run Setup.cmd,
confirm CK3 folders, save, then Open-Logs.cmd and Verify.cmd). C11's old installation
is untouched and must retain its journals. Inspect its Watcher/handler stop from
existing evidence before requesting another console test. Clean-machine condition
remains unverified because the Owner confirmed preinstalled development tools;
no renewed dependency-verification campaign is authorized. Owner acceptance follows
technical receiving. Producer packaging/manual revision has local receipt; future
concrete defects return to the same records.

**Correction to my earlier evidence request:** Watcher lifecycle events are in
`watch`, not only `logging`. On the existing test machine, Win+R then
`%LOCALAPPDATA%\ck3chronicle-task10-acceptance-c11\data\runtime` opens the parent.
Return both its `watch` and `logging` folders, with subfolders and rotated files.
The previous ZIP contained neither. Exit 255 after the batch prompt still does
not establish either graceful shutdown or a product defect. No reinstall is needed
to retrieve those existing journals.

---

# Owner-run external installation received — 2026-10-14

Received `ordinary-console.zip`, SHA-256
`df9f5089ec8ad4429340ba5cf174d2031a1b2447557aae37ab132d18ec456495`.
It contains the placement receipt, installed-check summary and console transcript.
[Preserved input and receiving](../.codex-tmp/task10c/owner-return-20261014/receiving.json).

**External C11 installation and bounded installed checks passed**, as recorded by
the Owner-run pinned helper. Application placement is
`C:/Users/Nathan/AppData/Local/Programs/ck3chronicle-task10-c11`; separate state is
`C:/Users/Nathan/AppData/Local/ck3chronicle-task10-acceptance-c11`.
The exact C11 manifest, selected model and application fingerprint match the
delivered artifact. Interpreter, import paths, model resources and handler identity
resolve inside that installation with the separate test config. Setup/checks ran
2026-10-13 17:30–17:31 UTC (2026-10-14 01:30–01:31 Hong Kong).

The transcript reports Windows `10.0.26300.0`, Windows PowerShell
`5.1.26100.9549`, CLR `4.0.30319.42000`. Owner confirms **some development tools
were already installed**. This is actual external-installation evidence, while
the clean-machine condition remains unverified; the helper's default false field
was not used to infer machine state. No dependency acquisition/reverification
requirement is reintroduced.

**Stop observation needs diagnosis:** the transcript returns to PowerShell after
`Start.cmd`, records `The pipeline has been stopped`, Watcher exit **255**, then
explicit `runtime-stop` exit **0**. Owner confirms answering a batch termination
prompt. Native command output and final Verify exit code are absent from the
transcript; Watcher/handler journals and the helper's `evidence/` directory were
not included. Do not infer graceful Watcher shutdown or attribute a component
defect from exit 255 alone. The earlier placement helper's successful stop/probe
remains separate from this later ordinary-console observation.

**Next action:** return the existing `evidence/` and `data/runtime/logging/`
directories from that test state. No reinstall or repeat test is requested.
Launch & Distribution diagnoses the stop outcome on TREK-16, then identifies any
bounded repair/check actually needed. Clean-environment acceptance also remains
open. Task 10 is not yet ready for Owner acceptance; completed producer scopes
and prior genuine workflow evidence remain valid.

Earlier extraction hit a path-too-long error; Owner reports that shortening the
ZIP name to `test kit` allowed extraction. Exact failed destination is unavailable.
The later placement/inventory success establishes a complete installed bundle.
No local product execution, production change or publication was performed here.

---

# Owner test handoff — 2026-10-13

Owner selected a **clean Windows machine or VM** for the remaining C11 checks.
The existing combined C11/r4 delivery remains current; no rebuild or dependency
download is needed. Refreshed TREK-10/16/11/9/12/15 and all later receipts before
preparing this handoff. Existing delivery/receipt comments remain authoritative.

[Transfer ZIP](../.codex-tmp/task10c/resume-20261013/ck3chronicle-C11-clean-windows-test-kit.zip)
contains the unchanged `READY_TO_MOVE_C11` folder, including the application,
manual, setup/check helpers and [Owner steps](../.codex-tmp/task10-final-20261012/READY_TO_MOVE_C11/OWNER_STEPS.md).
It is a transport wrapper, not a new product candidate: **20,941,002 bytes**,
SHA-256 `267f3563c3af3d1fbc2747b4e2486ad3be6d419b9a852a45f211add912ac47c7`.
Original C11 ZIP, saved delivery files, 1,506 staged payload files and all 18 r4
manual inputs authenticate; all 1,512 transfer ZIP members read back byte-identically.
[Exact transfer receipt](../.codex-tmp/task10c/resume-20261013/transfer-receipt.json).

**Owner action:** copy and extract the transfer ZIP on that Windows x64 machine,
with real CK3 folders available, CK3 closed and no other Watcher running. Open
ordinary Windows PowerShell in `READY_TO_MOVE_C11` and run
`.\Install-And-Setup.cmd`. Keep its separate test settings/data and shipped model;
confirm the real CK3 paths. Follow `OWNER_STEPS.md` section 3 for foreground
Watcher Ctrl+C, explicit handler shutdown and transcript. Preserve failed output
and existing directories if a step fails; do not overwrite or blindly rerun setup.

Return the actual Windows/PowerShell/.NET environment details, confirmation that
Python/Git/developer dependencies were not preinstalled, and the state directory's
`placement-receipt.json`, `verification.json`, `evidence/`, `ordinary-console.txt`
and runtime journals. The helper's conservative `clean_machine: false` field does
not establish the actual environment; supply that observation separately. This
session remains checkout-write-only and cannot execute the external/interactive
steps. No product runtime checks were repeated here.

The remaining sequence is: Owner runs these observations; Launch & Distribution
receives their evidence on **TREK-16**, resolves any concrete defect on its existing
producer record, and records the readiness recommendation; Owner then accepts
Task 10. Prior genuine ingestion/report/repeat/lifecycle evidence is preserved.
Source publication and production activation remain separate decisions.

One additional stale item was found: **TREK-7 / 10A** still said technical receipt
pending despite Pipeline's explicit CMT-80 receipt. Its satisfied design scope is
now closed using that existing receipt, without replaying receipt or design work.
TREK-10/11/9/12/15 already have completed producer scope. No other implementation
gate was found; the ingestion redesign remains deferred until after Task 10.

---

# Current Task 10 receiving: combined C11 / manual r4 — 2026-10-12

Owner direction **2026-10-12** removes additional upstream Python/ripgrep
verification, comparison downloads and remote binary correspondence from Task 10.
Existing working payloads and included licenses/notices are preserved. No network
request, dependency replacement or renamed provenance/licensing campaign is needed.
The historical acquisition failure is not a current blocker. The separate ingestion/
hash-lookup/failed-Run/retry redesign remains deferred; TREK-9/12/15 stay received.

**Completed locally:** previously blocked final assembly and combined-manual
integration, exact archive receiving and affected installed checks. **Still required:**
actual C11 external/clean-Windows installation observations and ordinary-console
Watcher Ctrl+C followed by explicit handler stopping. Task 10 remains **not ready
for Owner acceptance** until these existing environment obligations are received.

**Candidate 11**: `ck3chronicle-0.0.3-task10b-candidate11-win-x64.zip`,
**20,980,042 bytes**. ZIP SHA-256 `97f52263beca3387390d220d33ea461d6e60edaca7e70314096f473566750771`.
Manifest SHA-256 `7d820a624be69a96a182cf609b73cc6ef7fcbde3c110c78ab2be823807bf4af7`; **1,506 payload files**.
The complete manual is **manual-20261012-r4-application0.0.3**, all 18 delivered
document inputs, manifest SHA-256
`b58a48f4159368b01a2e742a0e2f33b7740c74a850273a602b5ac24fa3a240d2`.

[Package](../.codex-tmp/task10-final-20261012/build/ck3chronicle-0.0.3-task10b-candidate11-win-x64.zip) ·
[manual](user/README.md) · [exact local receipt](../.codex-tmp/task10-final-20261012/receiving.json).

Application **0.0.3**, wheel SHA-256
`f03afb5b6abb5d7ee42522d832089d16d20a259374a987ae88dcb0f1a523ee38`.
Model **2b12932103f3a3111a4e1880**, manifest
`02c70654c3ffa9678df80108985206a12c92bb67b0c36311fbec393b329e1505`.
Learner `2ec4b671428a75de65c0ccd614b3bf15e04fdb83444689821d71864c2caaf485`,
manifest `9ba2c5faa9253aafb2ddea5dc473819be68d43f669abc63a23463d6613151b8e`.
Python 3.12.14, ripgrep 15.2.0 / PCRE2 10.48, chardet 7.6.0 retain C10 bytes.

## Actual checklist disposition

| Item | Current disposition / evidence |
|---|---|
| Python/ripgrep upstream comparison/download wait | Removed by Owner. Existing local bytes/notices preserved; no replacement verification campaign. |
| Final local bundle/manual assembly | Complete, C11 with exact r4 input list. Old C10 and old manual freezes preserved. |
| Archive and installed content | All 1,506 payload hashes, wheel members and all 18 manual inputs pass after new extraction; no internal Task handoffs in ZIP. |
| Revised-manual receiving | 157 local links/anchors pass in extracted C11; Verify/CLI help/Start help and private imports/resources pass from C:/Windows. r4 prose and prior examples reviewed; unchanged executable/command examples retain their original genuine execution evidence. |
| Prior setup, ingestion, reports, repeat preservation, SQLite/shard access and journals | Valid C9 original evidence retained. C11 runtime/tools/launchers/application are byte-identical to C10; no new runtime requirement or gratuitous rerun. Original nine-file receipt authentication remains in task10c/resume-20261012/receiving.json. |
| External placement of C11 | Unperformed here: checkout-only write policy. Prepared existing helper authenticates/copies to a new per-user application directory and separate state. C9 external results remain historical C9. |
| Clean Windows operation | Unperformed. This developer host has Python/Git/Node; fresh extraction is not clean-machine proof. Requires actual clean Windows x64 with CK3 folders and PS5.1/.NET prerequisites. |
| Ordinary-console Ctrl+C and handler stop | Unperformed in this managed session. Exact foreground steps and expected/actual-result recording are prepared below. No forced exit or managed-PTY substitute. |
| Optional Windows sign-in shortcut | Unexecuted documentation variant; no startup registration authorized or performed in this continuation. |
| Owner acceptance / publication / production activation | Separate and unperformed. |

**Prominent next action:** follow [OWNER_STEPS.md](../.codex-tmp/task10-final-20261012/READY_TO_MOVE_C11/OWNER_STEPS.md).
Run its staged `Install-And-Setup.cmd` in an ordinary Windows session. For the
stronger clean-machine claim, move the whole transfer directory to a clean test
machine first. It uses new `%LOCALAPPDATA%/Programs/ck3chronicle-task10-c11` and
`%LOCALAPPDATA%/ck3chronicle-task10-acceptance-c11` directories; existing targets
are refused. Use real CK3 folders, isolated state and no competing watcher. After
setup, launch Start with the exact saved config, press Ctrl+C, observe return to
prompt, explicitly invoke runtime-stop and retain transcript/receipts/journals.
The helper's default `clean_machine:false` is conservative; record the actual
environment separately. These observations are the remaining TREK-16 work.

Performer: the same chat authored the revised manual and C11 assembly; no
independent/blind review claim. Local commands are in
[commands.json](../.codex-tmp/task10-final-20261012/commands.json), and
[host-preflight.json](../.codex-tmp/task10-final-20261012/host-preflight.json) records
access limits. No live handler, watcher, capture, ingestion or retention ran here.
Delivery and local receipt are recorded separately on TREK-10; r4 receipt on
TREK-11. Completed producer scope closes there; environment receiving remains on
TREK-16. No outstanding concrete implementation/manual defect was found.


---

## Historical record retained below

The following dated sections preserve their original scope. Current requirements,
inputs and next actions are given above; superseded dependency acquisition and
verification waits below are historical and must not be resumed.

# Task 10 integrated installation receiving

## Current receiving — 2026-10-12, TREK-16

**Task 10 is not ready for Owner acceptance.** Application **0.0.3**, integration
candidate **10**, and the separately delivered **10D-r2** manual are authenticated
and received within their stated scopes. Users have the same setup, genuine-log
processing, reporting and SQLite capabilities established by prior receiving,
plus the received 1,024-result cache and corrected saved-model help. The final
archive containing the revised manual and completed provenance/notices has not
been delivered. No completed journey was rerun in this continuation.

Current source manual: [user index](user/README.md). Its exact frozen edition is
`.codex-tmp/task10d/resume-20261012/manual-edition.json`, SHA-256
`5c7eb0f40faf4e98724d7aaa746875a278fc28e303b7db12d9c6cac005c8c80c`.
This pins 11 manual files and 13 bundle document inputs including two linked
Pipeline handoffs. **C10 still contains the earlier manual snapshot**: its six
canonical reference pages differ from 10D-r2. Receiving the separately delivered
content is not evidence of its inclusion in that archive.

| Received input | Exact identity and disposition |
|---|---|
| Pipeline 0.0.3 | Wheel `f03afb5b6abb5d7ee42522d832089d16d20a259374a987ae88dcb0f1a523ee38`; CMT-137 delivered, CMT-144 technically received, CMT-148 editorial receipt. Help/cache/reference correction complete; no outstanding Pipeline defect found. |
| C10 integration archive | `.codex-tmp/task10b/resume-20261012/build/ck3chronicle-0.0.3-task10b-candidate10-win-x64.zip`; SHA-256 `b4431ccbda13ba9ca69af0c9da38c519f8e166de2d51adc7e955e89699d65c02`, 20,985,384 bytes. CMT-161 receives usable integration input, not final distribution. |
| C10 manifest | `5c8b79908da3685ee5db253512d853abf50cf760572e9157dbad3fc862d8c7f2`; 1,503 payload files and all 627 application-wheel members match actual ZIP bytes. |
| 10D-r2 manual | `10D-r2-20261012-application0.0.3`; CMT-149/150 delivered; corrected help, cache, edition and coverage status received. Current content work complete; final archive inclusion is 10B's obligation. |
| Watcher r2 contribution | CMT-152/155; `docs/task10/WATCHER_DOCUMENTATION_HANDOFF.md` SHA-256 `ed57ca0c441960833c1342458c5a7011f7be6caa8d6296a143c0a53bcc65ed5d`. Retention advice now agrees with canonical manual and Owner's intentional independent 30-day policy; prose correction received. |
| Completed 10E-r1 | Both guides and the cropped image match their received hashes; TREK-15/CMT-131 remains completed. No replacement workflow requirement or duplicate assignment. |

Model, Learner, runtime and dependency identities remain those in the original
identity table below. C10 preserves 453 retained resource members and the C9
runtime/tool/launcher bytes. Its only changed application members are version,
CLI help, the completed-result cache bound, metadata and RECORD. The source/wheel
correspondence and prior genuine cache/workflow evidence support reuse; no new
model evaluation, lifecycle or ingestion campaign is justified by these changes.

### Latest acceptance resumption — 2026-10-12

Fresh protected retrieval of **CMT-135**, later **CMT-169**, and
**TREK-9/10/11/12/15** found no newer final archive delivery. Existing application,
manual and workflow receipts stand; no completed journey was restarted. Nine
original acceptance-evidence files still match their original manifest. The
Owner's deferral in CMT-168/169 completes the Watcher documentation follow-up;
10B must not wait for that deferred implementation. **CMT-170 on TREK-10** records
the current producer action: finish upstream correspondence/notices and deliver
a new archive containing received 0.0.3 and the exact CMT-149 manual inputs.

Fresh host preflight confirms Windows x64 build 26300, Windows PowerShell
**5.1.26100.9549**, loadable Windows Forms 4.0 and .NET registry release **533509**.
Git, Node and the repository's development Python are present. These observations
establish those prerequisites on this developer host only; they do not establish
clean-machine compatibility or final installed native dependencies. The session
still permits only checkout writes, with no approval route. No external write,
runtime command, GUI walkthrough, Watcher/handler operation or new installation
acceptance occurred. Ordinary-console stopping remains unverified.

Evidence and saved protected reads are in
`.codex-tmp/task10c/acceptance-20261012/`, especially `continuation.json` and
`host-prerequisites.json`. Original receiving and authorship disclosures below
remain unchanged. Resume **TREK-10** for its missing final delivery; **TREK-16**
then receives only affected changes in an authorized external installation with
separate state on documented clean Windows, using an ordinary interactive console.
No duplicate assignment or new product decision is needed.

### What the earlier continuation actually checked

Fresh read-only authentication verified the C10 archive and every manifest member,
exact application wheel correspondence, all 13 frozen manual document inputs,
the separate supporting snapshot, current Watcher r2/source pins, unchanged 10E
assets, and nine original acceptance-evidence files against their original
`evidence-manifest.json`. C9's Run `20261008-3WKDZ4`, 1,066 records / 1,838
occurrences, 133 playset members, repeat preservation, reports/SQLite/shards and
23 journal correlations remain valid **original receiving**, not new execution.

C10 installed-command/model/import checks and 10D-r2's 65-link, 8-JSON,
43-PowerShell-syntax checks are reused from their exact hashed receipts. The
previously received 1,027-operation cache verification remains producer evidence.
No runtime command, watcher/handler, capture, setup, ingestion, retention,
database query or service stop was run in this continuation. No new failed check
or product defect was found; unavailable acceptance conditions remain unverified.

Performer: **this chat authored the recent C10 and 10D-r2 work in earlier turns**.
This receiving is an explicit role change with declared prior involvement, not
an independent or blind guide review. The original 2026-10-09 acceptance chat's
separate-author identity and evidence remain historical facts below. No subagent
or second trial was invented to claim independence.

Exact evidence: `.codex-tmp/task10c/resume-20261012/{receiving.json,preflight.json,receive.py}`,
protected producer snapshots and saved receipt/update requests. Original handoff,
plan/status/current-pointer bytes are preserved in its `before/` directory.

### Remaining acceptance work and accountable next actions

Owner direction, 2026-10-12: defer the newly discussed ingestion/hash-lookup,
failed-Run metadata and retry changes until Task 10 is complete. The initial
reconciliation-authority question is withdrawn; the proposed Watcher lookup
does not run in the delivered application and is not a Task 10 acceptance
requirement. No ingestion design decision is needed to finish Task 10.

| Remaining item | Actual state and next actor |
|---|---|
| Final bundle/provenance/notices | **10B / TREK-10** must obtain and compare pinned upstream runtime/tool archives, complete corresponding notices, include the exact received manual and deliver a new authenticated archive. Its last acquisition failed; no completed provenance claim is received. CMT-149 supplies the exact manual inputs. Do not patch C9/C10 in place. |
| Watcher follow-up disposition | **TREK-12** retains the history and received retention correction. The Owner explicitly deferred the new ingestion discussion until after Task 10; the original authority-recovery question is withdrawn. This is no longer an open Task 10 decision or implementation gate. |
| Actual Watcher behavior | Source and 0.0.3 wheel `watcher_processing.py` still match hash `aa2fd3d0d1b3fb3c4282659c27a7b95268ed551af8af3d124ddf672f3e887768`. No automatic stored-Run reconciliation code was delivered. Current manual correctly states absence. If an authorized later change is delivered, Pipeline packages it and Docs revises affected sections on the existing records before final receiving. |
| External and clean-Windows receiving | **10C / TREK-16** needs an authorized external installation directory plus separate writable state on a Windows x64 environment with documented absence of preinstalled Python/Git/developer dependencies and actual PS5.1/.NET/native prerequisite checks. Current policy permits only checkout writes, with no escalation. This developer host cannot establish the clean-machine requirement. |
| Ordinary-console stop | **10C / TREK-16** follows the final manual against the final installed artifact in an ordinary interactive console: Watcher Ctrl+C, return to prompt, then explicit handler stop and journal/result inspection. No competing watcher, forced CK3 exit, or managed-PTY workaround was used here. |
| Final recommendation | **10C / TREK-16** authenticates the final combined delivery, repeats only affected checks, and updates the Owner recommendation. Any subsequent concrete source/manual repair returns to its existing producer record. Source publication, hosted upload and live activation remain separate. |

Pipeline **TREK-9** and Docs **TREK-11** are completed for their received scope
(CMT-158 and CMT-159); final assembly and installation stay with 10B/10C.
Watcher retention r2 is received at CMT-157. CMT-160 records the correction below.
TREK-12's disputed follow-up is dispositioned by the Owner's deferral at CMT-168;
its received documentation scope is completed without a runtime change.
CMT-169 records the acceptance continuation and remaining work on TREK-16.

The phrase "unavailable ingestion result" in the earlier question was imprecise:
the handler can no longer return a request's completion response after that
response leaves its memory cache, while a successfully written Run can still
exist in SQLite. A lookup by the input log hash would ask whether such a Run
exists; it would not reconstruct a lost response. Source inspection establishes
that distinction, but does not establish that automatic lookup was requested.
The inspected logs contained no occurrence of the unavailable-result branch;
absence in retained logs does not prove it could never happen. The Owner should
not have been asked to recover authority for an agent-repeated claim. The initial
question is withdrawn. Earlier comments remain as history, not implementation
authority. The prepared Pipeline investigation prompt is held and not dispatched.

## Original 2026-10-09 receiving and dated continuation

The following sections retain the original C9 checks, limits and tracker recovery.
Their then-current input/action statements are superseded by the current section
above; no original evidence or accurate historical checkpoint has been rewritten.

2026-10-09, Asia/Hong_Kong. Launch & Distribution, **10C / TREK-16**.
**Task 10 is not ready for Owner acceptance.** C9 is a usable Windows review
distribution: users can configure it, initialize storage, process a genuine
protected CK3 capture, inspect reports and read stored data with bundled SQLite.
The final distribution containing the agreed manual and next application has
not been delivered. Binary provenance/notices and clean-machine receiving remain
open. Owner acceptance, source publication and live activation are separate.

The [manual](user/README.md) is the C9 reference edition with the 2026-10-08
retention correction and **10E-r1** workflows/external-data guide. It is available
in the checkout; C9's archive contains only the earlier producer references.
Do not tell a C9 ZIP user that the complete manual is already inside it.

Fresh 10C checks on Windows 11 produced Run **20261008-3WKDZ4**, with **1,066
diagnostic records / 1,838 occurrences** and all **133 captured playset members**.
Reports, the public handler and the guide's literal read-only SQLite example
agree. Repeat setup preserved the database, protected capture, native review and
saved choices. All 1,492 bundle files and 627 application-wheel members authenticate.
This execution used a fresh extraction and isolated state **inside the checkout**.
It does not establish cold-machine or fresh external installation acceptance.

## Release identities and actual environment

| Item | Identity |
|---|---|
| Windows archive | `ck3chronicle-0.0.2-task10b-candidate9-win-x64.zip`, 20,909,122 bytes |
| Archive SHA-256 | `db1ed81f050e13c93652681e829c18ef282a92965c116aee0fc59cea49eedfc1` |
| C9 manifest SHA-256 | `066ae6f7378372074c575cd9c5c8e75257c809ec65575526a0fee7979f9f4aa5` |
| C9 application | 0.0.2, wheel `2de516e02aae2e858f1b2f2d34a5ec89ba69306e7001477c29d1857d9ffbd594` |
| Next Pipeline wheel, not installed here | 0.0.2, `94987fb06eeac685eb5b57a87edc41e58da1df9730ff8bf15ba7a023750ab489` |
| Model | `2b12932103f3a3111a4e1880`, manifest `02c70654c3ffa9678df80108985206a12c92bb67b0c36311fbec393b329e1505` |
| Model revision / schema | `3bc531d578074e6a430c161e` / 6; SQLite schema is separately 3 |
| Retained Learner | `2ec4b671428a75de65c0ccd614b3bf15e04fdb83444689821d71864c2caaf485`, manifest `9ba2c5faa9253aafb2ddea5dc473819be68d43f669abc63a23463d6613151b8e`, algorithm v61 |
| Runtime / tools | Private CPython 3.12.14 x64, chardet 7.6.0, SQLite 3.53.1, ripgrep 15.2.0 / PCRE2 10.48 |
| Dependency pins | chardet wheel `99bdf02c44a943448e82196ea735bd057a3ecc3e0b9a82dbbeff8f563fd9ae64`; rg.exe `d6819db642cdbfcc3f70d096eb357af8a7f4177a1df60aef000fa209ce81fd40`; runtime input inventory `c8df0223b1a7b58ae4a1c319cc3da3d16d8a80691883c5ee6f38a519d06a842a` |
| Source basis | Local HEAD and Task09 tag both resolve to `709ea7842a0202c420b43355b18be91d8ca196a3`; Task10 additions are uncommitted and identified by artifact bytes, not that tag |

Preflight observed Windows 11 build 26200, installed Git and Node, and the
repository development Python environment. No `python` was found on ambient PATH;
that does **not** mean Python/developer dependencies are absent. The bundle's
actual interpreter, import paths, application, model resources and configured
ripgrep all resolve under the new installation. The handler's effective-config
identity matches the installed foreground API and chosen task settings.

The session permits writes only inside
`C:\Users\nateb\Documents\ck3chronicle`, with no escalation route. It cannot
create a fresh external installation/state. Reading the existing external C9
`release-manifest.json` returned `PermissionError(13)`; no alternate access route
or outside write was attempted. Final receiving needs an authorized external
application and separate writable state location on a clean Windows x64 VM or
physical host with documented absence of preinstalled Python/Git/developer tools,
and verified Windows PowerShell 5.1/.NET desktop/native prerequisites. No such
environment is available in this session. Hiding PATH or creating another folder
would not meet that requirement.

Actual prior external placement is retained as **reused owner-run evidence**:
10B's receipt completed 2026-10-08T12:02:56Z, application
`C:\Users\nateb\AppData\Local\Programs\ck3chronicle-task10-c9`, separate state
`C:\Users\nateb\AppData\Local\ck3chronicle-task10-acceptance-c9`.
Its private imports/model/tool, GUI save, Verify and handler stop passed. C4's
genuine ingest/report/repeat receipt applies to unchanged application/runtime
bytes. Neither receipt is a clean-machine result or fresh 10C external execution.

## Who followed which guide

This Launch & Distribution 10C chat did not author the guide. It read the author
handoffs and supporting recorders before execution; this was an informed receiving
check, not a blind novice trial. Fresh commands followed documented CLI setup,
captured-input, reporting and external-data paths with real location/Run
substitutions. Public-handler checks supplement those user steps to verify hidden
effects. GUI first/repeat/confirmation evidence is explicitly reused from 10B;
there was no new GUI session. The existing genuine cropped folder-page screenshot
was inspected and agrees with the guide. It proves visible controls, not storage.

Every manual/asset hash is pinned in ignored
`.codex-tmp/task10c/authentication.json`; all canonical 10D hashes and the 10E guide
delivery hashes were rechecked. Key revision pins:

| Guide | SHA-256 |
|---|---|
| INSTALLATION.md | `a651853fd7918ae9c4d9abec5b59bbe82ae1477ab9bd45476af677673f656327` |
| CLI_REFERENCE.md | `1c9223535dcd68b44e46e8d7db4d80fca9c2f851410aeb043d4a4eabf7ca1030` |
| CONFIGURATION_REFERENCE.md | `f777a357aab7b442a6f53451b4a2f0227809923a69b76fb6e7d03636991ab1d5` |
| WORKFLOWS.md | `1a3aff1530e6df4f6d5c4b04130db81d0a4fb88c6ff63b3e2238ecb7eff8e47d` |
| EXTERNAL_DATA.md | `0f383c5b0f58961e1786761d5f73172116eaf3a955ae7a6845e9e3b92a1ce184` |

## Journey evidence

All fresh rows below use the exact C9 archive/manifest above, extracted under
`.codex-tmp/task10c/installation/ck3chronicle-0.0.2-task10b-candidate9-win-x64`.
Settings are `.codex-tmp/task10c/state/settings/paths.toml`; database is
`state/data/runtime/ck3chronicle-schema3-20261008T203544Z.sqlite3` beneath that
evidence directory. Source input is the genuine retained `20261003-D3N7ZQ`
capture, full log hash
`5a7b93d8ee374c60f767593631713eaf8719004ba4f9cf33e7eb5d812dbec629`.
Original capture metadata/playset and all copied input hashes were preserved.
The Run ID date is returned product identity, not the local date of this report.

`commands.json` records exact argv, cwd, guide section, expected/actual exit and
stdout/stderr filenames. `commands-recorded.ps1` supplies copyable transcripts
of commands already executed; do not replay it wholesale. `verification.json`,
`stored.json` and `supplement.json` record state and output comparisons.

| Guide section / command or input | Expected and observed result | Disposition |
|---|---|---|
| INSTALLATION prerequisites/extract/Verify; `Verify.cmd` before/after | Exact ZIP hash; safe extraction; 1,492 files authenticate both times | Fresh in-checkout pass; final external/cold environment open |
| CLI_REFERENCE Setup; `setup --help`, suggestions, model inventory before config | Commands work without config; suggestions use actual Steam and Windows Documents paths; exact shipped package visible | Fresh pass; no default-config file written |
| CLI_REFERENCE Doctor; first-use absent configuration | Exit 2 names exact missing file, unavailable dependent checks and corrective setup route; no fallback | Fresh genuine missing-state pass |
| CLI_REFERENCE Setup preview/Apply; five individual `--accept-path` fields | Preview leaves config/data absent. Apply saves chosen roots, model pin, bundled tool and exact initialized database path | Fresh pass; setup starts no watcher |
| WORKFLOWS Set up / doctor | CK3 identity uses common/events/map_data plus adjacent ck3.exe; logs directory and current error.log checked separately; write access honestly unverified, exit 2 | Fresh pass; config/DB unchanged by doctor. Genuine absent-current-log and suspicious-game cases unavailable |
| INSTALLATION / WORKFLOWS GUI folders | Actual editable Browse/text controls, healthy defaults, changed-path recheck and final Save | Reused C9 GUI evidence and genuine image. Later Owner healthy-default decision supersedes mandatory per-checkbox clicking; text/CLI retain explicit per-root acceptance |
| WORKFLOWS Process an already captured log; normal `ingest --database ... --capture-directory ...` | Exit 0, COMPLETED, Run 3WKDZ4, configured package; public handler confirms 1066/1838 and original 133 playset members | Fresh pass; not a new CK3 lifecycle |
| WORKFLOWS Find a Run / Export; `runs`, frequent report text/JSON/HTML, limit 5 | Exit 0, actual files; 5 displayed records, totals 1066/1838; JSON and stored counters/rows agree | Fresh pass; source context is current external evidence, not a preserved mod snapshot |
| WORKFLOWS repeat / CLI_REFERENCE setup Apply again | Exact populated DB/capture/review file hashes and parsed settings remain unchanged, same model/tool/roots, no extra database | Fresh pass |
| WORKFLOWS stop / `runtime-stop` | Both task handler instances emit database_closed and handler_stopped; foreground API identity matches installation/config | Fresh handler-stop pass; no watcher started/stopped here |
| EXTERNAL_DATA bundled Python SQLite example | Literal guide block, mode=ro short transaction, SQLite 3.53.1/schema 3; 1066/1838 equals product; template 1057/1775, provisional 9/63 | Fresh pass |
| EXTERNAL_DATA separate shard query/view | New Run's shard empty as stored; genuine historical OSPK8G shard 418 bytes, 3 emissions/3 units, hash `6925e2c7d6c36f76af28eba6850804f022d0947d8fdb265570f27f79278729c7` | Fresh literal viewer execution and hash checks; old package `4ac4e8ee92346e6d14eacfbf` remains separate evidence |
| WORKFLOWS execution journals | 23 foreground request pairs match handler COMPLETED results; ingest result names stored Run; setup_completed present; both started handlers stopped | Fresh contents/outcome pass, not exit-code-only verification |
| WORKFLOWS model change/history; release-admin examples | 10A.1 genuine model-switch/new-lineage/restore and Reporting/Learner producer receipts retain exact identity and byte correspondence | Reused selected evidence; no new corpus/build/publication, fabricated history or exhaustive option claim |
| WORKFLOWS Start/observe/stop | Eight installed Watcher/shared modules match authenticated contribution; four lifecycle modules and five CLI functions correspond to earlier natural session | Reused capture/lifecycle and C3 startup/config/duplicate receipt; ordinary-console Ctrl+C remains unverified |

The source/module classification inventory still accounts for all **106** discovered
`__main__` fronts. The three console scripts, CMD fronts, supported model/Learner
operations, TOML/query inputs and generated/immutable files are accounted for in
[10D's coverage](task10/DOCUMENTATION_HANDOFF.md) and
[interface inventory](task10/INTERFACE_INVENTORY.md). Effect verification is selected
examples plus applicable reused evidence, not every command/option combination.
One-shot/manual-log variants, concurrent external writers, interrupted recovery,
unrepresented failure paths and waiter/concurrent cache eviction remain unverified.
Reshaping stored JSON and separate shard viewing are accepted MVP limits.

The unchanged lifecycle receipt is
`.codex-tmp/pipeline-refresh-20261005/switch-verification.json`, hash
`010f1133d6c2270c08929d0ca3ffe13d6674f759f2bcb330f17c9fca757ee974`.
C3 startup evidence is `task10b/verification-candidate3-final/watcher-check.json`,
hash `3e89301bc435af25b26f72f1cc4fe112bc66c182327e89a052e1d71e185cd0c3`.
Their original identities/limits remain. Reuse satisfies unchanged-path evidence;
a fresh C9 full lifecycle is not newly imposed merely for checklist completion.
If the pending Watcher reconciliation changes that path, receive its exact source
first, then identify only affected natural-session checks. Ordinary-console stop
needs an owner-timed normal terminal exercise with exactly one authorized watcher
and isolated state; do not force CK3 exit or compete with production observation.

## Producer receipt and remaining actions

| Record / owner | Consumed delivery and receiving disposition | Remaining action |
|---|---|---|
| TREK-10 / 10B | C9 ZIP/manifest, r7, CMT-91 plus later CMT-120/124 manual deliveries. Archive/import/setup/ingest/report checks pass within stated scope; actual external receipts reused | **Open producer work:** finish upstream binary correspondence/native notices, consume final agreed manual and received next application, deliver authenticated final archive. CMT-127 identifies exact inputs. No new bundle assembled by 10C |
| TREK-11 / 10D | C9 canonical references including retention correction; full hash/106-interface coverage checked, fresh guide commands work. Current review edition usable | Update stale pending-Pipeline-delivery wording in coverage handoff from CMT-126; coordinate final edition with 10B. Core manual's C9=256 claim remains correct. Technical ingest-help defect belongs to Pipeline, not Docs |
| TREK-15 / 10E | CMT-117/118, unchanged 10E-r1 guide/image hashes; fresh captured-log/report/repeat/SQL/shard/journal receiving passed | Current guide content received; no guide defect found. Close received guide work; final archive/environment/console-stop receiving remains TREK-16. Return any actual replacement-edition correction to this same record |
| TREK-9 / Pipeline | Original CMT-83 receipt corroborated; CMT-126 cache wheel authenticated. Only executable AST change is 256→1024; 453 shared-resource members unchanged. Reviewed producer's genuine 1,027-operation bound/deduplication receipt | Cache source/artifact received, **not a newly installed cache wheel**. Existing CMT-106 still open: ingest help says omitted package uses catalog default, although saved model is authoritative; supply bounded owning correction and any remaining GUI-reference disposition in replacement wheel/reference. Keep Pipeline open for this concrete follow-up, not 10C environment |
| TREK-12 / Watcher | CMT-96/109 correspondence and later CMT-122 read; unchanged startup/lifecycle receipt reusable | Supply requested retention-prose correction and identify/deliver already owner-requested stored-Run reconciliation on its canonical record. No replacement implementation was found. No new scope commissioned by this receiving |
| TREK-16 / 10C | Fresh partial receiving recorded here, exact evidence retained | Receive final bundle and affected changes; use authorized external isolated placement and clean Windows environment; resolve ordinary-console stop evidence. Owner retains acceptance |

No new product defect was discovered in the executed guide journeys. The known
Pipeline help discrepancy is reproducible in C9/current source at ingest
`--package-id` help; the manual correctly describes saved selection. Existing
Watcher follow-up is not silently repaired or represented as shipped. The final
archive must identify whichever corrected wheel is actually supplied; the
`94987fb0...` candidate is a current input, not an assertion that later fixes exist.

### Recorded receipts and tracker reconciliation

**Resolved 2026-10-10 under explicit Owner recovery/debugging assignment.** CMT-132
remains exactly once with original author/content; its original marker was
archived and reconciled under the canonical maintenance lock. The helper's strict
TOON decoding is repaired; no pinned dependency changed. Recovery is recorded in
TREK-9 **CMT-133**. The previously prepared Watcher follow-up is now **CMT-134**;
TREK-15 is **completed** against CMT-131; TREK-16's current description and
**CMT-135** now record partial receiving and the remaining product/environment
work. No receiving tests were rerun and no earlier comment was replayed.
See [recovery diagnosis and verification](TREKKER_CMT132_RECOVERY.md).

The following describes the original incident and previously deferred writes;
its marker-pending/unexecuted statements are historical, superseded above.

Saved receiving dispositions are **TREK-10 CMT-129**, **TREK-11 CMT-130**,
**TREK-15 CMT-131**, and **TREK-9 CMT-132**. The cache producer used a checkpoint
rather than an outstanding delivery, so the protected `receipt` command refused
without mutation. Its existing `handoff:received` tag still describes the prior
receipt; CMT-132 explicitly records this later cache receiving.

The subsequent protected comment **committed CMT-132**, then its native output
decoder failed: `Expected 10 inline array items, but got 18`. Protected task/history
reads confirmed the exact intended comment, and no duplicate was sent. Trekker's
incomplete-operation marker remains with token
`7c146332-790a-423c-8d2a-c4bb8f562f32`; no access lock remains. All writes stopped.
Win32 process-command-line inspection returned Access denied; Node PID 20648
exists but its role cannot be verified here. Thus the required stopped-client
condition for marker removal cannot be established. No process was stopped and
no marker/helper/database was modified to bypass this condition.

**Pipeline's pilot owner must reconcile this genuine tooling failure** using the
[documented procedure](TREKKER_CLI_PILOT_HANDOFF.md#lock-incomplete-operations-and-stopped-client-backup)
in an environment that can inspect/coordinate clients. Preserve the marker,
acknowledge already-saved CMT-132, and perform only the remaining known writes.
Exact request/read/history/marker copies and process limitation are in
`.codex-tmp/task10c/tracker-reconciliation.json` and adjacent files.

TREK-15's receiving comment is saved, but its **completed status update was not
executed**. The Watcher follow-up comment and TREK-16 final checkpoint/description
are also unexecuted; their prepared JSON requests are in the same evidence
directory. Existing CMT-122 still carries Watcher's actual outstanding request.
This handoff is the continuation point until tracker reconciliation; do not claim
that a prepared request has been saved to Trekker. TREK-16 remains in progress.

Acceptance recorder errors are preserved in `receiving-summary.json`: an initial
wrong manifest filename, a CP1252 read of a successful UTF-8 report export, and
an incorrect comparison of effective-config fingerprint to raw TOML bytes. The
last was corrected using the installed `runtime_identity()` contract; identities
match. These are receiver errors, not software failures or undocumented user
environment repairs. Original ingest/exports were retained rather than repeated.

## Publication and continuation

Current prepared inputs are the exact C9 ZIP, the next Pipeline wheel at
`.codex-tmp/pipeline-cache-1024/application/ck3chronicle-0.0.2-py3-none-any.whl`,
unchanged model/Learner pins, and manual/asset hashes in `authentication.json`.
They are **not yet one final publication input set**. 10B must supply final
archive/hash, corresponding notices/provenance and exact manual revision after
owning repairs. 10C then rechecks only affected journeys and preserves valid C9
evidence with its original identities. A later authorized publisher needs that
final set plus an exact Task10 source pin; current Task09 tag does not identify it.

No Task10 commit/tag, push, hosted upload, owner-production upgrade or restart was
performed or authorized. No prepared script is described as executed publication.
Readiness for Owner acceptance remains **no**. Resume existing producer chats by
their canonical IDs/comments; do not create replacement tasks or reopen Task09.
All runtime evidence, captured logs, databases, transcripts and generated checks
are ignored under `.codex-tmp/task10c/`, with `evidence-manifest.json` inventory.
