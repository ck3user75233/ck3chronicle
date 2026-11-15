# Runtime capability audit — 12 November 2026

**For the actual alpha shipping verdict and keep/exclude decisions, read
[Alpha shipping verdict](ALPHA_SHIPPING_VERDICT_20261112.md).** This file is
execution evidence, not the shipping disposition report.

## Natural session completed and received

The Owner's ordinary-Windows session is now verified end to end. CK3 was observed
starting at **21:22:33 Hong Kong**, early playset captured at **21:25:33**, and normal
exit observed at **21:34:43** on 12 November. Exactly one protected exit capture
`20261112T133443.287964Z-zYUuefhH` became Run **20261112-H6JPSZ**. Its report contains
2,776 aggregated records / 26,795 eligible occurrences; 265 no-match occurrences
remain durable review evidence, not silently dropped or declared model success.

Capture error-log hash matches the stored Run, its stored capture facts exactly
match metadata, and the early debug-source hash verifies. Report ZIP integrity
passes. Finish completed all stages with exit 0; graceful maintenance completed
and all three owned audit tasks were removed with zero instances. Eleven recorded
observer/handler/watcher-labelled process profiles exited 0, including child
processes. This is instrumented r2 with the corrected source Scheduler helper,
not acceptance of an untouched repaired shipping artifact.

Evidence: `.codex-tmp/runtime-audit-20261112/natural-lifecycle-result.json`,
`20261112-213505-937-Finish-summary.json`, `live-profiles/`, and
`natural-report-20261112-213626/{report.html,report.json,stored-records.json,reports.zip}`.
The regenerated inventory now has **120 total process profiles**, **87 repository
files with function/code entry**, **7 module-only**, **119 unobserved**. Earlier
pending-session notes and 55-process counts below are dated intermediate evidence.
Remaining work is owner disposition of the residual helper pool and unmeasured
capabilities; natural-session execution is no longer pending.

## Ordinary-Windows startup finding and repair

Later Owner Finish output (12 November, 21:17 Hong Kong) is saved locally in
`20261112-211727-092-natural-status.txt` and
`20261112-211742-155-natural-wait.txt`. All three audit components are absent;
Scheduler tasks show zero instances and never-run results. Finish therefore
cannot query the external audit handler. The pasted successful restart message
references a different pipeline-snapshots runtime and does not establish audit
startup or lifecycle coverage. `latest-observation-summary.json` captures this
finding. ResumeStart remains required before a measured CK3 launch.

Owner preference: scripts should save reports in the working space rather than
requiring pasted console output. The tracing helper now saves a timestamped
stage-summary JSON (including preflight failures) and per-command output files,
printing short results and their paths. PowerShell syntax checked; no runtime
start was attempted by this reporting-only change.

Owner ran PrepareAndStart on 12 November. Setup created the isolated database and
all three tasks registered. Start failed before any task launch: Scheduler stored
RegistrationInfo.URI as `\CK3Chronicle-<key>-<component>`, while the helper expected
the supplied `urn:ck3chronicle:<key>:<component>`. The three saved real task XMLs
confirm normalized URIs, unchanged descriptions/actions, zero instances and no
run. Evidence: `20261112-134949-607-natural-register.txt`,
`20261112-134956-261-natural-start.txt`, and `scheduler-normalization-check.json`
under the runtime audit root.

L&D repaired source `packaging/windows/scheduler.ps1`: accept this URI normalization
only with the exact saved description, one executable action, executable path,
arguments and working directory; retain the current-account SID check. The audit
adapter now selects that corrected helper while keeping retained bundle bytes
unchanged. The real XML comparison, PowerShell syntax checks and logging ownership
check pass. Actual corrected Scheduler start remains unobserved. Resume existing
registration with `Trace-Natural-Session.ps1 -Stage ResumeStart`; do not register
again. This repair must enter the next shipped package.

**Residual helper review remains in progress; the real natural lifecycle is now
verified as recorded above.** CK3 target is **1.20**, confirmed by the
Owner; the earlier typo is corrected in the source guide and START-HERE.

## Evidence standard

The earlier static packaging inventory is not a determination of active code.
Imports overapproximate execution, filenames/comments do not determine use, and
source-byte equality proves identity only. The question now is which actual code
executes when performing supported capabilities on genuine inputs.

[Measured repository inventory](RUNTIME_FILE_INVENTORY_20261112.md) lists every
Python file under src/tools/packaging as function/code entry observed, module
execution only, or not observed in measured workflows. None of these categories
alone proves that a file should be deleted. Tests, archived distributions and
third-party libraries are outside that repository denominator, although raw
profiles retain calls into loaded artifacts and libraries.

