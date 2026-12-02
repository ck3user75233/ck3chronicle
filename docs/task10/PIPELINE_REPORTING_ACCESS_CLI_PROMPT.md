# Pipeline assignment — r10 reporting-access hotfix

Advisory revision for Owner issuance, 30 November 2026. Pipeline leads on
TREK-9. Reporting owns its command consumers on TREK-20. Launch & Distribution
owns the Windows ZIP and manual on TREK-10/11 and installed acceptance on TREK-16.

Base the Windows ZIP on r10 and retain its selected v74 model. Use **r10.01** for
the reporting-access fix and its setup, first-report and troubleshooting instructions.
Make ordinary local reporting work from the agent's Windows session. Prefer an
installation where the agent can run report-single and report-window immediately
after Setup, including when the handler starts at Windows login. Treat Windows
pipe access as an installation detail. The owner should not have to administer
a list of readers or run reports on the agent's behalf.

Choose the simplest supported route, in this order:

1. Configure the local read-only reporting endpoint by default. Account for
   the actual Windows token used by a local agent. Cover fresh settings and
   settings that already exist when reporting access is configured.
2. If Windows or the sandbox prevents that, integrate setup of the endpoint
   into the wizard or provide an idempotent CLI the agent can run itself.
3. If a step genuinely needs the handler owner's token, ship a one-time
   PowerShell helper or CLI. The agent should identify what is missing and
   give the owner one exact command. Discover or accept the correct local
   identity, preserve existing settings and history, and explain any brief
   worker interruption. Persist the result across handler restarts and Windows logins.

Reuse the existing read-only reporting endpoint. Both report commands already
default to it. An empty `handler.reporting_client_sids` currently leaves that
endpoint unavailable. Preserve owner-only control, existing authorized readers,
and the reporting operation allowlist. Bind any grant to the intended local
agent identity on this machine. A SID copied from another machine or inferred
from its last digits cannot identify that agent. Preserve existing owner report
invocations and stored history when configuring reporting access.

Reporting verifies the normal single/window invocations and their diagnostics.
Distinguish an unavailable endpoint or pipe denial from an unwritable report
destination. L&D updates the first-report example in `START-HERE.txt`, which
currently explicitly selects owner control, and the matching installed guides.

The r4e laptop agent read stored Run `20261119-GE8HGO` through the reporting
pipe. On r10, Nathan's owner-shell transcript shows a successful control-route
report for stored Run `20261129-3AFLMM`. The workstation agent reported
WinError 5 and no configured reader list. Its exact failed invocation, token
and endpoint were not captured. Record these from the agent's own session
when diagnosing a failure. Both installations used external handler hosting.
The r10 enabled-login observation passed for the reported test.
See the [workstation evidence](LD_ALPHA_ACCEPTANCE_6C_20261116.md),
[Pipeline interface diagnosis](PIPELINE_B03_ACCESS_DIAGNOSIS_20261119.md)
and [Reporting command trace](REPORTING_B03_ROUTE_20261119.md).

Acceptance: from an actual separate agent session, generate single and window
reports for a genuine stored Run using the documented normal invocation. Check
fresh Setup from the hotfix ZIP and configuration of reporting access with previously saved settings, then repeat after a normal
Windows login without repeating enrollment. Verify Run IDs, report artifacts
and continued managed-worker operation. Deliver the wheel, SHA-256, any
packaging dependencies and tested instructions. Record outstanding Windows
observations separately. Pipeline delivers the wheel and its installation
interface to L&D. L&D builds a separately identified hotfix ZIP and supplies its
filename, SHA-256, extracted Verify result and exact workstation steps. If
Run `20261129-3AFLMM` is available in the configured history, use it. From the
agent's own session record the actual command, endpoint, exit status, selected
Run IDs and readable output files for both reports. Use a real stored Run for
fresh-install verification. Preserve the r9 Setup matrix and r10 enabled-login
evidence within their original scope. Track the remaining disabled-login
observation separately on TREK-16.
