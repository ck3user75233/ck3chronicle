# TREK-17 — context review and release impact, 9 November 2026

**Later Owner follow-up:** A small NLP test was requested rather than dismissing
linguistic clues. [POS results, remaining WordNet/NER setup, and the exact contextual
rule scope](LEARNER_NLP_PROBE_20261109.md) are now available. The test does not create
a general NLP launch gate. No learner build was started.

**Recommendation:** do not make comprehensive quote classification, a new NLP
dependency, or resolution of every low-frequency wording case a release gate.
This review supports a small contextual KEY correction using existing mechanisms.
It does not clear the separately documented v71 boundary/definition regressions.
No model build, learner-rule change or production activation occurred in this turn.

## Scale and practical consequence

In the same frozen latest-15 evidence, the 237 unowned single-token quote positions
belong to **131 distinct emission bodies / 2,642 occurrences**, out of **793,270
emissions: 0.333%**. Of those occurrences, **1,598 already have complete assignments
and 1,044 have provisional assignments** (118 and 13 distinct bodies respectively).
These emissions are recognized; their quoted names remain diagnostic literals.
The practical weakness is field meaning, grouping and handling an unseen name,
not loss of all these existing diagnostics.

This is the size of the reviewed candidate set, **not an overall semantic error
rate** or a bound on all possible problems. Some positions may correctly remain
literal, and fields already typed incorrectly are outside this count. The bare
texture-name LOCATOR-to-KEY correction, for example, is outside it. The 119
underscore positions / 1,480 quote occurrences previously reported count positions;
they must not be compared as if they were distinct emission occurrences.

The [scope calculation](../.codex-tmp/learner-context-20261109/scope-size.json)
uses retained genuine evidence only. No new log corpus or independent accuracy
test was introduced.

## Numbered examples and Owner dispositions

The [new review page](../.codex-tmp/learner-context-20261109/review.html) has
**Q001–Q039** and quote IDs such as **Q001.2**. It shows one representative per
formulation, full selected captures, and expandable variants with genuine counts.
The [comment template](../.codex-tmp/learner-context-20261109/owner-comments.txt)
can be copied into chat. No further response is needed for already accepted
meanings; they are recorded below.

| Example | Current finding and accepted/follow-up meaning |
| --- | --- |
| Q001 — illustration/icon | Owner accepts both as KEY. The two `icon` occurrences are two positions in the same emission, now Q001.2 and Q001.3, not duplicated evidence. All 23 body variants share one review card. At the cited line 44 the existing captures already include `horse_archers` KEY, complete `common/men_at_arms_types/HW_maa_nordic_greek.txt` LOCATOR, `44` LOCATOR and `hw_mounted_crossbowmen` PARAM. There is no demonstrated locator bug here. The old quote-only display omitted these other captures. |
| Q002 — special_type | Owner accepts the category name as KEY. All nine current v71 examples already contain a whole CHARACTER_FULL_ID and a separate markup PARAM. This is another review-display omission, not evidence of a new full-ID failure. The general source restriction remains outstanding; it has not been removed. |
| Q003 — empty artifact / group | `generic_material_wood` and other group names already are KEY. The empty quoted name is currently literal. Empty source content `''` does not establish a missing/NULL value or prove the field is an identifier. The contract distinguishes present empty content from absent optional content. Recommend keeping the native empty spelling for release and reviewing its type separately; do not invent NULL or automatically substitute OPTIONAL_KEY. |
| Q004–Q005 — senate names | Owner accepts modifier, scheme and description-symbol positions as KEY. These currently remain literal in provisional definitions. Add contextual recognition without requiring multiple observed names. |
| Q010–Q011, Q015–Q016 — ai_* | Owner accepts KEY for now; whether these represent fixed options is a later refinement. This supersedes the earlier recommendation to hold all these fixed property labels literal. `ai_goal = yes` is a multi-token expression and is not included in the single-token approval. |
| Q034 — duplicate texture | Owner accepts the bare texture symbol, e.g. `chittorgarh.dds`, as KEY; the current/previous full paths remain LOCATOR. Currently the bare filename is also LOCATOR because filename syntax wins in the existing inference order. This is a narrow contextual override, not a global retyping of paths. Q020's full texture path remains LOCATOR. |
| Q024–Q025 — building phrases | Already inside REASON. Keep opaque. Source evidence is SX02–SX03 below; it does not justify decomposing this field. |
| Q030 — who/target | Source evidence is consistent with fixed diagnostic role names; it does not expose the C++ emitter. Recommend retaining the current literal wording and deferring this question without blocking release. |
| Q036 — Steal Artifact | Source symbol and localized display name are distinct; source evidence is SX01. Recommend a display-text/PARAM disposition when generalizing this field, not a multiword KEY. Its current single observed spelling remains literal; that is not proof of final correct generalization. |
| Q039 — Bink Videos path | This is a real previously documented capture defect: OPTIONAL_KEY `Bink` plus a shortened LOCATOR. It is separate from the quote-display omissions. Preserve the full path before selecting a successor. |

The review is a display over existing retained assignments, not a new matcher
execution or corrected package. The grouped variants preserve their original
body identities and occurrence counts in `review-index.json`.

## Culture: recognition and preservation are different requirements

The Owner's clarification supersedes the prior conflation. **Initial recognition**
must identify the payload in `Culture missing localization for <KEY>` as KEY.
**Retention** must stop later processing from absorbing an established KEY into
PARAM or converting it to literal text. `retain_key` is about the second problem,
not a solution to the first.

