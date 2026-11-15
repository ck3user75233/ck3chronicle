# TREK-17 rule-origin audit against recent80 — 10 November2026

**Current release:** the accepted corrections have now been built and verified in v74.
[Final delivery and same recent-80 results](LEARNER_V74_DELIVERY_20261110.md).
The audit/prior-candidate findings below describe their dated stage; pending-build
statements are superseded by that delivery. No historical coverage gate.

Yes: the mixed historical/recent review led to21 additional contextual declarations in the working source. None is in held package66ed. Comparing the current learner tree with its exact retained v73 release finds only owner_rules.json changed; all other retained learner files are unchanged. The JSON difference is exactly these21 additions; no other rule sections changed.

No new parser, selector, clustering or template-import mechanism was introduced for the59 discarded cases. The older v72 cross-version template-preservation experiment had already been removed from the fresh v73 build path. Both fresh50 and fresh80 declare template_imports=false and previous_model=null.

## Recent-only evidence and effects

All21 additions have genuine recent80 support. The paired test uses the exact retained v73 inference versus working-source inference on798 contextual records /7,686 occurrences, including three unchanged culture-rule controls.795 records /7,683 occurrences change field inference. Both versions completely match every tested body; zero existing captures are lost or changed in type/value/span. The tests use original parser pieces and unchanged native text.

These are single-message inference tests: they deliberately reveal singleton behavior, not the actual grouped template from a full rebuild. They do not establish resulting clustering, competition, support status or package-wide accuracy. Prior recent package F002 evidence separately establishes the whole-expression PARAM regression. Rebuild verification remains necessary before publishing the added declarations.

| Pending declaration | Recent distinct contexts | Occurrences | Recommended disposition |
|---|---:|---:|---|
| data-system-expression | 9 | 1,073 | Retain: bounded established role; full-build verification pending. |
| data-system-function-name | 9 | 1,073 | Retain: bounded established role; full-build verification pending. |
| interaction-conflicting-options-name | 1 | 56 | Retain: bounded established role; full-build verification pending. |
| queued-on-action-name | 1 | 159 | Retain: bounded established role; full-build verification pending. |
| database-link-name | 12 | 900 | Retain: bounded established role; full-build verification pending. |
| scripted-value-property-name | 3 | 153 | Retain: bounded established role; full-build verification pending. |
| data-call-argument-index | 6 | 3,476 | Retain: bounded established role; full-build verification pending. |
| data-call-function-name | 6 | 3,476 | Retain: bounded established role; full-build verification pending. |
| data-call-argument-expression | 6 | 3,476 | Retain: bounded established role; full-build verification pending. |
| conflicting-ai-ignored-property | 2 | 77 | Retain: bounded established role; full-build verification pending. |
| conflicting-ai-reported-property | 2 | 77 | Retain: bounded established role; full-build verification pending. |
| unexpected-reported-symbol | 486 | 1,392 | Review scope explicitly: only continuous identifier-shaped tokens; preserve Malformed/Unexpected wording. |
| unknown-character-template-name | 1 | 27 | Retain: bounded established role; full-build verification pending. |
| uninvolved-activity-event-name | 214 | 258 | Retain: bounded established role; full-build verification pending. |
| uninvolved-activity-display | 3 | 3 | Retain: bounded established role; full-build verification pending. |
| culture-history-culture-name | 48 | 60 | Retain: bounded established role; full-build verification pending. |
| culture-history-innovation-name | 48 | 60 | Retain: bounded established role; full-build verification pending. |
| orphan-event-name | 1 | 13 | Retain: bounded established role; full-build verification pending. |
| localization-reported-key-name | 1 | 11 | Retain labelled KEY; offending character remains untouched. |
| localization-column-position | 10 | 37 | Retain numeric column VALUE; break character stays literal. |
| nongeneric-good-trait-name | 1 | 2 | Retain: bounded established role; full-build verification pending. |

Counts overlap: a message can exercise several declarations. Do not sum the rows as independent evidence. Exact whole emissions, current singleton inference and proposed singleton inference are in the HTML cards, with Run and byte provenance.

## Rules already in the held package

- Culture contextual KEY recognition was motivated partly by the older carthaginian example, but it is generic. The recent80 contains xianbei, xiongnu and rouran: three distinct messages /three occurrences, correctly recognized by both held and working rules. Recommend retain. No culture vocabulary list or NLP classifier was added.
- The earlier path/line and bracket mechanics were general native-boundary corrections, not imports of historical templates. Their current effect must be judged on current evidence; a rule is not harmful merely because an older example helped reveal its need.
- Cross-version preservation/import of old templates: not active in the held fresh80 package. No old-template retention gate should return.
- Break character PARAM proposal: never implemented. The new column rule changes only the numeric column; the genuine break character `u` stays literal, as directed.

## Decision

Keep the proven recent-relevant meanings; do not roll back all21 just because the investigation mixed evidence scopes. No harmful loss of existing fields or body-match failure was observed in this bounded test. Do not claim the unbuilt rules are already shipped or fully validated. Next build should verify actual grouped outputs and selection on the same recent80, with attention to the Unexpected/Malformed token rule and opaque PARAM ownership. No historical inputs or historical coverage gate are required.

No model rebuild, activation or production mutation was performed for this audit. Existing held package66ed and its coverage report are unchanged.

## Earlier LOCATOR recognizer comparison on recent inputs

Compared operational versus held LOCATOR recognition over 98,092 recent contextual bodies. 183 bodies / 2,963 occurrences have changed recognized ranges. These are pure recognition results on identical v1.9 pieces. Actual held-package assignments were additionally checked for the texture, emblem and two adverse families. Exact evidence is in recent-location-effects.json and recent-location-assignments.json.

**A harmful effect is confirmed in the held package:**8 recent contexts /25 occurrences have overlong LOCATOR captures. history.cpp captures `common/culture/cultures. Might need a rename`; layered_icon.cpp captures `gfx/interface/icons/culture_tradition/2-support/rec3 in object tradition_imperium is empty`. The directory extension passes into diagnostic wording when the directory has no filename extension. This is not a parser/no-match failure: the messages are complete assignments with incorrect field boundaries.

Recommend bounding these two emitted directory formulations before their diagnostic suffixes, retaining the real path and literal wording and the separate object KEY. Do not undo support for paths with spaces, known directory prefixes, or colonless source-line LOCATORs. No boundary fix has been implemented in this audit.

A separate existing meaning correction remains: CoA emblem bare texture names (ah_roar_tiger.dds and ah_sunflower.dds) are LOCATOR in the held package,2 recent contexts /152 occurrences. Under the Owner-approved name-as-KEY meaning, recommend KEY in that name-only context.145 duplicate-texture contexts already have the correct KEY name plus two LOCATOR paths; preserve them.

Useful changes remain:24 recent contexts /296 occurrences gain a correctly labelled source-line LOCATOR;3 console-origin contexts /3 occurrences stop misidentifying the literal word effect as a path. Complete quoted path recognition also supports filenames/directories with spaces. Added bare-filename recognition can require a semantic override, as the emblem case demonstrates. The full unchanged recent80 coverage remains zero no-match; these findings demonstrate why coverage alone cannot certify captures.
