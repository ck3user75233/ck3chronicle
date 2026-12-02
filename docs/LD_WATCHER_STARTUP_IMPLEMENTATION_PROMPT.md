# Launch & Distribution — reliable Windows sign-in startup before launch

> Current continuation: [7 November TREK-10/11/16 deliverables](TASK10_LAUNCH_COMPLETION_20261107.md#launch--distribution-continuation--trek-101116).
> C13-r3 is delivered intermediate history. Receive the final model/capture/reporting
> combination, wire Pipeline's setup mode and complete real installed startup acceptance.

Prepared for Owner issuance, 2026-10-19. **Owner: Launch & Distribution.**
Resume TREK-10 for startup/bundle, TREK-11 for manual changes and TREK-16 for final
acceptance. Follow [the launch plan and Trekker handoffs](WATCHER_LAUNCH_READINESS_PLAN.md).
This is the scoped implementation assignment that the
[startup assessment](WATCHER_WINDOWS_STARTUP_ASSESSMENT.md) previously lacked.
The Owner now requires this work before launch; no earlier production cutover gate.

Read root instructions, current plan/status/handoff, governance, Task 10 common
instructions and current receiving/distribution/manual handoffs. Refresh all
named records and latest comments through the protected helper. Read the issued
[Watcher](WATCHER_DIAGNOSTICS_NEXT_RC_PROMPT.md) and
[Pipeline](PIPELINE_WATCHER_LAUNCH_PROMPT.md) scopes. On issuance, implement owning
packaging/setup/task/manual source and verify in an explicitly isolated test
installation. Isolated test task registration/removal must target only that test
installation, use distinguishable names and preserve its evidence. No production
registration, service restart, adoption, Git/publication or global policy change.

## Implement the user route

The [25 November Owner decision](task10/STARTUP_REQUIREMENTS_20261125.md)
governs items 1 and 5. Setup applies the login preference and offers launch now
or finish without launching. Subsequent operational controls use the CLI.

1. Provide an explicit setup choice and subsequent control for startup when the
   configured user signs in. Use a discoverable per-user scheduled task, normal
   privileges, interactive user identity and exact installed executable/config.
   Do not require stored credentials, SYSTEM, a service or pre-sign-in operation.
   Report actual policy denial rather than hiding it through elevation or fallback.
2. Keep the action active for the actual runtime lifetime and preserve its result.
   Coordinate Pipeline's handler/observer independence before freezing the action.
   A detached child plus successful wrapper exit is insufficient. Console-free
   launch requires working diagnostic output and status/stop controls first.
3. Set and verify task duration unlimited (`ExecutionTimeLimit=PT0S`), allow battery
   start/continued operation, no idle/network prerequisites, duplicate task policy
   IgnoreNew, plus application lease protection. These are scheduled-route choices,
   not diagnoses of the October 13 outage. Check APIs against the shipped Windows
   environment and assessment's official references; preserve actual task settings.
4. Choose and document bounded retry count/delay, exhaustion visibility and handling
   of invalid configuration/access denial. Consume Pipeline exit outcomes. An
   intentional stop cancels/suppresses pending recovery and stays stopped until
   explicit start or documented next sign-in. No competing observer restart loop.
   Do not claim hung-process recovery: diagnostics collects evidence of stalled
   progress; automatic termination/restart of hangs is outside this scope.
5. Provide distinct start-now, graceful stop-now, enable/disable future sign-in and
   status controls. Describe their effect on a currently running instance. Show
   registration, actual Watcher identity/progress, handler availability, last
   capture/ingestion and observer availability separately. Use Pipeline/Watcher
   interfaces; do not infer health from Scheduler's Running label alone.
6. Implement documented maintenance/upgrade/removal: inhibit retries, graceful
   Watcher stop, explicit shared-handler shutdown when full maintenance needs it,
   verify quiescence, switch exact installation, restore intended startup setting.
   Preserve user data. Moving the extracted folder requires an explicit supported
   update of registered targets and saved paths; prevent stale/duplicate tasks.
   Scheduler End is not the normal stop mechanism.
7. Preserve C12's extracted-folder app/settings/data/journal layout and Open Logs.
   Supply independent Windows-managed diagnostic lifetime using the delivered
   observer interface; prove it survives an ordinary target exit. Keep shared
   handler outside the Watcher's termination boundary as agreed with Pipeline.

Initial task/UI planning can overlap component implementation. Integrate only
delivered interfaces, return owning defects to the producer, and record their
technical receipt. Do not patch installed application files as the product repair.

## Bundle, manual and acceptance

Deliver a newly identified reproducible ZIP from distribution source/recipe and
Pipeline's authenticated fresh wheel. Keep prior archives unchanged. Include the
full revised manual, setup/sign-in/control/maintenance journeys, diagnostic file
locations, recovery policy and session/sleep boundaries in user-facing language.
Keep internal pending-acceptance comments in handoffs. Retain existing working
Python/ripgrep and notices; no upstream download/reverification gate is authorized.

Use the launch plan's final acceptance checklist on TREK-16. Exercise the installed
sign-in route in an ordinary user session, closing the initiating console/developer
application, and genuine CK3 lifecycle capture/processing. Verify normal controls,
actual child lifetime, task settings and independent diagnostic evidence. Record
sleep/resume, battery/sign-out and recovery cases as observed or unperformed.
Configuration and code review alone do not establish recovery after a real failure.
Controlled faults require separately scoped authority; present the smallest
disposable verification plan if needed. Do not stop production for acceptance.

Preflight session/access constraints early. If sign-in, external placement or a
clean environment is unavailable, complete the build and other checks, then give
one exact bounded procedure and expected evidence for the missing observation.
Owner execution is a fallback for that specific unavailable access, not the default.

The final bundle must also consume the reviewed CK3 1.20 delivery through Pipeline;
TREK-17 remains a parallel prerequisite, not permission to select an experimental
model. Preserve C11/C12 receiving, resolve outstanding applicable setup/log-folder,
shutdown and clean-machine evidence against the final candidate. Do not demand an
obsolete C12-only rerun when the final candidate can establish the changed journey.

Deliver source/build recipe, exact ZIP/manual hashes, task definitions/settings,
installed identity/lifetime evidence, verification matrix and activation/rollback
instructions. Record delivery on TREK-10/11, receipts on producer records and final
receiving on TREK-16. Name any remaining repair or missing observation and next
actor. Owner acceptance and actual production activation remain separate.
