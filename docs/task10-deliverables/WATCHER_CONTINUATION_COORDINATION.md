# Watcher launch continuation — common handoff instructions

Prepared for Owner issuance, 2026-10-19, after reading current protected records
and component handoffs. This supplements the existing assignments; it creates
no new scope, producer records, chat dispatch or production authorization.

## What actually needs resuming

| Team / record | Current evidence | Next deliverable |
| --- | --- | --- |
| Watcher / TREK-18 | CMT-242 intake was followed by CMT-245 pointing to delivered Pipeline APIs. Watcher handoff's missing-contract statement is stale. | Consume early contract, confirm callables, implement diagnostics/control and deliver source/reference. |
| Pipeline / TREK-9 | CMT-243 agrees key interfaces; CMT-244 delivers foundation r2; CMT-247 records outstanding integration. | Complete application wiring and owning lifetime repairs, receive Watcher source, build integrated wheel. |
| L&D / TREK-10,11,16 — later stage | Owner confirms startup assignment has not been started. CMT-241/246 are coordination requests, not issuance. | After Pipeline/Watcher deliver the runtime stage, issue saved startup assignment and reuse these owning records. |

Prompts: [Watcher](WATCHER_RESUME_IMPLEMENTATION_20261019.md),
[Pipeline](PIPELINE_RESUME_INTEGRATION_20261019.md),
[Launch & Distribution](LD_RESUME_STARTUP_20261019.md).
**Sequencing correction following Owner clarification:** resume only Watcher and
Pipeline now. L&D's startup prompt is saved for the following stage; it has not
been issued. The earlier instruction to issue all three now was Advisory's error.
New chats resume the same real records.

The handover point is Watcher source/control/diagnostics delivered and technically
received by Pipeline, plus an authenticated integrated wheel, explicit launch
instructions and truthful component verification. Pipeline owns the explicit
diagnostic launch/composition contract in this stage; it must not delegate that
entire obligation to an unstarted L&D task. If an observation is inaccessible,
name the precise limitation and bounded observation needed, not a general team wait.
L&D later implements scheduled sign-in, recovery and bundle acceptance. Its later
receipt/final launch checks do not have to close before this handover can happen;
tracker records may remain open for those specifically named downstream obligations.

The foundation wheel is
`.codex-tmp/pipeline-watcher-20261019/application-r2/ck3chronicle-0.0.3-py3-none-any.whl`,
SHA-256 `eb7e1cc70ec73c6f5fa9fa9d92ebd99b749f22566645a585f1bf7395655af665`.
This is a recorded intermediate delivery, not a final bundle or live installation.
Refresh subsequent deliveries and authenticate what you consume.

## Required intake and tracker route

Read root AGENTS.md, current PROJECT_PLAN/PROJECT_STATUS/CURRENT_HANDOFF,
team-governance/README.md, [common execution instructions](WORKING_AGREEMENT.md),
[helper syntax/recovery](../TREKKER_CLI_PILOT_HANDOFF.md) and
[launch plan](../WATCHER_LAUNCH_READINESS_PLAN.md). Use only:

```powershell
$pilotNode = 'C:\Program Files\nodejs\node.exe'
$pilot = 'C:\Users\nateb\Documents\ck3chronicle\tools\work_state\pilot.mjs'
# Run the appropriate team-state for your assignment:
& $pilotNode $pilot team-state watcher
# Alternatives: team-state pipeline / team-state launch-distribution
& $pilotNode $pilot task-list
& $pilotNode $pilot task-show TREK-9
& $pilotNode $pilot task-show TREK-18
& $pilotNode $pilot task-show TREK-10
& $pilotNode $pilot task-show TREK-11
& $pilotNode $pilot task-show TREK-16
& $pilotNode $pilot task-show TREK-17
```

Canonical store:
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\tooling\work-state`.
Run serially. Read later comments, actual dependencies and linked artifacts before
declaring inputs absent. No raw CLI/SQL, second store, wrapper or helper repair.
For mutations, use UTF-8 JSON request files in ignored local storage and the
documented helper operations. Stop/reconcile incomplete writes; never replay them.

## Consume and deliver without a circular wait

1. On issuance, record your continuation on your existing record, update its short
   current description and set in_progress where necessary. Preserve old receipts.
2. Post exact interface agreement or a concrete incompatible requirement on TREK-9
   promptly. “Another team should look at this” is insufficient: name the surface,
   required behavior, producer, evidence and the part of your work it blocks.
3. Pipeline is sole editor of the canonical runtime table and CLI registrations;
   Watcher owns `cmd_watch` and its component modules; L&D owns Windows launch and
   packaging source. Coordinate shared files before edits; no cross-team overwrite.
4. Watcher implements agreed APIs while Pipeline resolves explicit launch/composition,
   wiring and owning repairs. Establish ordinary component lifetime evidence within
   existing authority; do not assume future Scheduler behavior. L&D's later task
   consumes this delivery and proves scheduled-route lifetime. Neither team's
   current component implementation waits for L&D agreement or registration. Do
   not create reverse completion dependencies or claim missing lifetime proof passed.
5. Each producer delivers on its own record with exact revision/source/artifact,
   verification, limits and next consumer action. Consumers retrieve and record
   their actual use on that producer record. Refresh again before integration.

**Corrected receiver convention:** the helper accepts one `receiver:` tag only.
Keep TREK-9's `receiver:launch-distribution` and TREK-18's `receiver:pipeline`.
Additional consumers use ordinary `comment` with named receiver, revision,
received/changes disposition, evidence, limits and next action. Watcher's early
TREK-9 receipt is such a comment. L&D's TREK-18 receipt is such a comment.
Tagged consumers use `receipt` for an outstanding delivery; if the exact receipt
already exists, reference it rather than replay it. A newly delivered revision
needs its own producer delivery and actual receipt. No second tag, dummy delivery
or handoff-tag toggling just to record another consumer.

Track these distinct obligations in comments/checkpoints: Watcher consumption of
Pipeline APIs; Pipeline receipt of Watcher source; L&D receipt of Pipeline wheel;
L&D receipt of Watcher installed usage/reference; TREK-16 receipt of bundle/manual.
A received early API does not close the final-wheel obligation. Producer defects
remain with their owners; receiver-only environmental checks remain TREK-16.

Before stopping for an input, refresh that producer's latest record and handoff.
Complete independent authorized work first. If still blocked, record the exact
missing observation/API/artifact and the specific next actor/action. Trekker does
not wake idle chats: give the Owner one actionable “Resume TEAM / TREK-ID, see
CMT-ID” using the real new comment, rather than asking them to relay technical
evidence. Do not dispatch another chat or wait indefinitely for an automatic reply.

## Boundaries and final convergence

Use the isolated source/build/normal-verification authority in the owning prompt.
L&D's saved prompt allows distinctly named isolated test task registration only
when later issued to L&D; it is not authority for current teams to register tasks.
Production runtime, configuration and
retained releases remain untouched. No force termination, synthetic fault/hang
exercises, reingestion, retention changes, new dependency downloads or Git/publication
are added here. Any required controlled failure check needs a bounded separate
proposal and explicit authority. Respect actual environment permissions.

TREK-17's latest CMT-237/238 still leaves CK3 1.20 semantic disposition open.
This prevents final combined launch acceptance, not runtime implementation,
intermediate wheels or startup verification with the currently approved model.
Do not select experimental models or turn the broader Learner design discussion
into a new startup prerequisite. Final acceptance remains before production launch.

End with: completed work; actual delivered/received revisions and comment IDs;
remaining owned work; precise external dependency if any; next actor/action.
Do not call a suggestion to another team your own completed implementation.
