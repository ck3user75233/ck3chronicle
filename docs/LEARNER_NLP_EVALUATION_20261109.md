# TREK-17 — deeper NLP experiment, 9 November 2026

**Result: linguistic clues can help, and there is a working local demonstration
on the original culture problem.** WordNet can supply a people/place clue before
empirical variation exists. POS can reject some bad context-based field guesses.
Neither should independently convert words to KEY. This experiment does not build,
select or activate a learner release.

**Completed NER comparison:** the Owner ran the same frozen 488 bodies with NER.
It adds zero new scored correct KEY nominations and 506 wrong literal nominations
across 264 bodies. The tested context/NER combination adds no decisions. Earlier
POS/WordNet results are unchanged at individual target positions. See the completed
comparison below; missing-dependency and pending-execution statements in earlier
checkpoints are now historical.

## The initial-recognition test

The existing `derive_pattern` function was run directly on genuine native inputs:

| Input supplied to existing inference | Actual result |
| --- | --- |
| `Culture missing localization for carthaginian` alone | Entire message remains literal. |
| `Culture missing localization for kazak` alone | Entire message remains literal. |
| Both genuine messages | `Culture missing localization for <KEY>`. |

For each singleton independently, an isolated prototype then used the WordNet
people/place signal and the surrounding field context to nominate the terminal
identifier span. It passed that genuine value to the existing `_slot` mechanic.
Both independent prototypes produced:

```text
Culture missing localization for <KEY>
```

Each proposed pattern was executed through the existing shared `match_pattern`
against both genuine messages: **four successful checks with exact KEY captures**.
No culture-value whitelist, invented examples, capitalization changes or duplicate
training examples were used. The context-cue rule is explicit engineering guidance;
the people/place information comes from WordNet. This is not a claim that NLP
discovered the context rule itself.

The context-only arm also nominates these two culture spans. Therefore this
prototype demonstrates a working integration path and a semantic justification,
**not that WordNet is necessary to fix this particular known formulation**.
The clearer measured incremental benefit in the broader test is POS filtering
of misleading context cues, described below.

This directly addresses **initial recognition**, before a second value appears.
It does not solve generic-definition retention when a new cohort contains neither
message. It also does not establish behavior under full grouping/refinement or
runtime contract export. No registry, model or package was built by these calls.
[Exact inputs, inference parts, lexical senses and matcher results](../.codex-tmp/learner-nlp-evaluation-20261109/single-example-inference.json).

## Broader bounded comparison

The comparison uses **488 distinct genuine emission bodies / 5,185 annotated
target positions**:

- 239 retained native assignments behind Q001–Q039;
- 247 earlier genuine category-versus-identifier witnesses;
- the two culture witnesses.

There is no new raw-log survey. Exact source/body identity, input hashes,
provenance and occurrence maps are retained. Recent-15 and earlier witness counts
remain separate; their occurrences are not added as an independent sample.

The annotated positions comprise 416 settled KEY positions, 4,428 diagnostic
literal controls, 119 additional existing-KEY consistency controls, 82 protected
field positions, three held scheme positions and 137 unresolved positions.
The settled KEY labels trace to Owner dispositions. Additional fixed wording
controls are explicitly reviewer-coded; existing model labels are not presented
as independent truth. Q005/Q036 remain held, and no multiword KEY is allowed.

The current v71 assignments already recognize 249 of the 416 settled KEY positions;
167 remain literal or have the specifically challenged bare-asset LOCATOR type.
All 119 additional existing KEY controls remain unchanged by every experiment.
Existing PARAM, REASON, full-ID and full-path LOCATOR spans are protected. Only the
Owner-approved bare texture symbol has an explicit LOCATOR-to-KEY allowance.

### Round A: predeclared simple hypotheses

The first protocol was saved before scoring. “New correct” and “new wrong” below
count **native target positions**, not Run occurrences or independent examples.
These are simulated field nominations relative to retained assignments; they do
not change runtime status or diagnostic grouping.

