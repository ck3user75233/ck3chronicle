# Action 4c continuation — review callers and settle runtime shipping

Owner: **Launch & Distribution, TREK-10**. Receiver: **Advisory, TREK-21**,
through the existing Action 4e receiving assignment. Prepared for Owner issuance.

Complete the technical dependency review of the **154 unresolved original runtime
members in U1–U9**. Trace incoming calls/imports to supported application, setup,
runtime and Learner entrypoints; inspect the conditions under which those calls
execute. Deliver evidence-backed keep/exclude decisions for the shipping plan.
The Owner is not being asked to choose arbitrary optional Python capabilities.

**Latest delivered input:** TREK-10 **CMT-511/512** and the
[L&D continuation handoff](../task10/LD_ALPHA_ACTION4C_CONTINUATION_20261115.md)
arrived during this prompt correction. It reports 48 keep, two exclusions and
104 unresolved; Advisory receipt is pending. Reuse its actual evidence and valid
decisions rather than rerun inventory. The original 154 remain the reconciliation
boundary. Review the 104 remaining cases and re-examine keep rationales based
only on retained source-family membership, especially U4 and rlcompleter. Do not
automatically accept those rationales as supported execution, or undo them without
caller evidence. Its proposed Owner feature choices and blanket 104-blocker claim
are superseded by this technical caller-review task.

## Startup and exact inputs

Read root `AGENTS.md`, current plan/status/handoff and the source baseline.
Preserve `codex/alpha-cleanup`; Pipeline remains sole Git executor. Refresh
`team-state launch-distribution` and TREK-10/21/9/16 through the absolute protected
pilot. Read later comments alongside the original deliveries and receipts.

