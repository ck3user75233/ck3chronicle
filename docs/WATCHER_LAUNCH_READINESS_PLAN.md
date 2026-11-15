# Watcher reliability before launch — implementation and handoff plan

> Current launch scope, 2026-11-07: [team deliverables and sequence](TASK10_LAUNCH_COMPLETION_20261107.md)
> supersede conflicting capture/model continuation text. Early playset plus one
> exit capture replaces periodic snapshots for the next candidate. TREK-17 remains
> required; startup/diagnostics/stop acceptance below remains applicable. L&D has
> already delivered intermediate C13-r3; earlier unissued-work statements are history.

Owner direction, 2026-10-19. Reliable Watcher sign-in startup and continued
operation are required **before product launch and final Task 10 acceptance**.
This supersedes the October 13 proposal to finish production cutover first.
Deliver diagnostics and startup in one new integrated candidate; no intervening
production release is required. This planning update dispatches no chats and
makes no runtime or tracker changes. Each team begins its prompt on Owner issuance.

## Outcome and ownership

Continuation review, 2026-10-19: use the
[team continuation prompts and handoff instructions](task10-deliverables/WATCHER_CONTINUATION_COORDINATION.md).
Watcher is enrolled as **TREK-18**. Pipeline delivered early interface revision 1 /
foundation r2 on TREK-9 **CMT-244**, with reply CMT-243 and checkpoint CMT-247;
see [runtime handoff](task10/WATCHER_RUNTIME_HANDOFF.md). The older Watcher intake's
missing-contract statement is superseded. L&D's TREK-10 has coordination requests
CMT-241/246 but no recorded startup continuation in this review's refreshed records.
The protected helper rejects multiple `receiver:` tags before mutation; TREK-18
uses `receiver:pipeline` for the immediate consumer and names L&D's separate
receipt explicitly in its description/comments. Both receipts remain required;
L&D must retrieve TREK-18 directly. No helper change or sibling dispatch is implied.

The configured user can enable startup at Windows sign-in, close the initiating
console/development application, inspect actual health, and stop observation
predictably. Unexpected exits leave evidence and receive bounded recovery;
intentional stops remain stopped. Operation is within the signed-in user session;
sleep, sign-out and power loss must have truthful documented boundaries.

| Work | Accountable team / prompt | Delivery and receiver |
| --- | --- | --- |
| Diagnostics and graceful Watcher stop | Watcher — [implementation prompt](WATCHER_DIAGNOSTICS_NEXT_RC_PROMPT.md) | Observer, Watcher fault/progress/stop implementation and technical reference; Pipeline receives source/interfaces, L&D receives installed usage. Continue TREK-18. |
| Shared runtime and application | Pipeline — [implementation prompt](PIPELINE_WATCHER_LAUNCH_PROMPT.md) | Handler lifetime, shared logging, application control/configuration and fresh authenticated wheel. Resume TREK-9; Watcher receives early interfaces, L&D receives wheel. |
| Windows startup, distribution and manual | Launch & Distribution — [implementation prompt](LD_WATCHER_STARTUP_IMPLEMENTATION_PROMPT.md) | Per-user scheduled launch, controls and bounded recovery; new ZIP/manual. Resume TREK-10 and affected TREK-11 work. |
| Integrated installed acceptance | Launch & Distribution — TREK-16, [10C](task10-deliverables/10C_ACCEPTANCE.md) | Receives exact final wheel/ZIP/manual and demonstrates user journeys and process lifetime. Component defects return to their owners. |
| CK3 1.20 refresh, parallel dependency | Learner — existing TREK-17 | Reviewed immutable release to Pipeline, then same final bundle. Its semantic review is independent of startup engineering. |

Pipeline owns runtime composition, including the supported independent launch
boundary; Watcher owns the diagnostic observer implementation and target progress
semantics. L&D owns Windows task definitions and registration. The observer records
evidence; L&D's scheduled route owns bounded recovery. There must be only one
recovery authority. This does not restore the deleted CK3 logging-observer design.

## Sequence

Owner clarification: L&D startup has not been started. The Advisory continuation
instruction to issue all three teams now was incorrect. Current implementation
is Pipeline plus Watcher; L&D follows their runtime delivery. Downstream receipt
can remain pending without making that handover depend on closing every record.

1. Resume Watcher and Pipeline. They agree interfaces together. Pipeline maintains one interface table
   in `docs/task10/WATCHER_RUNTIME_HANDOFF.md`: commands/APIs, ownership, identity,
   paths, status/exit/stop semantics, observer launch and handler lifetime.
   Watcher records concrete consumption/comments on TREK-9; L&D receives later.