| Hypothesis | New correct KEY nominations | Diagnostic literals wrongly nominated KEY |
| --- | ---: | ---: |
| Proper-noun POS tag alone | 0 | 516 |
| Any WordNet person/group/place sense | 0 | 2,066 |
| Proper-noun POS or WordNet entity sense | 0 | 2,581 |
| Simple surrounding label/context cue | 22 | 45 |
| Context cue AND WordNet entity sense | 0 | 0 |

The zero new gains in the WordNet row does **not** mean no useful name signal.
WordNet recognizes entity senses at **17 already-correct KEY positions / 16
distinct values**, including `carthaginian`, `kazak`, `abkhaz`, `circassian`,
`dagestani`, `dane`, `ingrian`, `jat`, `jute`, `livonian`, `mansi`, `parthian`,
`west_saxon` and others in the retained inventory. Those are confirmations of
existing fields, not new fixes to v71. The singleton experiment above tests why
the same information can help earlier, before variation.

WordNet also has person/group/place senses for ordinary diagnostic words. Examples
include `file`, `line`, `culture` and `faith`; choosing **any** dictionary sense
without context is much too permissive. POS predicts proper-noun tags for fixed
capitalized wording such as `Script`, `Inline` and `Default`. The input spelling
was not altered to improve NLP results.

### Round B: explicitly developed refinement

After inspecting Round A, a second protocol was recorded. It required a plausible
noun/adjective target or an underscore symbol, and checked quote closure when the
context cue ended in a quote. This is a development refinement on the same
evidence, **not an independent validation set**.

| Hypothesis / ablation | New correct KEY nominations | New wrong KEY nominations |
| --- | ---: | ---: |
| Context plus quote-boundary check | 22 | 28 |
| Context plus POS/symbol plausibility | 22 | 0 |
| Context plus POS/symbol plausibility and quote boundary | 22 | 0 |
| Same refinement, also requiring a WordNet entity sense | 0 | 0 |

The POS filter removes ordinary wording such as `to`, `defined` and `missing`
that the broad cue rule mistook for values. For example, `Setting to 0` contains a
verb and preposition, not a setting-name field. The word `setting` alone was an
insufficient context cue. The ablation shows that the improvement was not solely
the quote-boundary check.

The **22 useful nominations** cover **22 distinct bodies / 14 distinct values /
204 recent-15 emission occurrences**:

| Genuine family | Target positions / bodies | Meaning |
| --- | ---: | --- |
| Q002 activity-option diagnostic | 9 | `special_type` becomes KEY; existing whole character and markup PARAM stay intact. |
| Q004 modifier diagnostic | 1 | `senate_imperial_election_interference_opinion` becomes KEY. |
| Q034 duplicate-texture diagnostic | 12 | Bare texture symbols become KEY; full current/previous paths remain LOCATOR. |

The remaining **145 settled KEY positions are not fixed** by this candidate
heuristic. This includes cases whose field role needs more than the chosen nearby
labels. WordNet often has no entry for invented mod symbols; dictionary absence
must never be treated as evidence that a word is literal.

The refined cue also nominates **13 unresolved positions / eight distinct values**,
including `dhyana`, intent names and a mesh name. These are shown separately and
are not counted as correct or wrong. Held scheme fields remain excluded. Zero
mistakes among the scored controls does not certify these unresolved proposals.

[Concrete examples D01–D07](../.codex-tmp/learner-nlp-evaluation-20261109/decision-review.html)
show useful nominations alongside actual false positives. [Complete Round B
evidence](../.codex-tmp/learner-nlp-evaluation-20261109/round-b/review.html),
[counts and ablations](../.codex-tmp/learner-nlp-evaluation-20261109/decision-metrics.json)
and [unresolved proposals](../.codex-tmp/learner-nlp-evaluation-20261109/unadjudicated-nominations.json)
retain the details. All identifiers still have native parser spans; NLP supplies
clues, not replacement token boundaries.