Use the existing evidence under
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\`:

- `advisory-action4e-20261115/unresolved-decisions.json`: exact 154-member review
  set, grouped U1–U9; `consolidated-inventory.json` and `change-ledger.json` retain
  original member identities and prior decisions.
- `ld-action4c-20261115/dependency-evidence.json`, `groups.json`,
  `retained-to-unresolved-imports.json`, `member-dispositions.json`, `summary.md`:
  CMT-500's actual callers, static witnesses, native evidence and limits.
- `ld-action4c-continuation-20261115/member-decisions.json`, `decision-delta.json`,
  `dependency-evidence.json`, `nested-pip-imports.json`, `dependency-clusters.json`,
  `source-snippets.json` and `fetcher-exclusion-evidence.json`: CMT-512's later
  technical evidence, including BOOTSTRAP-51 and the two fetcher exclusions.
- `alpha-cleanup/action1-20261115/routes.json`, `static-edges.json`,
  `site-resolutions.json`, `unresolved.json`, `processes.json`, `native-imports.json`
  and `powershell-sites.json`: reuse the delivered map and genuine observations.
- `pipeline-action4d-20261115/payload-allowlist.json`, `application-inventory.json`
  and [4d handoff](../task10/PIPELINE_ALPHA_ACTION4D_HANDOFF_20261115.md): use the
  settled application composition, including current Learner authoring and setup.
- [Current cleanup plan](../task10/ALPHA_CLEANUP_PLAN_20261113.md) and
  [4e correction and receiving handoff](../task10/ALPHA_DECISION_RECEIVING_4E_20261115.md).

The 154 are a pending review set, **not 154 established dependencies or proven
build blockers**. Some have incoming import paths; others lack an established
connection to a supported route. Earlier blanket blocker/support-choice wording
is superseded by this caller-review instruction. Existing member dispositions
remain unchanged until the review supplies evidence.

## Required review

1. Start from supported shipping entrypoints and the exact selected application,
   Learner and runtime inputs. Follow transitive library imports and subprocess
   entrypoints, not just direct repository imports. Build/development-only roots
   are not runtime roots unless a supported installed authoring operation uses them.
2. For each meaningful group, identify incoming edges from outside the group and
   trace them back toward those entrypoints. Inspect the actual caller source and
   its conditions: top-level import, called function, self-test, interactive hook,
   lazy attribute, platform branch or optional feature. A module-level graph edge
   alone does not establish that its caller executes in a supported workflow.
3. Use whole-group reasoning where valid; split a group when its members have
   different applicable callers. Cyclic internal calls do not justify shipping an
   otherwise unreachable group. Review external incoming paths before excluding it.
4. Resolve relevant computed targets from their concrete configuration, manifests,
   dispatcher registrations, subprocess command construction or native loading
   sites. If a target remains unknown, identify its exact file/line/expression,
   supported triggering route and affected members. A generic possibility of
   dynamic loading is not a blocker. Reuse existing runtime evidence; extend genuine
   checks only for a material gap. A missed trace alone does not establish exclusion.
5. Keep required dependencies of supported workflows. Exclude groups whose callers
   are confined to unsupported test/development/interactive/platform paths or an
   otherwise disconnected group, after relevant dynamic/native edges are accounted
   for. Do not add new optional product capabilities to justify bundled files.
6. Escalate only concrete remaining ambiguity: a supported route, unresolved
   dependency/condition, plausible effect and precise next check or genuine Owner
   scope decision. Routine caller interpretation and shipping decisions belong to
   L&D; do not return the same unexplained 154-member uncertainty list.

Concrete starting points from the actual original runtime bytes:

- The recorded `difflib -> doctest` edge at `Lib/difflib.py:2052` is inside `_test()`,
  invoked by that module's `__main__` guard. Inspect other incoming paths before
  deciding the entire unittest/asyncio group.
- `Lib/unittest/__init__.py:80–83` loads `async_case` through the lazy
  `IsolatedAsyncioTestCase` attribute. Importing unittest alone does not prove that
  edge executes.
- `Lib/site.py:450–465` places the rlcompleter import in an interactive readline
  hook with an ImportError handler. Determine applicability to shipped entrypoints.
- Setup uses `launcher.py -> Setup.ps1` with Windows Forms and its Python backend.
  Tkinter/MSI names alone do not connect those groups to the setup wizard. Trace
  any other supported callers rather than infer a requirement from the filename.

These observations narrow specific edges; they do not pre-decide all 154 members.

## Delivery and boundaries

Preserve CMT-500 and the original 4e files. Write a new version under ignored
`.ck3chronicle/wip/`, outside `.codex-tmp`, and record its absolute path on TREK-10.
Deliver:

- Exact member/hash dispositions covering all 154 once, with group splits explicit.
- A caller-review table: supported root, incoming chain, caller file/line, execution
  condition, whether it applies, decision and evidence. For a disconnected group,
  record the reviewed incoming set and relevant dynamic/native resolution.
- The updated outer plan and separate ledger delta. Carry the earlier 121 CMT-464
  exclusions and 82 Action 4c exclusions separately; preserve immutable originals.
- A residual list containing only specific unresolved dependencies or genuine
  scope conflicts, each with responsible owner, affected build/workflow, effect and
  exact next action. Distinguish pending review from established build blockers.

Show correspondence to both the original 154 and CMT-512's decisions. In particular,
establish whether a supported workflow invokes venv/pip before treating nested-pip
imports as shipping requirements. Keep useful inspected edges/guards and exclusion
evidence; the continuation delivery is an input to this review, not a new baseline
accepted by Advisory in advance.

Action 6b needs the resulting reconciled shipping selection and its ordinary
Action 5/6a inputs. It must not silently bypass a concrete unresolved prerequisite;
absence of a purpose for an unrelated Python feature does not create one. Owner
disposition is needed only for a real scope conflict or unresolved material risk,
not routine evidence-backed exclusion. Advisory receives the delta under 4e
without adding an approval authority.

No source/archive deletion, build, new runtime download, activation or deferred
temp cleanup is commissioned here. Action 5 and 6a/6b keep their existing ownership;
TREK-16/6c retains actual final-ZIP extraction/copy and Windows observations.
