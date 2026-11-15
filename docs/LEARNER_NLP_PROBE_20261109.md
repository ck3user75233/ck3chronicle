# TREK-17 — bounded NLP probe and exact contextual-rule proposal

**9 November NLP comparison complete:** The Owner completed NER on the same frozen 488 genuine bodies. [Results and R01–R10 examples](LEARNER_NLP_EVALUATION_20261109.md#completed-488-body-ner-comparison): zero new scored correct KEY nominations, 506 wrong literal nominations across 264 bodies/five diagnostic words; the tested context/NER combination adds no decisions. All non-NER target predictions are unchanged. Context/POS retains22 useful nominations with zero wrong scored nominations, plus separately unresolved proposals. WordNet supports the culture singleton prototype; NER misses both culture examples. Recommend bounded contextual field corrections through existing inference when implementation resumes, no automatic NER-to-KEY rule and no further general NLP launch gate. This supersedes pending-dependency/execution notes below. No new learner build or activation.

**9 November deeper NLP result:** [488-body comparison and culture singleton prototype](LEARNER_NLP_EVALUATION_20261109.md) demonstrate useful clues. Existing inference leaves either culture example literal alone; an isolated context/WordNet-guided KEY prototype passes the shared matcher on both. Context alone can also nominate that known culture field. POS filtering removes the broad context heuristic's45 observed false nominations while retaining22 useful nominations/204 recent occurrences; this is same-set development, not independent accuracy. NER remains pending NumPy. No model build/activation.

**Setup repair and new WordNet result:** The Owner successfully downloaded all
four data packages. NER then failed because NumPy was missing; the earlier setup
instructions omitted that dependency. The probe now supports an isolated
`python_dependencies` directory, checks NER initialization, reuses one chunker,
labels partial output and timestamps it. `--require-ner` fails before writing
results if NER cannot run. The prepared setup script installs NumPy into that
isolated directory rather than changing the product environment.

The corrected 22-message run now executes POS **and WordNet**, with NER still
unexecuted pending NumPy. WordNet finds `carthaginian.n.01` in `noun.person`, with
the meaning “a native or inhabitant of ancient Carthage”, plus an adjective sense.
It also finds a people/person sense for `kazak`, alongside location/language senses.
This is positive evidence that lexical semantics can supply the clue the Owner
identified. It is not yet proof of correct sense selection or learner benefit.
The earlier unavailable-WordNet statements below are execution history.

**Later Q005 clarification:** Owner requests leaving the questioned scheme field
unchanged rather than allowing multiword KEY. No KEY syntax broadening is proposed.
Q005 actually contains the single symbols `senate_influence_election` and
`senate_influence_election_desc_general`; the spaced `Steal Artifact` emission is
Q036. Hold the proposed Q005 conversion and leave the current literal formulation
unchanged pending review. Q036 also remains unchanged; PARAM is the appropriate
candidate if its display-name field is later generalized. The source trace found a
valid `steal_back_artifact` symbol and its separate localization label, but did not
identify the erroneous contract assignment or prove the gameplay cause.

9 November 2026. The Owner requests a quick empirical check before dismissing
language-processing clues. **That is worthwhile.** The earlier statement that
NLP does not directly supply the KEY/literal contract was not a sufficient reason
to defer testing useful intermediate clues. No learner build or production change
is part of this probe.

## What actually ran

NLTK **3.10.3** is already installed in the repository environment. The official
downloader was attempted with an isolated data directory; it failed fetching its
index with `WinError 10013` (socket access forbidden by the managed environment).
No elevated retry or alternate network route was attempted.

A retained English POS tagger exists at `.codex-tmp/nltk_data`. Its ZIP SHA-256 is
`6025f530624335c67d6547d44757b357b4e79bae030a0383e9887a92c1718f0b`, matching the
[official NLTK data index](https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/index.xml).
The loaded JSON files were compared byte-for-byte against that authenticated ZIP.
This allowed a useful partial test immediately.

The probe uses **22 genuine unchanged messages**: both retained culture messages
and 20 representatives from the existing latest-15 review. It preserves lowercase
`carthaginian` and `kazak`; it does not improve results by capitalizing or rewriting
the emissions. The historical source hash and all representative emission spans
were checked. Two tokenization arms were tried: NLTK's Treebank tokenizer and the
retained v71 parser's actual token pieces. This tests clue quality without changing
capture boundaries, training or assignments.

| Genuine word/context | POS prediction with parser pieces | Interpretation |
| --- | --- | --- |
| `carthaginian` after `Culture missing localization for` | JJ: adjective | Not recognized as a proper noun by this test. That does not mean it is diagnostic wording; people/culture terms can function adjectivally. |
| `kazak` in the same formulation | NN: common noun | Same broad grammatical class as many ordinary diagnostic words. |
| `senate_influence_election` | NN | A useful grammatical clue, not a specific entity/symbol classification. |
| `senate_influence_election_desc_general` | JJ | Mod symbols can receive unexpected English grammar labels. |
| `icon`, `illustration`, `generic_material_wood` | NN | Noun classification alone does not resolve the contract role. |
| literal `Default`, `Script`, `Duplicate` | NNP: proper noun | A rule equating proper nouns to KEY would misclassify diagnostic wording. |
| `missing`, `has`, `for`, `not` in sampled contexts | VBG, VBZ, IN, RB respectively | Potentially useful evidence about sentence structure and function words. |
| `Nikaea`, `Azysia` inside existing REASON | NNP | Recognizing a name must not split an existing opaque field. |

Treebank tokenization sometimes kept an opening single quote attached to a name;
the parser-piece arm avoided that particular problem. The culture observations
above were the same in both arms. Neither arm is a trained CK3 NLP model.

[Numbered output N01–N22](../.codex-tmp/learner-nltk-probe-20261109/review.html),
[all native inputs, provenance and predictions](../.codex-tmp/learner-nltk-probe-20261109/inputs.json),
and [execution scope](../.codex-tmp/learner-nltk-probe-20261109/summary.json) are
retained. The sample is purposive and tiny; it is not independent accuracy evidence.

**WordNet and named-entity recognition were not executed.** Their corpora/models
are missing. This POS result cannot rule either out, and it is not a spaCy test.
The practical result is: POS supplies some useful role clues but is insufficient
alone to identify KEY positions. Complete the same bounded WordNet/NER probe
before deciding whether those clues merit a small learner integration experiment.

## What the proposed “generic field” means

It is a **handwritten context rule**, using the existing owner-rule mechanism.
It hard-codes a diagnostic's stable wording and the field position, **not the
observed identifier values**. It is not a claim that the learner has understood
the English meaning of `carthaginian`.

For culture, the rule is:

```text
Culture missing localization for <KEY>
```

Match that complete diagnostic form, preserve its leading/trailing native
whitespace and literal prefix, and mark the terminal single identifier-shaped
span as KEY using the shared KEY syntax/boundaries. There is no list containing
`carthaginian` or `kazak`, no capitalization prerequisite and no need for two
different observed values. A multiword or malformed suffix does not silently
become a KEY. Applicability comes from the complete message form; the proposed
rule does not need an additional emitter whitelist.

The existing implementation already has strict `line_sequence` field declarations
with `slot_type: KEY` for comparable singleton positions, such as compare-trigger
identifiers. The proposal uses that field-recognition path before ordinary
alignment. It must keep the field intact during subsequent inference and export.
`retain_key` is the distinct preservation requirement after recognition, not the
initial-recognition mechanism.

There are two separate obligations: recognize this position when the diagnostic
is present, and retain the approved generic definition when a new training cohort
does not contain the diagnostic at all. A field recognizer alone cannot create an
unseen template. Generic-definition retention through the existing incremental
workflow must therefore be verified separately; adding a particular historical
culture value to training is not a substitute.

## Exact proposed scope

These are **13 current diagnostic forms**, identified against immutable v71.
They describe a proposed bounded correction, not changed definitions. Any eventual
new template identities will differ. Genuine examples and full assignments are
in the Q-numbered review; surrounding captures and wording stay as specified.

| Review / observed emitter | Current v71 template ID | Exact field position(s) proposed as KEY |
| --- | --- | --- |
| Culture / `culture_template.cpp` | `5886c0a06806f1a35b2825f4` | Terminal identifier in `Culture missing localization for <KEY>`. V71 already has this meaning with its current corpus; the proposal makes initial recognition explicit and requires preservation. |
| Q001 / `men_at_arms_type.cpp` | `53cba606d6324000618eb957` | All three quoted positions in `Found both '<KEY>' and '<KEY>' properties, '<KEY>' … is ignored.` Existing following value KEY and file/line LOCATORs remain. |
| Q002 / `activity_type.cpp` | `6b7c35e7439e131cbe23d033` | Category name in `Failed to pick default activity option for category '<KEY>' for scope:`. Existing whole character and markup PARAM remain. |
| Q004 / `opinion_modifier.cpp` | `2632fcee1b54d22454eed51b` | Modifier name in `Decaying modifier '<KEY>' should have a duration or monthly_change!`. |
| Q005 / `scheme_type.cpp` | `9c92e2d13bc25a7bfc8f8c95` | Both names in `Scheme '<KEY>' does not have a '<KEY>' scripted`. |
| Q006 / `activity_intent.cpp` | `8f09b3ce9b6a1d08af12ea10` | Intent name in `Activity intent '<KEY>' has a target trigger but no target score or ai_targets, the AI will be unable to pick targets`. |
| Q007 / `activity_type.cpp` | `9b52b5824afc5000a1e28178` | First quote in `Default intent '<KEY>' should be in the 'intents' list too, near …`. The fixed `'intents'` wording is outside this proposal. |
| Q010 / `character_interaction.cpp` | `9ac186d53379c9d172dce04f` | Three quoted ai_* positions in `…: '<KEY>' added, but no '<KEY>' or '<KEY>', won't be used`. |
| Q011 / `character_interaction.cpp` | `db5e7ccf6ac704933edf46bf` | Three quoted ai_* positions in `…: '<KEY>' or '<KEY>' scripted, but no '<KEY>', won't be used`. |
| Q015 / `decision_type.cpp` | `4b2c294136c5664693ee7dca` | First two quoted ai_* positions in `… has '<KEY>'/'<KEY>' set despite having 'ai_goal = yes' set. This does nothing`. The whole `ai_goal = yes` expression remains literal. |
| Q016 / `decision_type.cpp` | `e1d5cc0e30aae387712b6257` | Both quoted ai_* positions in `… has '<KEY>'/'<KEY>' that's negative or unset. Setting to 0 instead`. |
| Q019 / `game_rules.cpp` | `262fd52ed804c470ae5f2d99` | Both names in `Default setting '<KEY>' defined for rule '<KEY>' not found`. |
| Q034 / `pdxassetutil.cpp` | `ffc9252cd84cc00d5c944ab2` | Bare asset name in `Duplicate texture '<KEY>' found (current path '<LOCATOR>', previous path '<LOCATOR>')`. Both complete paths remain LOCATOR; this overrides filename-only inference only in the named asset position. |

The intent and game-rule rows are explicit proposed extensions based on the
reviewed context principle, not claims of prior per-template Owner acceptance.
The Owner has specifically accepted the named icon/category/senate/ai/texture
meanings. This proposal is not a blanket rule making every noun, quote or underscore
token a KEY. Existing effect/trigger identifier fields and their unquoted category
wording are not changed. REASON/PARAM interiors, whole character fields, paths,
`_pTrigger`, who/target and the empty artifact field are not internally reclassified
by this proposal.

## Setting up the remaining NLTK data

NLTK's code and its data are separate installations. The code is already present;
the missing pieces are the WordNet corpus and named-entity model/word list. The
retained tagger works, but downloading it into the same isolated data folder makes
the probe self-contained. Use individual packages rather than `all`, following
the [NLTK data installation instructions](https://www.nltk.org/data.html).

From an ordinary network-enabled PowerShell at the repository root:

```powershell
.\.venv\Scripts\python.exe -m nltk.downloader -d .codex-tmp\learner-nltk-probe-20261109\nltk_data wordnet averaged_perceptron_tagger_eng maxent_ne_chunker_tab words
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: --no-deps --target .codex-tmp\learner-nltk-probe-20261109\python_dependencies numpy
.\.venv\Scripts\python.exe -B .codex-tmp\learner-nltk-probe-20261109\probe.py --require-ner
```

Or run the prepared
[download-and-probe script](../.codex-tmp/learner-nltk-probe-20261109/download-data-and-probe.ps1).
It writes only to the isolated probe directory and runs no learner build. The probe
adds that data directory to `nltk.data.path` for its own process, so no system-wide
environment change is needed. The script requires a terminal permitted to access
the network; the current managed execution environment rejected that access.

The packages provide:

- `wordnet`: senses and semantic relations; test whether people/culture senses
  distinguish the observed terms from diagnostic vocabulary.
- `averaged_perceptron_tagger_eng`: grammatical-role predictions required by NER.
- `maxent_ne_chunker_tab` and `words`: NLTK's named-entity model and its word list.

No Punkt download is needed for the two tokenization routes used here. NER's
[documented interface](https://www.nltk.org/api/nltk.chunk.ne_chunk.html) takes
tagged tokens; [POS tagging](https://www.nltk.org/api/nltk.tag.pos_tag.html) supplies
those tags. A later spaCy test would be a distinct experiment with its own model,
not a result established by this NLTK probe.

After the data is available, rerun these same native inputs first. Inspect positive
clues for true names, false entity clues on diagnostic wording, missed mod symbols
and opaque-boundary conflicts. If the clues help, the next small experiment should
feed them into proposal generation while retaining exact parser spans and existing
contract checks. That would test actual learner benefit; the current probe only
tests availability and usefulness of the linguistic signals.
