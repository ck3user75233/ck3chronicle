# Action 4c — revised caller review and shipping selection

Launch & Distribution, TREK-10, 15 November 2026. This completes the Owner-issued
[revised caller-review assignment](../task10-deliverables/LD_ALPHA_CALLER_REVIEW_4C_CONTINUATION_20261115.md)
for the original **154 U1–U9 members**. Advisory receives the exact delta through
its existing Action 4e prompt. Earlier 4c, 4e and CMT-512 versions remain preserved.

Delivered on **TREK-10 CMT-519**, with checkpoint **CMT-518**. Advisory receipt is
pending; TREK-10 stays in progress for receiving and downstream distribution work.

**Exclude all 154 from shipping. No concrete unresolved dependency or Owner scope
choice remains in this review set.** These are technical caller decisions for the
selected application/runtime/Learner routes, not choices about optional Python
features. They do not authorize deleting source or original archives.

Relative to CMT-512, **48 keeps reverse to exclude**, **104 pending cases become
exclude**, and **two fetcher exclusions remain unchanged**. The earlier keep-by-family
reasoning did not establish supported execution. The blanket 104-member blocker
and Owner feature-choice proposal are superseded.

| Original-member accounting | Keep | Exclude | Unresolved | Total |
| --- | ---: | ---: | ---: | ---: |
| Outer plan after this review | 538 | 357 | 0 | 895 |
| Application, unchanged | 177 | 540 | 0 | 717 |
| Combined if received | **715** | **897** | **0** | **1,612** |

The 357 outer exclusions are **121 CMT-464 + 82 original 4c + 154 reviewed U-group
members**. Within the last cohort, two were already excluded by CMT-512 and 152
change relative to that proposal. These cohorts remain separately identified;
the two are not counted twice. CMT-464's genuine runtime evidence covers only
its original 121. Newer shipping selections have static caller/closure evidence,
not acceptance of an assembled reduced runtime.

## Exact delivery