Current code inspection found only an exact literal-choice veto under the named
`retain_key` disposition. It does not demonstrate a general KEY-to-PARAM guard,
and it does not introduce the generic culture template. This implementation limit
must not be substituted for the Owner's intended retention requirement. The old
specific relaxed-enumeration experiment remains a separate historical defect.

For the initial-recognition problem, recommend an explicit **generic field after
the diagnostic wording**, not hard-coding `carthaginian` or adding its particular
log as required training vocabulary. Existing strict `line_sequence` field
declarations already support `slot_type: KEY`, including singleton compare-trigger
identifiers. A similarly bounded declaration is a small change to the existing
learner/matcher rules. It would still need actual-package genuine verification
and proof that the generic definition survives the selected build inputs.

## Could language tools help?

Yes. WordNet supplies word senses and semantic relationships; NLTK exposes them.
That can help distinguish a people/culture term from diagnostic vocabulary.
[Princeton WordNet](https://wordnet.princeton.edu/) and
[NLTK's WordNet interface](https://www.nltk.org/howto/wordnet.html) document this.
NLTK is installed in this environment; its WordNet corpus is not available in the
default local data paths. No download or dependency change was made, and no claim
is made that a local model successfully classified this word.

spaCy offers learned named-entity recognition and explicit pattern/dictionary
rules through EntityRuler. Those can nominate names or contextual fields.
[Entity recognition](https://spacy.io/api/entityrecognizer),
[EntityRuler](https://spacy.io/api/entityruler), and
[English model scope](https://spacy.io/models/en) describe the capabilities and
limits. The published English pipelines target general written web text, not CK3
diagnostics. spaCy is not installed here.

My engineering assessment: these are useful aids for proposing meanings, but
ordinary English vocabulary and entity labels do not directly encode the project's
KEY/PARAM/literal contract. Mod symbols may be absent from dictionaries, and words
such as `icon` can be either diagnostic wording or symbol names depending on the
position. The phrase around the value and known CK3 symbol roles are more direct
evidence for the cases reviewed here. The repository already contains an earlier
NLTK adjective survey; its tags were review nominations, not semantic authority.
This is not a proposal to revive that research as a release requirement.

Recommend the existing deterministic context declarations for the immediate
correction. Keep language-assisted nominations or playset symbol dictionaries as
an optional later improvement, without installing a second classification system.

## Requested playset source trace

The sub-agent inspected all **136 recorded playset roots** for Run
**20261107-7ZSIDW**, searching the 106 present requested subdirectories and checking
all candidates for the logged relative paths. [SX01–SX04, source links and ±20-line
snippets](../.codex-tmp/learner-context-20261109/source-trace/SOURCE_TRACE.md) and a
[readable HTML view](../.codex-tmp/learner-context-20261109/source-trace/source-trace.html)
are retained.

- **SX01:** `steal_back_artifact` is defined in base game and Travel the Distance;
  localization maps it to “Steal Artifact”. No spaced phrase was found in the
  searched scheme definitions. The diagnostic has no source location establishing
  the underlying contract assignment, so the cause of the scheme error is unproved.
- **SX02:** the logged removal effect uses `$BUILDING$_01`, and its caller supplies
  `BUILDING = paddy_fields`. The resulting `paddy_fields_01` is localized as
  “Wet Fields”.
- **SX03:** the logged decision explicitly uses
  `remove_building = bgp_byzantine_beacon_unlit`, separately localized as
  “Dormant Beacon Tower”.
- **SX04:** the last recorded hunt-events candidate uses `opinion_modifier` with
  `opinion_target = scope:culprit` at the relevant line. This supports, but cannot
  prove, the interpretation of `who`/`target` as diagnostic role labels.

These findings favor diagnostics printing localized names over the proposed
mistaken spaced-symbol use at the examined source sites. They do not establish
the root gameplay defect. The sources are current files, not historical snapshots.
Public handler reads rejected an application/configuration mismatch; the trace
used the already retained capture's matching playset as a read-only fallback.
No service restart, maintenance, direct database query or source edit was performed.

## Bounded recommendation before selection

1. Use existing context declarations for the approved KEY positions, including the
   generic culture field, named modifier/scheme/effect/trigger roles and the
   specifically approved icon/illustration, special_type, ai_* and bare texture
   symbol cases. Preserve surrounding wording and existing opaque/path fields.
   Evaluate changed assignments on retained genuine inputs, including singleton
   cases. This is feasible as a small rules change; it is not implemented yet.
2. Keep broader NLP, NULL/empty artifact semantics, the who/target ambiguity and
   exhaustive quote coverage out of the release gate. The review display repairs
   are already delivered without a learner build.
3. Before selecting a production successor, resolve the independently known full
   path/capture defects and preservation of established approved definitions. V71
   still has the documented **635,285 previously assigned older occurrences** that
   became no-match, alongside specific meaning changes. These are not explained
   away by the small quote-review percentage. Preserving definitions does not
   inherently require the unapproved 130-input corpus; keep the latest-50 direction
   and assess the existing incremental retention behavior.

Thus a production release does not need to wait for general language understanding.
It does need a concrete successor that preserves the settled contract meanings and
documented required behavior. This turn supplies the bounded proposal and evidence;
it does not start that build or approve v71 unchanged.
