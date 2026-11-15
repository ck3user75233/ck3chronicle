# TREK-17: precise corrections and bounded Owner review

**Current Owner follow-up (8 November):** [Consolidated comments, corrections and remaining actions](LEARNER_OWNER_FOLLOWUPS_20261108.md) supersede conflicting conclusions below. No new build now. The raw quote-counterexample argument is withdrawn; existing REASON/PARAM spans are excluded. Culture KEY meaning is settled, but the recorded veto does not itself preserve a generic definition. Historical sample additions and the unbuilt 130-input proposal are not established necessities or approved corpus decisions.

This is the requested **pre-implementation confirmation**, following the Owner's character, localization, quote-hypothesis, duplicate-event and training-corpus questions. No learner source, owner-rule JSON, immutable package, training selection or production selection has been changed. Diagnostic probes are labelled below. The [review index](../.codex-tmp/learner-owner-review-20261108/review/index.html) puts the two literal corrections first and links all genuine examples and exact input inventories.

## 1. The two precise local literal corrections

The current successor is `253f0e2c83778973001a5d7d`, manifest `db944f405c5592d03914cef0efb4474ae499222d38ae36e5f03ab2345ac3efb7`. Both definitions already combine these observed categories into a single KEY position. The proposed change removes that category field and represents its observed spellings as local literal alternatives; actual identifiers remain fields.

**Correction 1 — `pdx_persistent_reader.cpp`, definition `9213cd5683ac7ebcd059ab43`:**

```text
Before: Inline scripted <KEY> '<KEY>' is only allowed in '<LOCATOR>': <KEY>, {line:|near line:} <LOCATOR>
After:  Inline scripted {effect|trigger} '<KEY>' is only allowed in '<LOCATOR>': <KEY>, {line:|near line:} <LOCATOR>
```

Only the first KEY, currently `effect` or `trigger`, becomes literal. The quoted identifier and its repeated occurrence later in the message remain KEY. The allowed-file path, line, and enclosing original-file wrapper retain their existing LOCATORs. Genuine examples are `faction_demand_counter_offer_co_rule_start_diarchy_effect` and `faction_target_can_attempt_to_bribe_with_co_emperorship_trigger` in `events/factions/faction_demands.txt`. Existing comparison evidence contains **five distinct records / five occurrences**: four effect, one trigger.

**Correction 2 — `jomini_script_system.cpp`, definition `87affa386c3d7a267e22a6ec`:**

```text
Before: Error: Failed to fetch a valid <KEY> '<KEY>'
After:  Error: Failed to fetch a valid {culture|faith|dynasty} '<KEY>'
```

Only the first KEY, currently `culture`, `faith` or `dynasty`, becomes literal. Actual object names—genuine examples include `abkhaz`, `ashari` and `dynn_Targaryen`—remain KEY. The surrounding script-error envelope, complete file/line locations, trace PARAMs and native whitespace remain intact. Existing comparison evidence contains **240 distinct contextual records / 116,078 occurrences**: 115,228 October occurrences and 850 November occurrences; one record appears in both scopes.

**Anticipated impact:** one fewer category KEY slot in each affected assignment, corresponding literal-choice selections, and changed template/contract identities and field positions. Exact rendered text, named identifiers, other capture boundaries, occurrence accounting and observed assignment statuses should remain unchanged. Category alternatives must remain distinguishable in diagnostic identity; the change must not collapse a culture error into a faith error. This also narrows matching from an arbitrary KEY-shaped category to the observed alternatives. Future unobserved categories may become no-match until reviewed; zero loss on the current examples would not establish universal coverage.

