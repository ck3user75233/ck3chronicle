# Revised Watcher application and ordinary-session switch — TREK-9

## Interrupted Owner attempt; corrected continuation — 28 October, 09:24 HKT

The Owner ran the original switch, reported an apparent indefinite wait and
interrupted it with Ctrl+C. Attempt `activation-20261028T011922724430Z` reached
the Watcher stop. Actual Watcher cleanup completed at 09:19:54.658 HKT and the
independent observer recorded the exact creation-bound process exit 0 at
09:19:56.637. No stop-result JSON was saved by the caller. Handler and observer
remain their original r4d instances; **Watcher is stopped and r4e is not active**.
Fresh public reporting reads match the three saved pre-switch Run records.

The traceback identifies Python's captured-output reader-thread wait. It does
not establish how long that particular stop call waited or why its result was
not returned. About 31 seconds elapsed before preflight/observations were saved.
The original helper provided no progress and did not catch KeyboardInterrupt;
its unsaved child stdout/stderr prevents a stronger root-cause claim. Original
helper, wrapper, marker and partial evidence are preserved under the evidence root.

The corrected helper prints each command and five-second wait updates, redirects
child output directly to retained files, and polls process completion to the
stated deadline (45 seconds for control commands; 60 for environment inspection).
It does not use captured-output reader threads or an unbounded cleanup wait.
Timeout/interruption retains the child identity/output without force termination;
the parent records KeyboardInterrupt. A new continuation validates the original
stop/exit evidence and the same live handler/observer, then skips the completed
Watcher stop. Original one-use marker is retained; continuation has its own marker.

With CK3 kept closed, run this **new** command in ordinary Owner PowerShell:

```powershell
& 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\Resume-Revised-Watcher.ps1'
```

The managed control-pipe denial still requires the ordinary Owner account. No
new approval is needed. Do not rerun the original Switch command. After success,
Pipeline uses the existing read-only `verify_live.py` receipt.

Verification: repaired file-output runner stopped actual isolated r4d Watcher,
handler and observer in 0.6 seconds each; all actual exits confirmed, Watcher and
observer cleanup acknowledged, handler served the genuine Run after Watcher exit,
database bytes unchanged. The verification recorder first encountered a real
observer startup observation with `worker=null`; its failure is retained. The
activation/restart readiness checks now wait through that state. The existing
three test workers were then stopped through the repaired runner; none remain.
No artificial hang/timeout/interrupt or production continuation was executed.
Candidate file authentication and helper/PowerShell syntax passed; application
wheel, installed payloads, configuration and model remain unchanged.

Exact evidence: `interruption-20261028/{reconciliation.json,control-check.json,
control-check-continuation.json,control-check/,activate-original.py}`. The original
08:57 readiness JSON was inadvertently refreshed by the read-only investigation;
its earlier summary remains in CMT-315/316, while the refreshed full observation
is preserved as `interruption-20261028/managed-observation.json`. Future readiness
observations use distinct timestamped files. No original activation evidence was
overwritten.

The preparation/delivery details below are historical where superseded above.

28 October 2026. Owner issued TREK-9 CMT-312 receiving/build/preparation.
Pipeline received TREK-19 CMT-310's simple beginning/end comparison edition.
The fresh **r4e** application is built and installed-verified. **Production is
still r4d; no switch was executed by this preparation.**

## Exact artifact and preserved baseline

- Wheel: `.codex-tmp/pipeline-snapshots-20261028/application/ck3chronicle-0.0.3-py3-none-any.whl`.
- SHA-256: `b40f96a0adc00370a5068b823c3fc257afd71a2397d98e3c8d7a35b021b8ad88`.
- Installation: `.ck3chronicle/installations/watcher-runtime-r4e-snapshots-20261028`.
- Rollback: unchanged `.ck3chronicle/installations/watcher-runtime-r4d-manual-playset-20261026`.
- Source: TREK-19 `.codex-tmp/in-session-preservation-20261028/simple-check/delivery/manifest.json`,
  SHA-256 `7b056d616000e7a7d0e3a120ff50693f38bd009bcc526df7140e2e6048a341d2`.

The existing bounded application build takes authenticated r4d payloads and
replaces only `harvester.py`, `watcher.py`, `cli.py`, then regenerates wheel RECORD.
All 632 wheel members match the private installation. Of 1,481 installed files,
1,477 are unchanged; the three source files and RECORD differ. Existing model
4ac4, parser/matcher/Learner resources, dependencies, r4c controls, r4d manual
paired ingestion/completion and reporting-access implementation remain intact.
Configuration bytes are identical: database, capture roots, retention and reporting
SID are preserved. This is a local application edition, not a final L&D bundle.

