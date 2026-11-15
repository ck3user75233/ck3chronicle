# Configurable reporting rankings — 11 November 2026

## Final live-handler refresh

Owner clarified: use the latest five runs, exclude a crash only when its stored
metadata marks one, and otherwise proceed. The reporting endpoint became available.
Fresh public-handler selection found latest `20261111-PFPHD4`, manually captured
11 Nov18:48:21 HKT and ingested18:48:31. None of the latest five is marked as a crash.
The final window is 4HHTEL / FZS6QR / 0FTXAU / LLLQTA / PFPHD4; no run excluded.

Final artifacts replace the earlier drafts for this request:

- `.codex-tmp/ranked-five-4HHTEL-PFPHD4-20261111/`
- `.codex-tmp/ranked-single-PFPHD4-20261111/`

Both use fresh public-handler records and captured playsets; the five-run report
retains already-validated source paths for identical older Run IDs. PFPHD4 has
136 captured members, 3,918 stored occurrences and 2,085 native review emissions.
The HRT addendum contains 573 stored occurrences under HRT, two under EDGY
overrides, two source-associated native emissions and three additional explicit
HRT-symbol native emissions. Stored syntax includes 411 unlocated occurrences,
with no qualifying syntax file. Exact record text, source paths and separate
native counts are in each package.

Owner requested latest five runs excluding a recent crash, top 5 diagnostics,
top 3 whole mods, top 20 files, top 5 syntax files, JSON mod/file addenda, and a
latest-run Holy Roman Triumph Continued / EDGY supplement.

Extended the existing `reporting/window.py` and `window_render.py`; the owning
`tools/reporting/run.py window` entry point remains the launcher. New parameters,
JSON templates and retained-export mode are documented in the tool README and
user CLI reference. No runtime, database, game files or mod files changed.

## Delivered and verified

- Whole-mod ranking covers all located classified records, counts an occurrence
  once per winning mod, excludes base-game providers, and retains stack overlap.
- Overall diagnostic ranking includes unlocated records. Existing exact grouping,
  full stored text, lines/stacks and winning-source evidence are retained.
- Configurable file/syntax limits; existing latest-zero file exclusion is optional.
- Explicit run exclusions and recorded-crash filtering precede latest-N selection.
- Exact-path file addenda and named/stable-ID mod addenda, including related
  winning EDGY overrides and underlying same-path providers.
- Offline imports reuse genuine public-handler snapshots, authenticate/copy native
  shards, preserve source checks by Run ID, and disclose no live freshness check.
- `tools/reporting/verify_rankings.py` reconciles real stored exports and rankings,
  whole-mod scopes, full text, review hashes and supplemental winner attribution.

Reports under `.codex-tmp/ranked-five-draft-20261111/` reconcile 10,964 records,
144,807 stored occurrences. `.codex-tmp/ranked-single-LLLQTA-20261111-v2/`
reconciles 1,983 records, 5,341 occurrences. Both passed browser full-message,
anchor, desktop and mobile checks. Parameter verification using genuine 0FTXAU
exports exercised limits 2/1/3/1, exact HRT_events file addendum and latest selection
after explicitly excluding LLLQTA; that exclusion is only a parameter exercise,
not a claim that LLLQTA crashed. No synthetic histories or injected failures.

## Initial selection question (resolved by the refresh above)

The production public reporting and control status both returned endpoint absent
(WinError 2) on 11 Nov at approximately 18:34 HKT. No replacement was started.
The latest retained public-handler window ends at LLLQTA, captured 11 Nov07:49:23,
ingested07:49:34 HKT. All five stored capture facts say normal termination with
null crash evidence. Owner was asked to identify the intended recent crash.

The five-run output is therefore explicitly a DRAFT with no run removed. Do not
call it the requested crash-excluded final report. Once the owner identifies the
Run ID, rerun with `--exclude-run ID`, retaining the older input report first
(`five-runs-MAKCNK-FZS6QR-20261110`) and the newer input second
(`latest-five-SW2ZC4-LLLQTA-20261111`) to backfill the fifth eligible run while
preserving newer validation. Or use fresh public-handler reads when available.
The single-run report uses the newest saved export; live freshness is unverified.

HRT single-run source-associated counts: 26 classified / 17 native; additional
explicit HRT_ symbol references: 1,260 classified / 3 native, separately attributed.
Fresh handler-based generation of these changes is not yet verified; offline
generation and calculations are verified against genuine retained records.