## Named-entity recognition and limits

WordNet 3.0 and POS ran through NLTK 3.10.3. The earlier 488-body executions
above did not run NER. The Owner subsequently installed NumPy 2.5.4 and completed
the original **22-message NER probe**, timestamped 2026-11-09 02:13:06 UTC.
Its exact outputs are preserved separately in
[the completed probe snapshot](../.codex-tmp/learner-nlp-evaluation-20261109/ner22-owner-run/review.html).
This supersedes the earlier missing-dependency statement, not the scope of the
488-body results.

Selected observations from the native-parser tokenization arm:

| Evidence ID | Actual NER output | Meaning for this experiment |
| --- | --- | --- |
| N01 / N02 | Neither `carthaginian` nor `kazak` is an entity. | This model does not solve initial culture recognition in either genuine diagnostic. WordNet separately supplies useful semantic senses for both. |
| N05 / N07 | Fixed diagnostic words `Artifact` and `Scheme` are labelled PERSON. | A named-entity label cannot itself authorize KEY. |
| N15 / Q023 | `_pTrigger` is labelled ORGANIZATION; the Treebank arm misses it. | A possible symbol clue, sensitive to tokenization; its unresolved disposition remains unchanged. |
| N16 / N17 | `Dormant Beacon Tower` and `Wet Fields` are labelled PERSON. | Display text inside existing REASON fields remains opaque; neither becomes a multiword KEY. |
| N21 / Q036 | `Steal Artifact` is labelled PERSON. | Recognition of display text does not establish a valid script symbol; the held disposition remains. |
| N22 / Q039 | `Bink Videos` is labelled PERSON. | A name clue must not split a path. This does not repair the existing path defect. |

The full 22-message outputs, both tokenization arms and whole genuine emissions
are retained; the table is illustrative, not an accuracy estimate. The derived
[entity observations](../.codex-tmp/learner-nlp-evaluation-20261109/ner22-owner-run/entity-observations.json)
extract labelled annotations from saved display text and retain that text.
They are not reconstructed runtime capture spans. The 488-body evaluator instead
reads actual NER tree objects and maps them to native byte boundaries.

The agent sandbox cannot read the newly installed NumPy files (Access denied),
although the Owner's Python process successfully used them. No reinstall or
permission change was needed. The Owner subsequently executed
[run-with-ner.py](../.codex-tmp/learner-nlp-evaluation-20261109/run-with-ner.py)
against the same frozen 488-body dataset and Round B protocol, writing separate
`with-ner/` results. The completed results have been read and independently checked:
input/protocol hashes, executed source hash, every non-NER target prediction,
entity byte spans and production guard hashes pass. No spaCy test is claimed.

### Completed 488-body NER comparison

Counts below are **new nominations at annotated target positions**, relative to
v71. They are not runtime assignments or independent accuracy measurements.

| Arm | New correct KEY nominations | New wrong literal-to-KEY nominations |
| --- | ---: | ---: |
| NER alone, with existing field protections | 0 | 506 |
| Context AND any of NER, proper-noun POS or WordNet entity sense | 0 | 0 |
| Refined context plus noun/adjective POS or underscore-symbol plausibility | 22 | 0 |

The middle arm is unchanged from its pre-NER execution at **every target**, not
only in aggregate counts. Its proper-noun test is narrower than the third arm's
noun/adjective test. These are different hypotheses; the third arm's gains are not
NER gains. The third arm still has 13 unresolved proposals, separately recorded
above; zero wrong scored nominations is not approval of every proposed field.

The 506 mistakes occur at **264 distinct bodies / five distinct diagnostic words**:
`Script` 495 positions, `Inline` seven, `Default` two, `Error` one and `Scheme` one.
Multiple positions may occur in a single body. The bodies represent 17 recent-15
variants / 81 retained occurrences, and 247 earlier category-witness variants /
116,085 retained occurrences. These scopes remain separate: the earlier witness
set is not a new historical-only holdout and its occurrences must not be added
to the recent set as independent evidence.

