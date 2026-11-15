# Watcher — resume TREK-18 and deliver diagnostics/control

Owner continuation, prepared 2026-10-19. Resume **TREK-18** in this or a new chat.
Carry out the existing [diagnostics/graceful-stop assignment](../WATCHER_DIAGNOSTICS_NEXT_RC_PROMPT.md)
and [common continuation instructions](WATCHER_CONTINUATION_COORDINATION.md).
This prompt, when issued, directs implementation and receiving within that scope.
Do not create another record or reopen TREK-12/TREK-3.

## Inputs now available

Read TREK-9 **CMT-243, CMT-244, CMT-247** and TREK-18 **CMT-245**, plus later
comments. Open [Pipeline's runtime handoff](../task10/WATCHER_RUNTIME_HANDOFF.md)
and [reference](../task10/PIPELINE_RUNTIME_REFERENCE.md). Your
[intake handoff](../task10/WATCHER_DIAGNOSTICS_HANDOFF.md) and CMT-242 predate that
delivery: update its current summary while preserving the dated intake evidence.
Pipeline's early contract exists and was delivered; no need to re-request it.

## Do next

1. Consume/authenticate interface revision 1/foundation r2 or its actual successor.
   Record your named early receipt or specific defect on TREK-9 using `comment`
   under the common single-receiver convention. This does not receive the final wheel.
2. Confirm concrete signatures and result/identity/stop semantics for
   `watcher_control.status`, `watcher_control.stop`, `exit_observer.run` and observer
   status/graceful stop on TREK-9. Adopt the proposed names if suitable; supply an
   exact alternative only where necessary. Clarify config arguments and return
   schema so Pipeline can wire commands without guessing.
3. Implement agreed Watcher-owned lifecycle/progress/fault hooks, instance-bound
   graceful control and independent exit-observer logic. You have `cmd_watch`
   editing ownership under CMT-243; Pipeline owns other CLI registrations and
   runtime_logging.py. Consume delivered logging/identity APIs rather than duplicate
   them. Preserve capture semantics, lease protection and shared-handler lifetime.
4. Agree the explicit diagnostic launch/composition contract with Pipeline now;
   supply observer invocation, identity/status/stop and lifetime requirements.
   L&D's startup task has not been started and is not a prerequisite for your
   component implementation or Pipeline receipt. Scheduled sign-in integration
   follows this stage. Verify ordinary component lifetime through the supported
   explicit route; do not claim independence from unperformed observations.
5. Verify ordinary component behavior using authorized isolated evidence and the
   runtime logging checker. Keep fault/hang triggers unverified unless separately
   authorized. Deliver usable source/interfaces even if a named environmental
   acceptance case remains open; state that limit explicitly.

## Delivery and completion

Update `docs/task10/WATCHER_DIAGNOSTICS_HANDOFF.md` with exact source hashes/patch,
callables, diagnostic/status/stop examples, observed results and pending cases.
Record `delivery` on TREK-18. Pipeline records source/interface receipt there;
L&D records its separately named usage/reference receipt there. Read incoming
corrections and repair your component; do not stop at recommending Pipeline build it.

Pipeline builds the application wheel; L&D supplies the managed route and installed
acceptance. Continue independently while those inputs are pending, then refresh
and receive the actual combination. Close only when your assigned requirements,
producer repairs and required receipts are resolved; retain consumer-only final
bundle/environment work on its owning records.