Current offline measurement: **55 process profiles**, **82 repository files with
function/code entry**, **7 with module execution only**, and **124 not observed**
out of 213 Python files. This includes the measurement utility itself and retained
failed attempts; it is not a product coverage percentage. Every intercepted Python
child has a profile matched by PID or the Windows interpreter redirector's parent
PID (`child-profile-completeness.json`); native helpers are not Python profiles.

Raw evidence: `.codex-tmp/runtime-audit-20261112/`. `runtime-functions.json`
identifies exact file, function, source line, workflow, process, process exit and
profile evidence. `runtime-file-inventory.json` aggregates by source file.
`profiles/*.json` includes actual artifact filenames, recorded source hashes,
commands, child-process identities, cProfile function counts/caller relationships
and Python 3.12 all-thread entry observations. `.pstats` files support standard
Python profile analysis. Generated evidence stays outside Git.

## Measurement tools and limits

Coverage.py's workflow contexts and subprocess support are suitable for a later
line/branch coverage pass; VizTracer can provide function-call timelines. Neither
was installed. A task-local pip install was attempted and blocked by socket
permissions (WinError 10013); it did not change the application environment.

The executable measurement tool is
[`tools/environment/profile_workflow.py`](../../tools/environment/profile_workflow.py):
stdlib cProfile/pstats plus Python 3.12 sys.monitoring PY_START events. It wraps
Python subprocess dispatch while preserving the original isolation flags,
arguments, selected resources and output paths. Application/retained source is
unchanged. Instrumentation changes timing and process command lines; this is an
instrumented workflow observation, not uninstrumented performance benchmarking.

cProfile counts and caller edges cover the executing thread. sys.monitoring
adds first function-entry evidence across threads, including the database worker;
it does not supply complete per-thread caller graphs or execution counts. The
initial create/register/direct-learn profiles predate that addition and have only
cProfile evidence; their recorded thread-start lists are empty. No claim of line,
branch or native DLL coverage. Python workers not launched through intercepted
subprocess.Popen, shell/native workers and abrupt termination can leave gaps.
Child command/PID records permit checking that expected worker profiles exist.
Profiles flush at normal process exit, including graceful handler shutdown.