These are expected outcomes to verify through the existing incremental workflow after this review, **not claimed results of a correction already implemented**. A corrected package would receive a new immutable identity. [Exact original assignments and genuine examples](../.codex-tmp/learner-owner-review-20261108/review/index.html#correction-1) are directly accessible rather than buried in the broad comparison.

## 2. Character full-ID failure: confirmed and diagnosed

The established type is **`CHARACTER_FULL_ID`**. Both Owner examples should occupy one complete opaque field:

```text
Hywel Morgannwg of d_deheubarth (Internal ID: 13987 - Historical ID 159109)
Bega of Ireland of d_laamp_RICE_saint_bega (Internal ID: 15771 - Historical ID RICE_irish_002)
```

The immediate defect is the **missing `character.cpp` personal-tenet emitter context** in the existing `character-full-id` declaration. `FullIdRules.inspect` first restricts recognition to declared source/prefix/guard/suffix contexts. The shared `Internal ID` structure works for these names, including Bega's earlier `of Ireland`; it is never reached for this undeclared emitter. This is an applicability gap, not a reason to parse the name into separate identifiers or to weaken its complete-field meaning.

Actual successor behavior differs between the examples: Hywel receives a supported split-field definition, while Bega is retained as an entirely literal provisional definition. The supported definition has three training messages, with this recorded empirical support:

| Position inferred as KEY | Actual observed values |
| --- | --- |
| First name token | `Alexandru`, `DrogO_n`, `Hywel` |
| Second name token | `Râui`, `Drakgo`, `Morgannwg` |
| Token after terminal `of` | `c_giurgiu`, `c_sertar`, `d_deheubarth` |

Each position has three distinct values and one raw token per member. That explains the mechanical KEY choice **within that particular three-message cluster**, but it does not justify interpreting name fragments as identifiers. The names of different lengths are outside that cluster: Bega and `Do_seon Gyeongju Kim` are separate singleton provisional definitions, also with the different literal maximum-tenet count. Thus the selected three-member field evidence never sees their longer name spans. Current ordinary inference prefers KEY for those aligned single-token positions; it does not automatically reopen the whole name span as PARAM because a different cluster contains more tokens.

The correct bounded repair is to apply the established complete-character structure before ordinary name-token alignment. A diagnostic **in-memory** addition of this exact emitter context, using the unchanged existing `FullIdRules`, captures all **seven distinct personal-tenet character references** found in the latest 15 genuine logs as complete fields. This includes both Owner examples, the other three training witnesses and two further recent names. No rule file or model was modified by that probe; it is not a rebuilt-model regression test.

Recommended shape:

```text
Cannot add new personal tenet <KEY> to <CHARACTER_FULL_ID>: they already have …
```

The tenet/count fields remain subject to their own evidence. A singleton may remain provisional even after its declared full-ID capture is corrected. Replacing the name with several PARAMs would preserve the fragmentation and is not the proposed repair. [All actual assignments, complete proposed captures and original three-record field evidence](../.codex-tmp/learner-owner-review-20261108/review/characters.html) are retained. This finding strengthens the earlier personal-tenet follow-up: the current successor should not be treated as semantically complete.

## 3. `pdx_locstring.cpp`: why the reported key is PARAM

There are genuine multi-word values. The latest 15 logs contain:

```text
Key is missing localization: Green Turbans Rebellion
Key is missing localization: Green
Key is missing localization: game_concept_chapter_standings
```

`Green Turbans Rebellion` occurs **seven times** in this bounded sample. Across the family there are 22 distinct emission bodies / 1,101 occurrences. The text saying “Key” is insufficient to conclude the emitted value always conforms to the learner's single-identifier syntax.

The current PARAM is **explicitly declared**, not the result of a failed lexical KEY check: the `missing-localization-display` rule captures the entire reported display field through the native line ending as PARAM, including single-word members. Its recorded authority is the Owner's 4 October implementation authorization following the residual survey. [Current inference reference](LEARNER_INFERENCE_RULES.md) documents that boundary. Consequently `Green` and `game_concept_chapter_standings` are also PARAM in this particular field. Splitting single-token and multi-word members into different types would change that existing whole-field policy; it is not a straightforward bug fix to the KEY tokenizer. Recommend retaining the complete-field policy unless the Owner now wants that meaning revised. [Actual assignments and provenance](../.codex-tmp/learner-owner-review-20261108/other-target-assignments.json).

## 4. `_pTrigger` and `intent_longbow_relax`

The Owner's conclusion about missing **value variation** is correct, with a counting clarification:

- The successor's `jomini_onaction.cpp` definition has **14 distinct messages / 56 training occurrences**, all with the same quoted `_pTrigger`. Their locations/traces vary, not that token. The latest 15 contain the same 14 messages / 196 occurrences. It is legitimate for `_pTrigger` to remain literal under current empirical inference.
- The `intent_longbow_relax` definition has **two distinct messages / eight training occurrences**, at lines 363 and 369. The intent value is the same in both; latest-15 counts are two messages / 30 occurrences. The changing locations support those fields, but do not establish a variable intent-name position.

Additional occurrences of the same value do not change this. A different value in a compatible formulation can supply the missing evidence; a future update is not guaranteed merely by more logs. No singleton-KEY rule has been installed.

## 5. Quoted underscore hypothesis: latest 15 only

The bound is the **15 newest stored Runs by the public API's processing order**, frozen for this review: TLUT2E, C4K8GL, 7ZSIDW, SUXSTE, EXI6SX, L1YTSK, KWUPWT, 8YXA88, ONUZ8Y, BJX2MU, F0GF4T, FTNWYC, QKFJ6B, CFPQRG and D4X30D. Their full IDs, protected paths and SHA-256 hashes are in the [exact inventory](../.codex-tmp/learner-owner-review-20261108/latest15-input-inventory.json). All 15 protected files authenticate to their stored Run hashes; paired debug logs explicitly report **CK3 1.20.1.2**. This examines **793,270 complete emissions / 206,525,487 input bytes**. No other raw error logs were scanned for this hypothesis.

Quote boundaries use the existing parser's raw pieces and the owning conservative quote-pair helper. Counts below are distinct **emission-body/quote-position** combinations and actual occurrences, not unique identifiers or independently certified semantics.

| Observed quote category | Distinct positions | Occurrences |
| --- | ---: | ---: |
| All unambiguously paired single-quote interiors | 21,287 | 512,884 |
| Exactly one raw token containing `_` | 14,921 | 81,282 |
| Narrower underscore token consisting only of word characters | 14,668 | 80,112 |
| Interiors containing whitespace | 61 | 220 |

The helper abstains on **587 distinct emission bodies / 4,163 occurrences** because quote framing is ambiguous, nested, unmatched or multiline. These are visible limits, not discarded counterexamples or successful KEY classifications. The inventory includes such abstentions for Owner inspection.

**A genuine mixed field was found even for the narrower word-character hypothesis:**

```text
pdx_data_localize.cpp:
Data error in loc string 'building_MA_palace_palermo1'
Data error in loc string 'building_MA_palace_palermo2'
Data error in loc string 'Thinking of the past at Beigu Pavilion'
```

With exactly the same outside-quote wording, this field contains **33 distinct underscore-token values / 720 occurrences**, and the **seven-word phrase above / one occurrence**. The underscore string itself is still a single token; the counterexample is to declaring this entire quoted position universally KEY based on some underscore-shaped members. It is the variable-length quoted formulation the Owner asked us to check for.

The broader “one raw token containing underscore” rule additionally reaches genuine filenames such as quoted `nalanda_university.dds`, which require LOCATOR precedence. That filename is outside the narrower word-characters-only subset. Quotation and underscore spelling cannot override already owned full-ID, location, PARAM or REASON content.

**Recommendation: do not add the universal rule to `owner_rules.json`.** Retain this as a hypothesis with concrete exceptions. A future rule restricted to a particular diagnostic position would need the Owner's review of these exceptions and preservation of existing opaque-field ownership. The scan does not claim to identify every semantic gap unaided. [Counterexamples, all quote families and full native evidence for review](../.codex-tmp/learner-owner-review-20261108/review/quotes.html).

## 6. Duplicated-event Location A/B format

Yes, these are a real unsupported multiline envelope. The learner currently has no view of them as complete recovered messages: parser `ck3-lossless-v1.8` returns **`no supported individual-message structure established`**. Its envelope recognizer handles known single-line, script-error, stack and selected other structures, but not this duplicate-event A/B block. Adding only a learned definition cannot fix a failure that prevents the message reaching the learner.

The latest 15 contain **22 distinct bodies / 104 occurrences**, all unresolved. `british_flavor.2` and `.3` each occur 15 times; the genuine retained emissions include the final `If this is intentional for modding…` line in both examples. The pasted second block omits that line, but this review does not invent a tail-free evidence case.

Recommended repair: recognize one complete duplicate-event diagnostic, preserving the event identifier, override priority, labelled Location A and Location B, both full file/line/trace sections and the observed guidance tail. Then let the existing learner process those recovered complete messages. This is a parser change requiring a new parser identity and downstream genuine verification; unresolved fragments must not be passed off as new training messages. [Exact bodies, original timestamps/spans and current recovery outcomes](../.codex-tmp/learner-owner-review-20261108/review/duplicate-events.html).

## 7. Which inputs trained the successor, and the proposed latest 50

The pinned successor used **84 unique complete `error.log` inputs**, not 83. It is important to distinguish an input file from a current-database Run ID. Public hash lookups identify 11 of those inputs in the current database; the inherited historical 73 have no matching current Run record. Their exact file identities remain available and are not replaced with invented Run IDs.

| Current training portion | Exact membership |
| --- | --- |
| Historical 73 | Inherited original 73 complete files, retained in the 3 October inventory; [all 73 hashes, source references and exact training paths](../.codex-tmp/learner-owner-review-20261108/review/current84.html). |
| Frozen October seven | `20261012-S09NTR`, `20261012-Z1OQUS`, `20261012-7YAQCI`, `20261013-YKKUEA`, `20261014-Y596S4`, `20261014-0ZU471`, `20261014-1R5NU5`. |
| November four | `20261106-8YXA88`, `20261106-KWUPWT`, `20261106-L1YTSK`, `20261106-EXI6SX`. |

This is 879,972,795 bytes. V64 itself used 80 (73 + seven). The later attempted 85-input build included SUXSTE and was rejected for a concrete travel-template competition regression; the delivered 84 excludes SUXSTE only from training while retaining its review/evaluation. None of these pinned inventories is an 83-input release.

**I recommend the Owner's latest-50 direction for the next candidate**, with the old evidence retained for regression comparison. A concrete [proposed latest-50 manifest](../.codex-tmp/learner-owner-review-20261108/review/proposed50.html) is prepared: newest public processing order from **20261107-TLUT2E through 20261023-IN8NX2**. All 50 named protected paths currently exist. Only four overlap the delivered 84; the other 46 would be new training inputs. The latest 15 were hash/version checked as described above; the other 35 were inspected as metadata/path availability only, with their versions and content not newly verified in this bounded review. No 50-input build or corpus registration has occurred.

This changes the evidence mix, not a numeric recency weight. The learner groups distinct native records and excludes exact repetitions from independent support; it has no “more recent log gets more weight” coefficient. Retiring historical training inputs changes which formulations and distinct values are available. Repeated recent occurrences alone cannot establish KEY variation or semantic correctness. The new corpus must therefore be built and compared before selection; the old 84-input result does not validate it.

The latest-50 proposal includes SUXSTE, so its known travel-template competition defect cannot be hidden by changing the corpus. Retain that exact regression witness when evaluating the next candidate. Older evidence used for regression, and these latest-15 examples already reviewed, are not independent accuracy evidence. No historical Run needs re-ingestion or rewriting to make this comparison.

## Next action and verification boundary

The two local literal changes are now precise and reviewable before implementation, as requested. The character applicability defect, the existing missing-localization PARAM declaration, lack of `_pTrigger`/intent value variation, quote counterexample, duplicate-event parser gap and exact corpus proposal are separately documented rather than folded into an unexplained rule change.

After the Owner's review, use the existing owning workflow for approved corrections and the selected corpus, retain a new immutable executable/package identity, and verify genuine changed assignments, reconstruction, status, grouping and downstream contract compatibility. This review does not install a universal quoted-key rule, activate a candidate, reset a database or rewrite historical Runs. Pipeline/Reporting's existing receiving obligations remain on TREK-17; the successor's earlier semantic-suitability claim remains qualified.

Recorded on TREK-17 as **CMT-349**, with checkpoint **CMT-350**. [Verification](../.codex-tmp/learner-owner-review-20261108/verification.json) confirms unchanged authoring/production pins and checked report links. Browser rendering remains unverified.