`preparation.json` in the evidence directory records every installed file hash.
The initial build assertion expected byte-identical `playset.py`; it found only
CRLF/LF differences. Text comparison confirmed identical content, and installed
r4d bytes were retained. That first assertion happened before artifact creation.
No product repair or extra extractor change was needed.

## Installed receiving evidence

Evidence root: `.codex-tmp/pipeline-snapshots-20261028/`.

| Evidence | Actual result |
| --- | --- |
| `genuine-d5e9f290/verification.json` | Genuine retained pair, three static snapshots, byte-identical assembled logs, first 128-member playset retained, same historical identity reopen and publication retry. A second genuine pair ingested through ordinary HandlerClient to disposable Run `20261028-2KEOQN`, 133 members, no warnings; duplicate rejected with same Run. |
| `manual-0525a30c/verification.json` | Fresh genuine paired manual ingestion to disposable Run `20261028-QBJ89B`, 133 members, exact pair bytes, no warnings, ordinary duplicate behavior preserved. |
| `installed-lifecycle.json` | Actual installed idle Watcher/handler/observer, advancing progress and observer binding; instance-bound Watcher/observer cleanup acknowledgement and exit 0; handler survived Watcher stop and returned a genuine stored Run; all three test workers exited 0; disposable database bytes unchanged. |
| `activation-readiness.json` | At 08:57 HKT CK3 absent, live r4d Watcher present/running with no observed CK3, accepted pending/scheduled zero, no fatal failure; 22 old retry-waiting inputs remain separate. Reporting endpoint present; production control inaccessible, WinError 5. |

Candidate authentication through its own installed interpreter passed for all
1,481 files and exact production configuration. Python helper/PowerShell syntax,
runtime logging ownership and Git whitespace checks passed. Checks used genuine
retained files and public APIs; no simulated game, injected wipe/failure, model
build, production write or manual backlog ingestion occurred.

Live 3/5-minute scheduling, a natural log wipe, new-session first playset and final
assembled Run remain unobserved. Static assembly and idle controls do not establish
those outcomes. L&D's final bundle/manual/sign-in work and TREK-17 semantic work
remain separate obligations.

## Ordinary Owner-session switch

Keep CK3 closed and let the current Watcher finish its final capture. In ordinary
Owner Windows PowerShell run:

```powershell
& 'C:\Users\nateb\Documents\ck3chronicle\.codex-tmp\Switch-Revised-Watcher.ps1'
```

This fresh command calls `pipeline-snapshots-20261028/activate.py`. It authenticates
the candidate and unchanged live configuration, checks the ordinary Owner account
and process lifetime, rejects a running game or active processing, and binds the
three existing workers by PID, creation identity and instance. It cooperatively
stops Watcher, handler and observer; confirms actual exits; preserves a quiescent
database/config backup; launches r4e handler, observer and Watcher independently;
compares genuine stored Run records before/after; checks advancing Watcher progress
and both observer bindings; then updates the ordinary Start-Watcher and ingest
launchers. The switch itself performs no manual ingest or playset completion.

Why Owner PowerShell: the fresh managed observation still receives WinError 5 on
the production control pipe. The managed process also cannot supply the existing
ordinary Windows launch lifetime. No further design approval is needed.

The helper keeps an exclusive one-use `activation-started.json` and per-attempt
evidence. If it fails after beginning, preserve that evidence and reconcile the
actual live workers before continuing; do not blindly rerun or force-kill them.
Preflight rejection before the marker changes no workers. Do not reuse the
completed `Activate-Manual-Playset-Fix.ps1` command.

After execution, Pipeline reads `activation-*/completed.json`, then uses the
installed r4e interpreter with `pipeline-snapshots-20261028/verify_live.py` for
fresh read-only managed reporting, identities and advancing progress. Clients
pinning r4d must select the accepted r4e interpreter/config for subsequent reads.
Observe a normal CK3 session before claiming live snapshot/Run acceptance.

Rollback retains r4d and uses the same cooperative stop/maintenance sequence
after CK3 closes, selecting r4d and restoring its saved ordinary launchers.
Preserve all snapshots, pending captures and Runs. No database restore, downgrade,
backfill or snapshot deletion is part of rollback. A partial switch requires
inspection of its saved evidence before preparing the exact continuation.