Official references: [Python profiling](https://docs.python.org/3.12/library/profile.html),
[execution monitoring](https://docs.python.org/3.12/library/sys.monitoring.html),
[Coverage.py contexts](https://coverage.readthedocs.io/en/7.12.0/contexts.html),
[Coverage.py subprocess measurement](https://coverage.readthedocs.io/en/7.14.1/subprocess.html).

## Genuine workflows measured

| Capability | Actual inputs and result | Evidence |
|---|---|---|
| Create/pin/register Learner | Current source recreated exactly v74 Learner `697b0a71c9f84e2a95ad65831354cbce84d1acb7335024b73b9ce02c5806239b`, manifest `eef3a57f551126f898c1952826149cfea263908fc62e1630840853d3ea6fa29c`; registered in isolated catalog | learner-create/register stdout, command JSON, profiles |
| Fresh learning | Complete authentic logs `20261108-MAKCNK` and `20261109-SW2ZC4`, checked against retained 80-input inventory; 8,676 messages, 128 templates, 8,182 full / 494 provisional / 0 unknown training outcomes | genuine-inputs.json, learner-learn stdout, learn-receipt.json, native bundle, parent/worker profiles |
| Incremental registry | Same complete logs copied unchanged into isolated protected input storage; sync as training, status and build completed | registry-sync/status/build stdout, isolated registry and parent/worker profiles |
| Candidate evaluation/review | Second genuine log evaluated: 5,489 full / 443 provisional / 0 unknown; visual-review generated | evaluation.json, visual-review.json and profiles |
| Export, pin and model registration | Exported local candidate `213dd9308159f70594bc8a65`, manifest `c1739d05e8ac7f1c73be1850d9a7c0ba3b230cc3bd71f66cfb4d0c54e224d91f`; registered and generated selection through public catalog CLI; runtime package evaluation completed | published.json, model-register/selection/evaluate stdout, model-evaluation.json, profiles |
| First/repeat setup | Public installed setup created isolated storage; repeat setup preserved copied real history | setup-first/repeat stdout and profiles |
| Ingestion and duplicate handling | Copied genuine `20261109T072027.750268Z-oixeQOtn` capture with its original metadata/playset; first ingest COMPLETED as `20261112-02R4C6`; repeat NOT_COMPLETED/exit 1 explicitly reports existing same Run | ingest-capture/deduplicate stdout, isolated database, parent/handler profiles |
| Stored reports | Exact r2 installed application; copied genuine three-Run database; single and window reports completed including collect/analyze/validate/render children; run counters reconcile 8,854 records, 110,406 eligible occurrences, four review emissions | report-single/window directories, profile process chains, report-data-preserved.json |
| Stored diagnostic query | Public report command with the frequent preset over genuine `20261110-QXFZGF`; JSON output completed and handler gracefully stopped | query-report.json, report-query/query-stop stdout and profiles |
| Handler health/stop | Actual dedicated handlers queried and gracefully stopped; source database and reporting copy hashes unchanged | handler-health/stop stdout and handler profiles |
| Windows assembly | Existing pinned r1 plan run through current outer builder into isolated audit output; reproduces ZIP SHA256 `e8f8610270454b3a50984c3f04412032ba6ac58758c9e89c0752174437971104` | assembly.stdout, assembly directory, windows-assembly profile |
| Application wheel assembly | Pipeline's actual setuptools setup/build/bdist_wheel invocation completed against an isolated copy of current sources and declared package data | wheel-setuptools-command/result JSON, stdout/stderr, wheels directory and profile |

Learning/evaluation here measures ordinary command paths with two whole genuine
logs. It is not the full 80-log build, an independent holdout/accuracy study, a
new production recommendation or activation. Candidate inputs overlap training.
The known-bad archive payload is preserved in assembly measurement; reproducing
it does not fix or approve that package.

Concrete observed Learner code includes records, parser v1.9, artifacts,
clustering, patterns, assignment, matching, selection evidence, template retirement,
release evaluation and publication. **research_matching.py actually executes**;
its name is not evidence of obsolescence. The ingestion trace includes handler
worker `_prepare`, `_run_database_worker`, ingestion `_ingest`/`_read_playset`,
contract/model/classifier work and repository operations. See function evidence
for exact lines rather than treating these prose examples as an exhaustive graph.

## Attempts and corrections retained

- First audit reporting configuration put runtime outside root_wip; setup and
  stop rejected it. Corrected the audit paths before successful execution.
- First new-database audit configuration incorrectly named a nonexistent database;
  setup refused to replace history. Corrected to the normal initialize-once
  route in a new empty audit root. The live procedure uses that corrected route.
- Direct learn and registry build succeeded, but the recorder tried parsing
  progress-prefixed stdout as pure JSON. Corrected the recorder; successful
  worker exits/receipts/artifacts were preserved, not rerun or relabelled failed.
- Duplicate ingestion is an expected nonzero public outcome, not a second Run.
- An attempted `python -m build` found no installed build entry point. The initial
  availability probe had found a repository namespace named build. The wheel
  measurement uses Pipeline's actual setuptools setup/bdist_wheel route instead.

## Remaining capabilities and helper pool

Natural CK3 start/early playset/exit capture and associated controls remain pending
the prepared real session. GUI clicks, actual sign-in, console closure, separate
reporting-account transport, independent accuracy studies, every specialized
review/comparison mode, maintenance/retention and recovery conditions have not all
been exercised. No synthetic histories, faults or fake process transitions were
introduced to fill those gaps.

The residual inventory is an **unobserved pool**, not a confirmed deprecated or
frequently-used utility pool. Owner teams must identify supported workflows still
missing, actual repeated helper invocations and confirmed retired behavior before
disposition. The two archived semantic-projection generators already have explicit
Task06B/BAN-004 retirement evidence; that does not generalize to similarly named
files. Never classify code as dangerous solely because it did not execute here.

Learner owns learning/model decisions and extends these measurements to its actual
team-standard build/comparison/release sequence. Reusable helpers should receive
a stable utility command only after usage is established; ephemeral or obsolete
helpers need evidence-backed removal proposals. [Updated Learner handoff](LEARNER_ALPHA_PAYLOAD_CLEANUP_PROMPT_20261112.md).
Pipeline owns wheel integration; L&D retains outer packaging and live receiving.
No removal or utility reorganization has occurred.

## Natural session procedure

Prepared `.codex-tmp/runtime-audit-20261112/Trace-Natural-Session.ps1` uses the
existing startup/Scheduler implementation with instrumented task arguments and a
separate `live-paths.toml`/`live-data` database. No production registration or
configuration changes. Sign-in triggers remain disabled. In ordinary non-elevated
PowerShell outside Codex, run `-Stage PrepareAndStart`, launch CK3 only after READY
and healthy components, allow early capture (at least three minutes), play/exit
normally, then run `-Stage Finish`. `Observe` records intermediate status.
Finish reports the new Run, gracefully stops the test workers and removes only
its owned audit tasks. A failure stops the procedure and retains evidence.
Scheduler access is not claimed from the restricted agent shell.
