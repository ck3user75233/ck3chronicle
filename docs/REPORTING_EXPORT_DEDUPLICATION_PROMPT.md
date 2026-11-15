# Remove duplicate diagnostic content from analytical reports

Recipient: Data Intelligence / Reporting  
Prepared for owner issuance: 13 October 2026  
Related assignment: [Incremental learning from the reviewed CK3 starts](LEARNER_REVIEW_SHARDS_INCREMENTAL_PROMPT.md)

Implement a reporting fix so that an analytical report contains each distinct diagnostic once, its occurrence count, and the relevant source/context. Report the requested findings rather than serializing the internal structures used to assemble them.

## Owner requirement

There is no reason for an analytical report to repeat identical diagnostic content under different headings. Group membership does not justify copying that content. Remove unrequested membership lists and duplicate representations of the selected Run entirely. Do not preserve the unwanted output as an optional exhaustive export or replace it with another elaborate representation.

This assignment concerns analytical report content. It is not a request to explain learner inference or template formation.

Read the repository AGENTS.md, current project status/handoff and Reporting specifications before implementation. Preserve unrelated work. Use existing CLI, analysis, presentation and public-handler components; do not create a parallel report generator.

## Demonstrated defect

The native frequent-report export for Run `20261012-Z1OQUS`, requested with a ten-record limit and history disabled, is 52,744,617 bytes. It contains 3,444 distinct classified diagnostic identities serialized 46,694 times. Redundant identity-string copies beyond the first consume 44,186,423 bytes. The ten detailed records themselves occupy only 508,653 on-disk bytes.

SQL occurrence aggregation is already working. The defect is in report construction/export: complete equality identities are copied into emitter, template, referenced-file and candidate-file membership lists; rollups are repeated at selected-Run, per-Run-window and aggregate-window levels. Selected detail rows are also repeated inside the window. Do not alter ingestion or SQL deduplication to solve this.

Read the [investigation](../.codex-tmp/cascade-investigation-20261013/report.html) and [quantitative measurements](../.codex-tmp/cascade-investigation-20261013/size-audit.json). The owner's requirement above supersedes the investigation's earlier suggestion of optional exhaustive membership exports.

## Required report behavior

1. Emit each distinct diagnostic once, with its occurrence count and relevant source/context. Preserve distinctions in the existing diagnostic identity, including materially different call stacks or locations; do not merge records merely because their opening message is the same.
2. A top-ten request must return ten diagnostic entries when at least ten match. Preserve whole-query totals and disclose omitted record counts, but do not leak the other identities through rollup membership lists. In this genuine case, the selection has 3,444 records, ten displayed and 3,434 omitted.
3. Remove duplicated message/identity payloads, unrequested contributor lists, repeated selected-Run sections, internal equality serializations and internal traversal telemetry from analytical output. Preserve useful coverage limitations and concise provenance sufficient to understand the result. A compact JSON encoding of the same redundant structures is not a fix.
4. Keep requested aggregate findings as aggregate findings: a group label and its counts do not need embedded copies of its member diagnostics. Do not add membership structures where the question does not request them.
5. When history is disabled, represent the selected Run once. When history is requested, present each diagnostic's content once and its relevant per-Run counts/comparison findings without repeating that content for every Run or report section. Preserve the distinction between diagnostic identity and observed Run occurrence.
6. Human-readable and machine-readable outputs must describe the same selected findings and limits. Machine-readable metadata may support reproducibility, but must not smuggle in unrelated analytical datasets or internal processing traces.
7. Preserve complete messages, meaningful source choices and relevant excerpts. Removing redundancy must not discard the context needed to investigate a displayed error. Reuse the existing source-search and load-order rules.

The requirement applies to analytical reports generally, not only the previously generated composite handoff. Implement the fix in the product CLI/report path. Changing an ignored helper or compressing its output is insufficient.

## Owning code and compatibility

Start with `src/ck3chronicle/reporting/analysis.py` (`identity_key`, rollups, per-Run construction and result projection), `reporting/cli.py` (serialization) and `reporting/presentation.py` (rendering). Internal full-equality keys may remain useful for computation; they are not a reason to expose repeated content in reports.

Check current report consumers and update the owning serializers/renderers together. Document the changed external JSON shape and adjust repository consumers that rely on it. Do not change public-handler storage contracts or historical diagnostic identity unnecessarily.

Keep selection and aggregation correct. Source-content/resolution filters and source-based aggregations may need full evaluation before limiting results. Removing their redundant serialization does not authorize changing their analytical meaning.

Backtick source resolution and suspected-cascade detection are separate findings, not additions to this implementation assignment. Model learning belongs to the linked Learner assignment.

## Verification and delivery

Use genuine stored records through the public handler and the product CLI. Pin the original Run `20261012-Z1OQUS`; do not substitute `latest`. Use the original native export and the smaller delivered [agent report](../.codex-tmp/run-Z1OQUS-fix-evidence-20261013/agent-report.json) as evidence, not as an instruction to preserve their complete schema.

Verify that the corrected frequent top-ten report preserves ranking, counts, full messages and relevant source/context; emits each selected diagnostic once; discloses the full totals and omitted count; and contains neither hidden full-population membership payloads nor duplicated selected-Run content. Check corresponding human output. Where current stored evidence supports history, verify that counts remain available without repeated diagnostic bodies. Follow the repository's genuine-evidence verification policy; do not invent histories or mock diagnostic counts.

Measure the resulting bytes and identify what remains in the export. The acceptance criterion is the requested content without duplication, not an arbitrary size target. Explain any residual repeated message-bearing structures and remove those that serve no requested result.

Deliver the product fix, genuine before/after CLI artifacts, a concise account of the external report-shape change and updated relevant documentation. Keep runtime evidence ignored. Record any service/package incompatibility accurately; a reporting fix does not authorize an unrelated production cutover or service restart. Do not claim success from an offline custom export alone.
