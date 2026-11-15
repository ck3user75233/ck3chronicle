# Measured repository file inventory — 12 November 2026

This supersedes static active/dead labels. Every row is repository Python code in src/tools/packaging; tests and vendored/archived payloads are outside this denominator. Exact artifact functions are linked to current source only after matching hashes. Hashes establish identity, not activity. Function/code entry may include class bodies and comprehensions; module-only execution means import/entry execution without observed named function work. Unobserved is not obsolete. Failed attempts remain labelled in raw process evidence.

Counts: {'function/code entry observed': 87, 'not observed in measured workflows': 119, 'module execution only observed': 7}.

Raw per-function/process/exit evidence: `.codex-tmp/runtime-audit-20261112/runtime-functions.json`; original cProfile caller edges and all-thread entry evidence: `profiles/*.json` and `live-profiles/*.json`.

| Repository file | Observation | Workflows | Entered functions/code objects |
|---|---|---|---|
| `packaging/windows/build.py` | function/code entry observed | windows-assembly | 8 |
| `packaging/windows/external_check.py` | not observed in measured workflows |  | 0 |
| `packaging/windows/launcher.py` | not observed in measured workflows |  | 0 |
| `packaging/windows/setup_gui_backend.py` | not observed in measured workflows |  | 0 |
| `packaging/windows/startup.py` | function/code entry observed | natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-start, natural-status, natural-watcher | 20 |
| `src/ck3chronicle/__init__.py` | module execution only observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, learner-create, learner-register, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 1 |
| `src/ck3chronicle/cli.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 37 |
| `src/ck3chronicle/command_envelope.py` | not observed in measured workflows |  | 0 |
| `src/ck3chronicle/config.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 16 |
| `src/ck3chronicle/decoder.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, model-register, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 17 |
| `src/ck3chronicle/doctor.py` | not observed in measured workflows |  | 0 |
| `src/ck3chronicle/exit_observer.py` | function/code entry observed | natural-maintenance, natural-observer, natural-register, natural-remove, natural-start, natural-status, natural-watcher | 19 |
| `src/ck3chronicle/harvester.py` | function/code entry observed | handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-setup, natural-start, natural-status, natural-watcher, query-stop, setup-first, setup-repeat | 36 |
| `src/ck3chronicle/journal.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 15 |
| `src/ck3chronicle/pipeline/__init__.py` | module execution only observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 1 |
| `src/ck3chronicle/pipeline/aggregation.py` | function/code entry observed | ingest-capture, ingest-deduplicate, natural-handler, natural-watcher | 8 |
| `src/ck3chronicle/pipeline/bindings.py` | function/code entry observed | handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 2 |
| `src/ck3chronicle/pipeline/capture_access.py` | function/code entry observed | ingest-capture, ingest-deduplicate, natural-handler, natural-watcher | 6 |
| `src/ck3chronicle/pipeline/catalog.py` | function/code entry observed | handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 11 |
| `src/ck3chronicle/pipeline/classifier.py` | function/code entry observed | handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 12 |
| `src/ck3chronicle/pipeline/contracts.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 27 |
| `src/ck3chronicle/pipeline/control_transport.py` | function/code entry observed | handler-health, handler-stop, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-single, report-window, setup-repeat | 8 |
| `src/ck3chronicle/pipeline/database_handler.py` | function/code entry observed | ingest-capture, natural-handler, report-query, stored-runs | 40 |
| `src/ck3chronicle/pipeline/domain.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 28 |
| `src/ck3chronicle/pipeline/ingestion.py` | function/code entry observed | ingest-capture, ingest-deduplicate, natural-handler, natural-watcher | 17 |
| `src/ck3chronicle/pipeline/model.py` | function/code entry observed | handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 7 |
| `src/ck3chronicle/pipeline/playsets.py` | function/code entry observed | ingest-capture, ingest-deduplicate, natural-handler, natural-watcher | 7 |
| `src/ck3chronicle/pipeline/process_identity.py` | function/code entry observed | handler-stop, ingest-capture, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-start, natural-status, natural-watcher, query-stop, report-query, stored-runs | 9 |
| `src/ck3chronicle/pipeline/raw_input.py` | function/code entry observed | handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 6 |
| `src/ck3chronicle/pipeline/reporting_transport.py` | not observed in measured workflows |  | 0 |
| `src/ck3chronicle/pipeline/repository.py` | function/code entry observed | ingest-capture, ingest-deduplicate, natural-handler, natural-setup, natural-watcher, report-query, setup-first, setup-repeat, stored-runs | 50 |
| `src/ck3chronicle/pipeline/request_handler.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 33 |
| `src/ck3chronicle/pipeline/retention.py` | function/code entry observed | natural-watcher | 6 |
| `src/ck3chronicle/pipeline/review.py` | function/code entry observed | ingest-capture, ingest-deduplicate, natural-handler, natural-setup, natural-watcher, report-query, setup-first, setup-repeat, stored-runs | 31 |
| `src/ck3chronicle/pipeline/runtime_identity.py` | function/code entry observed | ingest-capture, ingest-deduplicate, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-start, natural-status, natural-wait, natural-watcher, report-query, report-single, report-window, stored-runs | 3 |
| `src/ck3chronicle/pipeline/schema.py` | function/code entry observed | ingest-capture, ingest-deduplicate, natural-handler, natural-setup, natural-watcher, report-query, setup-first, setup-repeat, stored-runs | 7 |
| `src/ck3chronicle/playset.py` | function/code entry observed | handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-setup, natural-start, natural-status, natural-watcher, query-stop, setup-first, setup-repeat | 14 |
| `src/ck3chronicle/reporting/__init__.py` | module execution only observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 1 |
| `src/ck3chronicle/reporting/analysis.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 93 |
| `src/ck3chronicle/reporting/cli.py` | function/code entry observed | natural-runs, report-query, stored-runs | 10 |
| `src/ck3chronicle/reporting/evidence.py` | function/code entry observed | natural-report, report-single, report-window | 9 |
| `src/ck3chronicle/reporting/explanation.py` | function/code entry observed | natural-runs, report-query, stored-runs | 4 |
| `src/ck3chronicle/reporting/presentation.py` | function/code entry observed | natural-runs, report-query, stored-runs | 2 |
| `src/ck3chronicle/reporting/presets.py` | function/code entry observed | natural-runs, report-query, stored-runs | 3 |
| `src/ck3chronicle/reporting/query.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 17 |
| `src/ck3chronicle/reporting/single_run/__init__.py` | module execution only observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 1 |
| `src/ck3chronicle/reporting/single_run/analyze.py` | function/code entry observed | natural-report, report-single, report-window | 16 |
| `src/ck3chronicle/reporting/single_run/collect.py` | module execution only observed | natural-report, report-single, report-window | 1 |
| `src/ck3chronicle/reporting/single_run/combine.py` | not observed in measured workflows |  | 0 |
| `src/ck3chronicle/reporting/single_run/command.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 4 |
| `src/ck3chronicle/reporting/single_run/common.py` | function/code entry observed | natural-report, report-single, report-window | 13 |
| `src/ck3chronicle/reporting/single_run/render_files.py` | not observed in measured workflows |  | 0 |
| `src/ck3chronicle/reporting/single_run/select_files.py` | not observed in measured workflows |  | 0 |
| `src/ck3chronicle/reporting/single_run/validate_sources.py` | function/code entry observed | natural-report, report-single, report-window | 3 |
| `src/ck3chronicle/reporting/source_query.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 3 |
| `src/ck3chronicle/reporting/source_references.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 5 |
| `src/ck3chronicle/reporting/source_search.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 70 |
| `src/ck3chronicle/reporting/stages.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 2 |
| `src/ck3chronicle/reporting/syntax.py` | function/code entry observed | natural-report, natural-runs, report-query, report-single, report-window, stored-runs | 6 |
| `src/ck3chronicle/reporting/window.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 25 |
| `src/ck3chronicle/reporting/window_render.py` | function/code entry observed | natural-report, report-single, report-window | 80 |
| `src/ck3chronicle/runtime_logging.py` | function/code entry observed | handler-health, handler-stop, ingest-capture, ingest-deduplicate, ingest-stop, learner-create, learner-register, model-evaluate, model-register, model-selection, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-runs, natural-setup, natural-start, natural-status, natural-wait, natural-watcher, query-stop, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs | 33 |
| `src/ck3chronicle/setup.py` | function/code entry observed | handler-health, handler-stop, ingest-stop, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-setup, natural-start, natural-status, natural-watcher, query-stop, setup-first, setup-repeat | 19 |
| `src/ck3chronicle/watcher.py` | function/code entry observed | handler-stop, ingest-stop, natural-maintenance, natural-observer, natural-register, natural-remove, natural-setup, natural-start, natural-status, natural-watcher, query-stop, setup-first, setup-repeat | 56 |
| `src/ck3chronicle/watcher_control.py` | function/code entry observed | natural-maintenance, natural-observer, natural-register, natural-remove, natural-start, natural-status, natural-watcher | 29 |
| `src/ck3chronicle/watcher_processing.py` | function/code entry observed | natural-watcher | 26 |
| `tools/build_reporting_examples.py` | not observed in measured workflows |  | 0 |
| `tools/check_decoder_corrective.py` | not observed in measured workflows |  | 0 |
| `tools/check_reporting_io.py` | not observed in measured workflows |  | 0 |
| `tools/check_reporting_locator_fixture.py` | not observed in measured workflows |  | 0 |
| `tools/check_reporting_syntax_archives.py` | not observed in measured workflows |  | 0 |
| `tools/check_runtime_logging.py` | not observed in measured workflows |  | 0 |
| `tools/check_shared_decoder.py` | not observed in measured workflows |  | 0 |
| `tools/check_source_recursion.py` | not observed in measured workflows |  | 0 |
| `tools/environment/profile_workflow.py` | function/code entry observed | handler-stop, ingest-capture, ingest-stop, learner-evaluate, learner-publish, learner-visual-review, natural-handler, natural-maintenance, natural-observer, natural-register, natural-remove, natural-report, natural-start, natural-status, natural-watcher, query-stop, registry-build, registry-status, registry-sync, report-query, report-single, report-window, setup-first, setup-repeat, stored-runs, wheel-setuptools | 4 |
| `tools/environment/start_r4e_runtime.py` | not observed in measured workflows |  | 0 |
| `tools/export_active_code.py` | not observed in measured workflows |  | 0 |
| `tools/reporting/query.py` | not observed in measured workflows |  | 0 |
| `tools/reporting/run.py` | not observed in measured workflows |  | 0 |
| `tools/reporting/verify_rankings.py` | not observed in measured workflows |  | 0 |
| `tools/reporting/verify_stored.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/_compat.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/analyze.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/build_mod_supplement.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/collect.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/combine.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/common.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/prepare_patch_pilot.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/render_files.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/run.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/select_files.py` | not observed in measured workflows |  | 0 |
| `tools/single_run_report/validate_sources.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/additive_learning.py` | module execution only observed | learner-learn, registry-build | 1 |
| `tools/template_learning/analyze_removed_templates.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/analyze_script_system_layers.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/artifacts.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 35 |
| `tools/template_learning/assignment.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 24 |
| `tools/template_learning/audit_coupled_word_inference.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/audit_key_bindings.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/audit_source_scope.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/blind_review/compare_blind_adjudication.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/build_review_pack.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/build_visual_review.py` | function/code entry observed | learner-visual-review | 23 |
| `tools/template_learning/check_character_dates.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/check_installed_combination.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/check_locator_presence.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/clustering.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 138 |
| `tools/template_learning/compare_build_history.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/compare_production_candidate.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/compare_training_corpus.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/constructions.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 3 |
| `tools/template_learning/continuations.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 3 |
| `tools/template_learning/diagnostic_wording.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 9 |
| `tools/template_learning/evaluate_character_dates.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/evaluate_nlp_clues.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/evaluate_raw_lexers.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/evaluate_unseen_session.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/evidence.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 2 |
| `tools/template_learning/evidence_serialization.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 18 |
| `tools/template_learning/formatted_literals.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 9 |
| `tools/template_learning/full_ids.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 25 |
| `tools/template_learning/incremental_template_registry.py` | function/code entry observed | registry-build, registry-status, registry-sync | 44 |
| `tools/template_learning/inspect_accumulated_corpus.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_candidate_revision.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_compound_identifiers.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_cross_emission_recovery.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_incremental_learning.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_message_recovery.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_name_capture_changes.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_native_learner.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_outer_diagnostics.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_raw_parse.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_symbol_locations.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inspect_training_overlaps.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inventory.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 5 |
| `tools/template_learning/inventory_character_dates.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/inventory_location_markers.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/investigate_effect_regression.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/investigate_message_location_variability.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/investigate_production_candidate.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/investigate_quoted_similarity.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/investigate_script_location_stacks.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/learn_error_templates.py` | function/code entry observed | learner-learn | 3 |
| `tools/template_learning/learner_loader.py` | function/code entry observed | learner-create, learner-evaluate, learner-learn, learner-publish, learner-register, learner-visual-review, registry-build, registry-status, registry-sync | 26 |
| `tools/template_learning/literal_guidance.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 4 |
| `tools/template_learning/location_candidate_experiment.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/location_sequences.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 14 |
| `tools/template_learning/matcher_example.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/matcher_loader.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, registry-build | 11 |
| `tools/template_learning/matching_defaults.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 2 |
| `tools/template_learning/matching_primitives.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 129 |
| `tools/template_learning/matching_validation.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 22 |
| `tools/template_learning/measure_serialization_memory.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/mine_symbol_suffixes.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/mirror_incremental_build.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/native_matching.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 7 |
| `tools/template_learning/owner_rules.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 7 |
| `tools/template_learning/parameter_structures.py` | module execution only observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 1 |
| `tools/template_learning/parsers/__init__.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 14 |
| `tools/template_learning/parsers/v1/parser.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/parsers/v1_7/parser.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/parsers/v1_8/parser.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/parsers/v1_9/parser.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-sync | 47 |
| `tools/template_learning/patterns.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 124 |
| `tools/template_learning/publish_native_model.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, registry-build | 10 |
| `tools/template_learning/records.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 28 |
| `tools/template_learning/recover_large_candidate_export.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/refinement_history.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 16 |
| `tools/template_learning/regions.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 69 |
| `tools/template_learning/release_evaluation.py` | function/code entry observed | learner-evaluate | 5 |
| `tools/template_learning/report_build_history.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_character_dates.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_character_location.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_effect_regression.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_formatted_references.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_function_words.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_gap_candidate.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_literal_corrections.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_locator_candidate_changes.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_locator_presence.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_message_location_variability.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_owner_recommendations.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_production_comparison.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_production_semantics.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_receiver_location_boundaries.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_removed_templates.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_script_location_stacks.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/report_short_thresholds.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/research_matching.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 5 |
| `tools/template_learning/review_adjacent_field_families.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/review_assignment_changes.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/review_continuation_location_overlap.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/review_history_inference.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/review_presence_slots.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/review_short_thresholds.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/review_unselected_removals.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/selection_evidence.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 14 |
| `tools/template_learning/survey_category_word_contexts.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/survey_compound_identifiers.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/survey_continuations.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/template_retirement.py` | function/code entry observed | learner-evaluate, learner-learn, learner-publish, learner-visual-review, registry-build, registry-status, registry-sync | 26 |
| `tools/template_learning/trace_reviewed_inference.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_formatted_references.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_full_corpus_storage.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_gap_candidate.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_literal_corrections.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_location_candidate.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_matcher_package.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_owner_fields.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_parser_correspondence.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_quoted_discovery.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_refinement_lineage.py` | not observed in measured workflows |  | 0 |
| `tools/template_learning/verify_shared_matcher.py` | not observed in measured workflows |  | 0 |