The new artifact root is
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-action4c-caller-review-20261115\`.

| Artifact | Purpose |
| --- | --- |
| `member-decisions.json` | All 154 original paths, hashes, sizes, original groups, CMT-512 dispositions and reviewed exclusions, each covered once |
| `caller-review.json`, `caller-review.md` | 19 explicit splits with supported root, incoming chain/site, execution condition, applicability, decision and evidence; exact incoming edge sets retained |
| `decision-delta-from-4e.json` | 154 uncertain-to-exclude transitions against the received baseline |
| `decision-delta-from-CMT512.json` | 152 changed dispositions against the later unreceived proposal |
| `outer-plan.json`, `change-ledger.json`, `exclusion-cohorts.json` | All 895 outer originals, unchanged non-review decisions and separate exclusion cohorts |
| `residual-dependencies.json` | Empty: no concrete remaining dependency or scope conflict was identified |
| `supported-entrypoints.json`, `subprocess-and-loader-review.json`, `dynamic-review.json` | Actual wrappers, selected source/manifests, computed targets and conditions |
| `static-closure-check.json`, `caller-source-contexts.json`, `native-review.json` | Reproducible static check, exact caller excerpts and supplied/native/host limits |
| `input-pins.json`, `artifact-pins.json`, `verification.json` | Correspondence, preserved versions, independent accounting and evidence limits |

## Decisive caller findings

**U4 unittest/asyncio (47): exclude.** The outside unittest import is
`doctest.py:104`; its relevant incoming library sites are `difflib.py:2052`,
`heapq.py:602`, and `pickle.py:1836`. All three enter doctest through self-tests:
difflib's `_test()` is called by its `__main__` guard; heapq's import is under
`__main__`; pickle's `_test()` requires its own CLI `--test`. Selected Learner
clustering/pattern matching uses `difflib.SequenceMatcher`, not that self-test.
No selected entrypoint, subprocess target or direct source caller executes these
tests. Excluded IDLE callers do not create a supported dependency.

Unittest's lazy `IsolatedAsyncioTestCase` attribute is a further condition, not an
automatic consequence of importing unittest. Its async_case and mock consumers
are themselves disconnected. Logging's apparent asyncio reference at
`logging/__init__.py:371–377` only checks `sys.modules`; it does not import the
module and skips absent asyncio. The whole unittest/asyncio family and `_asyncio`
accelerator can therefore be excluded. Retained doctest and shared thread,
socket/TLS/overlapped support are outside this decision set and remain unchanged.

**U5 rlcompleter (one): exclude.** `site.py:627–628` installs completion only when
the interpreter is not isolated. The hook imports readline before rlcompleter
and catches ImportError. The delivered `python312._pth` contains four search paths
and no `import site` directive; supported wrappers and children use `-I`, while
Learner workers also use `-S`. No supported REPL hook executes. CMT-512's source-family
keep is reversed on these concrete conditions.

**U2 bootstrap (14) and its downstream utilities: exclude.** Supported installed
Learner create/register operations copy and authenticate declared source files.
The seven operations are explicitly mapped in `OPERATIONS`, validated against
the manifest and launched through the existing interpreter and authenticated
retained launcher. No supported route invokes venv, ensurepip or pip. Application,
handler, setup, scheduled workers and reporting subprocesses likewise resolve to
existing bundled scripts/modules or ripgrep. `site.venv` is a local prefix-state
helper, and sysconfig's `venv` strings are installation-scheme keys; neither
invokes the venv package.

The inspected pip imports of compileall/configparser/logging.config/optparse/
colorsys remain valid evidence **inside a disconnected consumer**. They do not
justify shipping BOOTSTRAP-51. The pip cgi fallback and non-Windows pty demo
guards remain documented. U5 utilities, U7 formats/colorsys and U8 helpers were
split to expose these callers, then excluded with the absent bootstrap route.
Built-in compile/exec in the actual loaders does not require compileall.

**Other groups: exclude after reviewing their outside callers.** U1's Tk/Turtle
callers are excluded IDLE/demos; setup actually dispatches Windows Forms and its
Python backend. U3's MSI/audio/curses interfaces have no selected incoming caller;
text setup uses input/print and argparse. U6's protocol/server/POSIX utilities
are not the named-pipe handler or local report/source-search paths. U7 media
cross-calls stay internal; the `uu` encoding name selects retained
`encodings.uu_codec`, whose implementation does not import `Lib/uu.py`. U8 DBM
backend names stay inside an unentered DBM/shelve family; product persistence is
SQLite and JSON. U9 zoneinfo has no selected IANA lookup caller; runtime timestamps
use datetime/timezone. Missing Tk/curses/timezone resources are recorded limits,
not reasons to invent requirements or download providers.

Legacy `_compat_pickle` names alone do not import Tk/configparser/DBM/server
modules. Those targets require matching pickle class records; supported storage,
configuration and handler protocols do not deserialize arbitrary pickle objects.
The public handler exchanges JSON via send_bytes/recv_bytes; selected workers
use threads or explicit subprocesses, not generic process-pool object dispatch.

## Verification and boundaries

Reused the delivered map, 120 genuine process observations, original inventories,
native tables, CMT-512 nested-wheel/guard evidence and valid fetcher exclusions.
Refreshed protected L&D team state and TREK-10/21/9/16, including Advisory
CMT-513/516/517 and Pipeline CMT-514. The corrected assignment governs; earlier
checkpoints remain history. No prior artifact or receipt was overwritten.

All 154 identities reconcile with original 4e and CMT-512; all 173 selected
application input pins authenticate. No decision outside those 154 changes:
the other **741 outer members** remain byte-for-byte equal as plan records.
The selected payload includes 152 Python source inputs. A conservative static
closure uses all of them, outer launcher/chardet sources and interpreter support
roots, giving **188 roots**. It deliberately includes more code than actual
entrypoint execution. After applying only the four individually reviewed inactive
import sites above, **zero review members are reachable**. Computed dispatch,
codec aliases, logging observation, legacy pickle names and relevant native edges
are reviewed separately, rather than assumed closed by that graph.

No retained native import/delay-import table names a member of the review set.
The only incoming native candidates within it are `_tkinter -> tcl86t/tk86t`;
that source/native family is excluded together. Actual first-party dynamic
Windows loads name kernel32/advapi32. Shared Python/VC/native providers and host
Windows/PowerShell/.NET/Scheduler prerequisites remain unchanged. PE names do not
prove host loading or establish a new minimum OS requirement.

No new product execution, synthetic test, build, runtime download, source/archive
deletion, Git mutation, activation or temp cleanup occurred. Static selection
review is not final runtime acceptance. Future changed external source/model/parser
code requires its own dependency correspondence; generic possible imports are
not a present blocker.

Advisory next receives both deltas and reconciles its current 4e selection.
Action 6b needs that resulting selection and its ordinary Action 5/6a inputs,
corrected Scheduler copy and regenerated manifest. There is no remaining U-group
feature-choice gate. TREK-16/6c retains actual final-ZIP extraction/copy and
Windows/Scheduler/sign-in/console-Codex-closure/fresh-machine observations or
explicit Owner disposition. Other component follow-ups remain unchanged.
