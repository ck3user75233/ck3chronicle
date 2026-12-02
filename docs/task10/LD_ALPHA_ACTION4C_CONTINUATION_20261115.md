# Action 4c continuation — L&D support decisions

Launch & Distribution, TREK-10, 15 November 2026. The Owner issued the
continuation for U1–U9's **154 exact preserved members**. Delivery is for Advisory's
existing Action 4e receiving prompt; it does not rewrite the prior 4e inventory.

Delivery is **TREK-10 CMT-512**, with checkpoint **CMT-511**. Consumption of
Advisory's 4e input is **TREK-21 CMT-510**. Advisory receipt of this new delta is
pending; TREK-10 remains in progress for the remaining decisions and owning work.

**48 members become keep, two become shipping exclusions, and 104 remain
preserved with exact Owner options.** The updated outer plan is **586 keep /
205 exclude / 104 uncertain = 895**. If received, the combined original-member
accounting becomes **763 / 745 / 104 = 1,612**. No build was made.

All machine-readable evidence and the standalone summary are under
`C:\Users\nateb\Documents\ck3chronicle\.ck3chronicle\wip\ld-action4c-continuation-20261115\`.
Prior `ld-action4c-20261115` and `advisory-action4e-20261115` artifacts are unchanged.
The original ZIP remains `d573147cbbfbeb031d65a0c499502e6c58ab98df5660085d1c4825892245db2f`.

## Exact delta

| Delivered group | Keep | New exclude | Unresolved | Decision |
| --- | ---: | ---: | ---: | --- |
| U1 Tk/Turtle | 0 | 0 | 18 | Owner chooses specialist support boundary; Tcl/Tk script resources absent. |
| U2 environment/bootstrap | 0 | 0 | 14 | Owner chooses bundled venv/pip support; linked to U5/U7/U8. |
| U3 MSI/audio/terminal | 0 | 0 | 11 | Owner chooses optional interfaces; host/native limits explicit. |
| U4 async/unittest | 47 | 0 | 0 | Retained doctest dependency; preserve the complete framework family. |
| U5 inspection/profiling/packaging | 1 | 2 | 13 | Keep rlcompleter; exclude two upstream SVN refresh scripts; remaining utilities need scope disposition. |
| U6 server/mail/platform | 0 | 0 | 19 | Owner chooses optional protocols/services; guarded pip references do not require these on Windows. |
| U7 media/legacy formats | 0 | 0 | 9 | colorsys is a direct bundled-pip dependency; retain group pending linked decision. |
| U8 storage/configuration/compatibility | 0 | 0 | 15 | Bundled-pip and U5/U7 dependencies; no transfer of SQLite/logging ownership. |
| U9 IANA time zones | 0 | 0 | 5 | Owner chooses lookup/data policy; no tzdata bundle supplied. |
| Total | **48** | **2** | **104** | All 154 identities covered once. |

`decision-delta.json` contains only the 50 changed members, with original paths,
hashes, sizes, old/new dispositions and rationale. `member-decisions.json` covers
all 154; `outer-plan.json` carries all 895 originals and unchanged Scheduler,
manifest, manual, application-receiving and final-acceptance boundaries.

The **121 CMT-464**, **82 initial 4c**, and **two continuation** exclusions remain
separate arrays in `exclusion-cohorts.json`. The first cohort retains its genuine
runtime evidence; the latter two have static evidence only. Neither newer cohort
inherits the 121-member runtime acceptance. Shipping exclusions never authorize
source/archive deletion.

## Settled dependency decisions

Retained `doctest.py:104` imports unittest. Its public lazy
`IsolatedAsyncioTestCase` export reaches `unittest/async_case.py:1 -> asyncio`.
Keep all 47 U4 members, including `_asyncio.pyd`, package companions and guarded
platform branches, as coherent support for the retained diagnostic family.
This does not add an async feature or commission new tests. Outbound supplied
dependencies and native import records are retained in `dependency-evidence.json`.

Keep U5's `rlcompleter.py` with retained `site.py`. The actual hook first imports
`readline`, catches `ImportError`, and is disabled by isolated `-I` mode. This is
source-family support, not measured execution or a promise of working Windows
readline/tab completion. U5's other utilities do not inherit that rationale.

Exclude exactly `runtime/Lib/ctypes/macholib/fetch_macholib` and
`fetch_macholib.bat`. Their executable content runs `svn export --force` against
upstream macholib into the current directory. They maintain CPython vendored
source; they are not the retained ctypes implementation or the supported Learner
create/register operations. Keep the actual ctypes/macholib modules. Archive,
nested-pip and current source reference scans find no caller; native candidate
records target neither script. No script was executed and no network was used.

## Owner options and effects

`unresolved-decisions.json` supplies exact member identities and separate
retain/exclude options for each remaining group. The following is its compact
decision guide; no option below has been silently selected.

| Scope decision | Exclude option and effect | Retain option and limitation |
| --- | --- | --- |
| U1: Tk/Turtle, 18 | Limit specialist GUI support to existing Windows Forms/browser routes; remove Tk/Turtle interfaces and legacy Tk-object restoration from shipped support. | Preserve all 18 as compatibility payload. Working Tk requires separately established Tcl/Tk script resources, including init.tcl; supplied DLL names are insufficient. |
| U2 + remaining U5 + U7 + U8: 51 | Exclude bundled environment/package bootstrap, standalone interpreter development utilities and these optional formats/configuration/storage interfaces together. Existing delivered Learner operations use supplied interpreter/source. | Preserve all 51 as a coherent compatibility set. venv/ensurepip subprocess, redirector, activation, _pth and relocation behavior remains unverified; no package installation/download or new support guarantee. |
| U6: 19 | Exclude optional mail/server/POSIX/terminal interfaces; retain shared socket/TLS/email/http/client dependencies. | Preserve protocol/platform compatibility sources; no service activation or POSIX/crypt capability promise. |
| U3: 11 | Exclude optional MSI/audio/curses interfaces; existing folder installation and Scheduler routes remain distinct. | Preserve the complete group; actual host MSI/audio behavior is unverified and no _curses/_curses_panel extension payload is supplied. |
| U9: 5 | Exclude IANA-key lookup interfaces; retain existing datetime/local/UTC timestamp support. | Preserve zoneinfo and its accelerator with an explicit external-data requirement and no bundled lookup guarantee. Full lookup needs a separately selected data source and distribution/update policy. |

The 51-member set is `BOOTSTRAP-51` in `dependency-clusters.json`: **U2 14 + U5
remaining 13 + U7 9 + U8 15**. It is conservative whole-family retention, not a
claim that every file executes in pip. Individual group options remain available
in the JSON, with their dependency conditions; finer partitioning requires an
exact follow-on member delta, not independent deletion of dependent targets.

New nested-wheel inspection establishes direct pip imports of `compileall`,
`configparser`, `logging.config`, `optparse` and `colorsys`. `compileall` imports
U8's `filecmp`; U5 profilers and U7's `uu` import `optparse`. The whole linked set
remains physically retained while its support policy is unresolved.

U6 is deliberately outside that set: pip's vendored `distlib/compat.py:475–479`
uses `cgi.escape` only if retained `html.escape` cannot import. Its vendored
`rich/ansi.py:214–217` imports `pty` only for a **non-Windows** `__main__` demo.
These exact guards do not make U6 a supported Windows bootstrap requirement.

U1's incoming IDLE/Turtle-demo callers are already in the separate 121 exclusions;
legacy `_compat_pickle` mappings are not an executable Tk-support route. No Tcl
scripts/init.tcl appear in the ZIP. U9's `_tzpath` consults PYTHONTZPATH/sysconfig
TZPATH; `_common` attempts `tzdata.zoneinfo` and can raise ZoneInfoNotFoundError.
No supplied data bundle closes that capability. U8's dbm backend selection is
dynamic; retaining wrappers does not establish gdbm/ndbm availability. Product
SQLite and `runtime_logging` ownership are unchanged.

## Evidence, verification and receiving

Refreshed protected launch-distribution team state and TREK-10/21/9/16, reading
later receipts beside historical checkpoints. Consumed Advisory CMT-508/509,
its actual CMT-506 receipt of the earlier L&D delivery, and Pipeline CMT-505/507
with the technical 4d handoff. Prior receipts, 133 recovery-unit follow-up and
unrelated obligations remain intact. No tracker completion label settles scope.

Checks authenticate prior artifact indexes, all 895 original outer identities,
the 154 exact producing-runtime inputs and 173 planned application source pins.
Fresh archive/nested-wheel AST scans have zero parse failures. No original-member
decision outside the 154-member boundary changes. After the 48 keeps, no scanned
retained outer or planned application importer targets a remaining unresolved
member. Nested pip is separately accounted as unresolved U2, not a retained root.
Dynamic/external callers and native loader resolution are not proven absent.

`verification.json`, `input-pins.json`, `artifact-pins.json`, `source-snippets.json`,
`dependency-evidence.json`, `nested-pip-imports.json`, `resource-boundaries.json`
and `fetcher-exclusion-evidence.json` retain the checks and precise limits.
`decide.py` reproduces the static decision analysis using repository Python; it
does not import archived product code. An initial broad filesystem traversal was
interrupted before decision outputs and replaced with bounded `rg --files`
discovery; the final run passed. A read-only process metadata query was denied
by the sandbox; no environment/process change followed.

Next, Advisory receives this exact delta on TREK-10 through the existing 4e prompt.
Owner can disposition the 104 preserved members using the options above; L&D
records that decision before Action 6b. Action 5 and application-only 6a keep their
existing prerequisites. Action 6b still needs settled support/explicit disposition,
actual 5/6a inputs, corrected Scheduler copy and regenerated manifest. TREK-16/6c
retains final-ZIP copy/extraction, Scheduler, sign-in, console/Codex closure and
fresh-machine observations or explicit Owner disposition. No build, download,
source/archive deletion, temp reclamation, Git mutation or activation occurred.