2. Pipeline delivers usable runtime/logging/control foundations; Watcher implements
   diagnostics and graceful stop against them. Prove diagnostic independence via
   an explicit installed launch before relying on sign-in registration. Pipeline
   owns that explicit composition contract; no L&D agreement is needed to begin
   component implementation. Record precise inaccessible observations if any.
3. Pipeline receives Watcher source/reference and builds a fresh identified wheel.
   Then issue L&D's saved startup assignment: it consumes that wheel and
   implements/verifies scheduled startup and controls.
   Return actual composition defects to Pipeline and lifecycle defects to Watcher.
4. In parallel, Learner resolves TREK-17's semantic dispositions and delivers the
   intended reviewed immutable runtime release. Pipeline records technical receipt
   there. Runtime work may use the current pinned model while this is pending;
   it must not be described as the final CK3 1.20 launch artifact.
5. Converge on one final wheel, ZIP and manual with both changes. L&D receives
   affected installed behavior on TREK-16. Preserve useful earlier evidence with
   exact correspondence; test changed paths against the final artifact.
6. L&D presents readiness and any exact remaining evidence/decision to the Owner.
   Owner acceptance, authorized production activation and source/public publication
   are separate steps. Prepare a concrete activation/rollback procedure before
   requesting operational action. Advisory is not a required technical receipt gate.

## Trekker handoffs

Read using the protected helper and canonical store only:

```powershell
$pilotNode = 'C:\Program Files\nodejs\node.exe'
$pilot = 'C:\Users\nateb\Documents\ck3chronicle\tools\work_state\pilot.mjs'
& $pilotNode $pilot team-state pipeline # use your own team on startup
& $pilotNode $pilot task-list
& $pilotNode $pilot task-show TREK-9
& $pilotNode $pilot task-show TREK-10
& $pilotNode $pilot task-show TREK-11
& $pilotNode $pilot task-show TREK-16
& $pilotNode $pilot task-show TREK-17
```