NER also supplies raw entity labels at two already-correct KEY positions:
`HI_fix_debug_decision` and `dynn_Targaryen`. Those are confirmations, not fixes.
It again misses both unchanged genuine `carthaginian` and `kazak` messages.

**Unscored possible clues:** `_pTrigger` is labelled ORGANIZATION in 14 distinct
bodies, and `VIET_character_001` through `VIET_character_005` each receive an entity
label in one body. These are 19 unresolved positions / six values / 231 recent-15
occurrences. They remain excluded from correctness scoring and conversion. The
context supports investigating symbol fields, but the ORGANIZATION classification
does not itself establish their CK3 role. In particular, the `_pTrigger` bodies
vary by location; they do not provide 14 distinct values in that field. This
clarifies the earlier one-example discussion without claiming new value variation.

NER labels also cover 16 protected target positions and the held `Steal Artifact`
position. The evaluator preserves them. Q005/Q036 and existing PARAM/REASON,
whole-character and full-path boundaries have not been altered. Protection here
is an explicit constraint in a nomination experiment, not evidence that the
full learner would automatically preserve those boundaries after integration.

[R01–R10: actual bodies, labels and provenance](../.codex-tmp/learner-nlp-evaluation-20261109/with-ner/assessment.html)
include both culture misses, all five wrong diagnostic words, `_pTrigger`, a
VIET character symbol and the held scheme label. The full
[comparison](../.codex-tmp/learner-nlp-evaluation-20261109/with-ner/review.html),
[counts and separated occurrence scopes](../.codex-tmp/learner-nlp-evaluation-20261109/with-ner/ner-assessment.json),
[all 19 unresolved positions](../.codex-tmp/learner-nlp-evaluation-20261109/with-ner/ner-unresolved.json)
and [verification](../.codex-tmp/learner-nlp-evaluation-20261109/with-ner/verification.json)
are retained. Input annotations are deliberately selected, not an exhaustive census
of every possible field in each message.

These are deliberately selected, previously reviewed/training-related cases.
Repeated occurrences and repeated diagnostic wording are not independent support.
The study does not estimate all-CK3 accuracy, unseen-family generalization,
production throughput, or full-model grouping/assignment changes. Timing in the
JSON is local probe timing only. No new coverage target or NLP launch gate is
introduced.

## Recommendation

**Use context and POS as bounded field-proposal clues; do not add this NLTK NER
model to automatic KEY decisions.** The completed test demonstrates value in
the culture singleton prototype and POS filtering, but no additional scored
benefit from NER. WordNet can supply supporting people/place semantics for culture
names; a context-only rule also identifies that particular field. Neither should
be presented as a general solution to names versus diagnostic wording. Do not
require every KEY to be found in WordNet or turn every named entity into KEY.

The appropriate integration point is the existing initial field-recognition stage,
before ordinary alignment freezes a singleton name as literal. Preserve existing
KEY, PARAM/REASON, full-ID and locator ownership; use the existing slot construction
and matcher. Attach the linguistic/context reasons to proposals so their source
can be reviewed. Ambiguous senses and missing dictionary entries should leave the
existing inference available rather than forcing a new type.

This completes the requested bounded NLP comparison. When implementation resumes,
apply the accepted contextual field corrections through the existing initial
recognition workflow and verify them through actual grouping/refinement on genuine
evidence, including category wording, paths and opaque fields. The two culture
prototypes establish only local field/matcher behavior. Do not require further
general NLP research for the release. No production implementation, learner build
or release selection is claimed by this report.

The reusable experiment tool is
[evaluate_nlp_clues.py](../tools/template_learning/evaluate_nlp_clues.py).
Inputs, frozen protocols, native target annotations, NLP data hashes, both rounds,
the singleton check and execution artifacts remain under
`.codex-tmp/learner-nlp-evaluation-20261109/`.
