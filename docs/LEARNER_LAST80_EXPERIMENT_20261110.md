# CK3 1.20 recent-Run release comparison — reissued 10 November2026

**Current release:** the accepted corrections have now been built and verified in v74.
[Final delivery and same recent-80 results](LEARNER_V74_DELIVERY_20261110.md).
The audit/prior-candidate findings below describe their dated stage; pending-build
statements are superseded by that delivery. No historical coverage gate.

The recent-80 candidate substantially improves coverage over pinned production: review falls from 15.02956% to 0.00295% of diagnostic units. There are zero template no-matches on these80 inputs; the133 remaining review units are parser-recovery failures, representing8 distinct header-free bodies.

This reissue evaluates the frozen recent80 complete original logs (17 October–9 November2026) only. All production records pin4ac4; the candidate is66ed. The older-version/historical comparison and59 older regression examples are discarded from this release assessment. They are not current failures, required fixes or release gates.

Associated protected debug logs explicitly identify21 inputs as CK3 1.20.1.1 and55 as1.20.1.2; four have no confirmed version observation. No version is inferred from date alone.

| Same recent80 logs | Pinned production4ac4 | Candidate66ed |
|---|---:|---:|
| Complete selected | 3,527,999 (78.15549%) | 4,497,751 (99.63833%) |
| Provisional (stored) | 307,632 (6.81495%) | 16,193 (0.35872%) |
| Template no-match | 677,851 (15.01638%) | 0 (0.00000%) |
| Parser recovery unresolved | 595 (0.01318%) | 133 (0.00295%) |
| Total sent to review | 678,446 (15.02956%) | 133 (0.00295%) |

Denominator: 4,514,077 observed diagnostic units in each evaluation. Provisional assignments are stored, not sent to the review shard. For template no-match divided by recovered messages specifically, production is15.01836% and candidate0%.

Source emissions retained for review: production671,115 /4,485,215 (14.96283%), candidate133 /4,485,215 (0.00297%). All133 candidate unresolved spans authenticate to original logs and are distinct source emissions. These are occurrence percentages, not shard-byte percentages.

Net changes:969,752 more complete assignments;291,439 fewer provisional assignments;677,851 fewer template no-matches;462 fewer parser-recovery failures. These are net totals, not paired message-level transition counts.

Candidate distinct contextual records:97,933 complete and159 provisional; no unmatched records. The133 recovery occurrences reduce to8 distinct bodies. Production aggregate-record counts are not directly comparable to those contextual-record counts.

## Revised recommendation

Proceed with the recent80 model as the release base. There is no coverage reason in this evidence to restore older templates or add older training logs. Complete the established semantic corrections demonstrated on recent inputs, then validate and pin the final package for receiving. F002 still needs its whole-expression PARAM preserved; this is supported by the recent80 comparison. The earlier mixed-scope field list is not automatically a current release requirement.

These80 logs were also used for learning: the figures measure training coverage, not independent accuracy or a promised future unmatched rate. Production figures are actual public stored ingestion counters; candidate figures are actual immutable offline assignments and authenticated review-routing projections. Installed candidate ingestion and named consumer receipt are not claimed. No package was rebuilt, activated or used to rewrite historical Runs.

## Exact retained artifacts

- Runtime package: `66edc23d26ed5f03d40cae4d`; external manifest `7c896b9e312b0075908f66194e2f345387fd86e7b8339046f85ebf0925e5de15`.
- Learner release: `d7c267793bff90f966d30d51dcbba8174667d1296117c9607e8705b3554298ba`; external manifest `3c5fdbeee0a8cdcc5e68a951509b4bad8cb46c52015b04dd9d5abe2581035d33`.
- Input inventory SHA-256: `20c7a5ca3e9c2e7e5f8d9bfc0a7003cb3819e3c0ff91b9a751e26a981c393482`.
- Machine comparison and decision: `.codex-tmp/learner-last80-20261110/production-comparison.json` and `release-decision.json`.
- Exact per-Run counts, source hashes and version observations are retained alongside this report.