Use [common instructions](task10-deliverables/WORKING_AGREEMENT.md) and the
[helper contract](TREKKER_CLI_PILOT_HANDOFF.md#protected-invocation-contract).
Reads and writes are serialized. Preserve comments, old receipts and unrelated
tags; stop/reconcile any incomplete write before retrying. Do not replay delivery.

| Moment / actor | Required tracker action |
| --- | --- |
| Watcher resumes | Continue TREK-18, retaining `team:watcher`, `producer:watcher`, `receiver:pipeline`. L&D's additional receipt is a named comment. No second receiver tag or duplicate record. TREK-12 remains completed documentation history. |
| Pipeline resumes | Continue TREK-9 in_progress, preserving earlier received deliveries and `receiver:launch-distribution`. Watcher's early API receipt is a named comment; do not add `receiver:watcher`. |
| L&D starts issued continuation | Resume TREK-10 for startup/bundle and TREK-11 for changed manual; keep TREK-16 as acceptance. Append current scope and links rather than erase prior receiving. |
| Dependency recording after IDs exist | Pipeline adds TREK-9 depends on actual Watcher ID and TREK-17 for the final combined wheel; L&D retains TREK-10 depends on TREK-9, and adds TREK-11 depends on Watcher ID for reference. TREK-16 retains existing producer dependencies and adds actual Watcher ID and TREK-17 for explicit final readiness. Use `dependency-add ID PREREQUISITE_ID`. |
| Early interfaces | Pipeline posts usable interface delivery/checkpoint on TREK-9; Watcher and L&D append named receipts/comments there. Final-wheel dependency does not prohibit this early work. Do not add the reverse Watcher-to-TREK-9 completion edge: that would create a cycle. |
| Watcher delivery | `delivery` on TREK-18: exact source hashes/patch, interface revision, handoff, observed checks, limits and next consumer. Pipeline records the tagged consumer `receipt`; L&D records a named receiving `comment` after consuming its portion. |
| Application delivery | Pipeline records Watcher receipt, then `delivery` on TREK-9 naming exact wheel SHA-256, source correspondence, retained pins and reference. L&D records its `receipt` on TREK-9. |
| Bundle/manual delivery | L&D records new exact ZIP/manual and internal delivery on TREK-10/11. TREK-16 records receiving comments on those same records and links final installed evidence. |
| Pause or defect | Checkpoint completed work, stopping point, next actor/action, evidence limits and artifact links. Consumer returns a precise defect to producer record; producer repairs and consumer re-receives. |

Correction to the original Advisory plan: the helper permits only one `receiver:`
tag. Do not repair tooling or replay a delivery to obtain a second consumer receipt.
Use named ordinary comments for additional consumers; use formal receipt for an
outstanding delivery to the tagged consumer. Preserve already committed receipts.
A single `handoff:received` tag cannot express multiple consumers or staged
deliveries. Name each delivered revision, receiver and satisfied requirement in
comments; close only after the required receipts and producer repairs are settled.
Receiver-only environmental checks stay on TREK-16. Refresh later comments before
integration; tags and stale descriptions alone are insufficient.

Trekker does not notify or wake idle chats. Teams retrieve the existing evidence
themselves. When a dormant assigned team must act, tell the Owner precisely
“Resume [team], [actual ID], see [actual comment]” with the blocking reason.
No technical evidence relay or extra Advisory approval is required.

## Final acceptance evidence

L&D owns a requirement-to-evidence table for the exact final installed candidate:

- Per-user sign-in starts the intended installed application and explicit config;
  no checkout/system-Python dependency. App/settings/data/journals retain C12 layout.
- Actual Watcher identity, advancing heartbeat/progress and independent observer
  survive closing the initiating console/development application. Record observation
  duration; configuration review is not a multi-day persistence test.
- Scheduler settings remove its default duration/battery/idle/network constraints
  as specified in the startup prompt. Lease and duplicate-start protection hold.
- Genuine CK3 start/exit yields protected capture and a traceable processing outcome.
  Capture, handler availability and ingestion health are reported separately.
- Graceful background stop, start-now, future-sign-in enable/disable, maintenance
  stop, upgrade and removal work as documented. Stopping Watcher does not terminate
  shared handler work; diagnostics record ordinary stop truthfully.
- Bounded delayed recovery, intentional-stop suppression and exhaustion visibility
  have explicit evidence/disposition. Controlled fault/hang/termination exercises
  need separately scoped authority; absent such evidence do not declare them passed.
- Fault output, bounded stack collection and optional dump procedure have honest
  observed/code-reviewed/unexercised classifications. Preserve bounded local storage.
- Receive the new manual against the final candidate, including setup/Open Logs.
  Preserve external C11 evidence; inspect its existing watch/logging journals for
  exit 255 before assigning a defect. If unavailable, state the historical limit
  and obtain new final-candidate stop evidence without rewriting the old outcome.
- Resolve the existing clean-machine requirement through actual evidence or explicit
  Owner disposition. A different folder on a developer host is insufficient.
- Final CK3 1.20 model/retained executable identities are reviewed and received;
  experimental models cannot silently replace the approved package.

If policy/access blocks a specific installed check, complete all independent work,
record the exact missing observation and provide one bounded runnable procedure.
Do not require the Owner to execute work an authorized agent session can perform.

## Evidence refreshed for this plan

Later continuation refresh on 2026-10-19 read TREK-9/10/18/17/16 and subsequent
comments through CMT-247, and the linked runtime/Watcher handoffs. Pipeline's
foundations are delivered; Watcher source and L&D managed lifetime remain to be
implemented/received. Earlier no-record/no-delivery observations below are dated
history. The continuation review changed prompts/this plan only, not tracker state.

Protected `team-state advisory`, full `task-list` and task-show TREK-9/12/16/17
were read on 2026-10-19, including later comments. There are 17 records and no
new startup/diagnostics implementation record. TREK-9 CMT-158 permits later owning
application continuation; TREK-12 CMT-168 closes the old documentation scope and
defers ingestion redesign. TREK-16 CMT-211 records C12/manual r5 local receiving,
with external GUI/log-folder, shutdown and clean-machine evidence outstanding.
Its old diagnostics deferral is superseded by the Owner's present direction.

TREK-17 CMT-237 records unapproved strict/relaxed trials, including identifier
regression and unresolved merged wording. CMT-238 (October 17) records a targeted
reconsideration design discussion, not a new release or activation. The earlier
v64 delivery remains history; refresh later dispositions before selecting a final
package. See [Learner handoff](LEARNER_CK3_1_20_INCREMENTAL_HANDOFF.md).

C12 remains the last locally received bundle in these records, not evidence of
the proposed startup behavior or production identity. This review did not inspect
live processes, execute product checks, register tasks or change tracker state.
