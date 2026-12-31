PYTHON ?= python3
READABILITY_MAX_GRADE ?= 14.0
OBLIGATION_SNAPSHOT ?= evidence/obligation_snapshot.json
AI_ALIGNMENT_EVAL_RUNS ?= implementation/ai_alignment_eval/fixtures/sample_runs.json

.PHONY: preflight archive-logs archive-logs-test ch3-worked-examples ch3-worked-examples-check ch3-worked-examples-test sync-local install-sync-agent sync-agent-status uninstall-sync-agent agent-worktree translation-worktree audit-scope-check audit-scope-check-test audit-scope-probe conflict-marker-audit conflict-marker-audit-test root-layout-audit root-layout-audit-test front-door-audit front-door-audit-test front-door-freshness edition-bump edition-bump-test file-size-audit file-size-audit-test section-crossref-format-test crossref-matrix-format-test json-rows-test family-map-indexes family-map-audit family-map-audit-test adopted-implementation-cite-audit adopted-implementation-cite-audit-test adopted-implementation-anatomy-audit adopted-implementation-anatomy-audit-test owner-line-audit owner-line-audit-test adopted-implementation-filename-audit adopted-implementation-filename-audit-test file-top-placement-audit-adopted-implementation obligation-snapshot obligation-diff reference-audit reference-audit-test readability-audit-test obligation-diff-test anchor-heading-drift-audit anchor-heading-drift-backlog anchor-heading-drift-audit-test time-reference-audit time-reference-backlog time-reference-audit-test time-window-lockstep-audit time-window-lockstep-fix time-window-lockstep-audit-test primitive-retirement-audit primitive-retirement-audit-test section-abbreviation-descriptor-audit section-abbreviation-descriptor-audit-test scenario-catalog-check scenario-catalog-check-test scenario-audit scenario-audit-test prose-continuity-audit prose-continuity-audit-test corpus-markdown-audit corpus-markdown-audit-test local-markdown-fragment-audit local-markdown-fragment-audit-test external-link-audit external-link-audit-report external-link-audit-test footer-audit footer-audit-test impl-link-report examples-link-audit examples-link-audit-test implementation-widget-audit implementation-widget-audit-test implementation-prose-audit implementation-prose-audit-test nav-widget-spacer-audit nav-widget-spacer-audit-test trace-dac-widget-order-audit trace-dac-widget-order-audit-test widget-top-placement-audit widget-top-placement-audit-test file-top-placement-audit file-top-placement-audit-test trace-routing-prose-audit trace-routing-prose-audit-test in-paragraph-link-audit in-paragraph-link-audit-test in-paragraph-link-audit-report ch5-definitions-gravity-audit ch5-definitions-gravity-audit-test ch5-o-scope-audit ch5-o-scope-audit-test ch5-depends-on-audit ch5-depends-on-audit-test ch5-measurement-stub-audit ch5-measurement-stub-audit-test ch5-trace-crosslink-audit ch5-trace-crosslink-audit-test ch5-entry-format-audit ch5-entry-format-audit-test ch5-omac-format-audit ch5-omac-format-audit-test ch0-nested-list-candidates ch1-nested-list-candidates ch2-nested-list-candidates ch3-nested-list-candidates ch4-nested-list-candidates ch5-nested-list-candidates ch5-nested-list-candidates-test ch6-nested-list-candidates ch7-nested-list-candidates ch8-nested-list-candidates ch9-nested-list-candidates ch10-nested-list-candidates ch11-nested-list-candidates ch12-nested-list-candidates ch13-nested-list-candidates ch14-nested-list-candidates ch15-nested-list-candidates ch16-nested-list-candidates ch17-nested-list-candidates ch18-nested-list-candidates ch19-nested-list-candidates ch20-nested-list-candidates nested-list-candidates ch5-alphabetical-directory-audit ch5-alphabetical-directory-audit-test ch5-single-definition-audit ch5-single-definition-audit-test ch5-dac-widget-audit ch5-dac-widget-audit-test ch5-cross-file-link-audit ch5-cross-file-link-audit-test ch5-cluster-order-audit ch5-cluster-order-audit-test ch5-constitutional-cluster-audit-test ch1-dac-order-audit ch1-dac-order-audit-test ch10-trace-audit ch10-trace-audit-test subarticle-gloss-audit subarticle-gloss-audit-test lexical-vocabulary-audit lexical-vocabulary-audit-test lexical-vocabulary-audit-evidence easy-entry-jargon-audit easy-entry-jargon-audit-test ci-cjs-relocation-audit ci-cjs-relocation-audit-test ci-cjs-relocation-audit-evidence router-bidirectional-audit router-bidirectional-audit-test router-bidirectional-sync plain-language-audit plain-language-audit-test plain-language-audit-evidence cjs-operational-cluster-audit cjs-operational-cluster-audit-test cjs3-cluster-term-order-audit cjs3-cluster-term-order-audit-test ch1-cjs3-alignment-audit ch1-cjs3-alignment-audit-test ch1-ch6-alignment-audit ch1-ch6-alignment-audit-test ch1-ch5-alignment-audit ch1-ch5-alignment-audit-test measurement-anchor-audit measurement-anchor-audit-test ch5-measurement-tier-audit ch5-measurement-tier-audit-test ch5-measurement-coverage-audit ch5-measurement-coverage-audit-test measurement-rollout-status disclaimer-inventory disclaimer-inventory-test owner-discipline-audit owner-discipline-audit-test ch4-ch9-pointer-audit ch4-ch9-pointer-audit-test definition-appropriateness-audit definition-appropriateness-audit-test definition-appropriateness-audit-evidence architecture-inventory architecture-index plain-terms-edition plain-terms-edition-check plain-terms-edition-test reader-accessibility reader-accessibility-check reader-accessibility-test boundary-chunks boundary-chunks-check boundary-chunks-test parallel-norm-check-test print-pack print-pack-check print-pack-test pages-corpus-index pages-corpus-index-check pages-corpus-index-test pages-site pages-site-check pages-site-test pages-deploy-gate doc-architecture-section-audit doc-architecture-section-audit-test support-doc-pointer-audit support-doc-pointer-audit-test steward-door-lockstep-audit steward-door-lockstep-audit-test materially-binding-act-record-validate materially-binding-act-record-validate-test cs4-inspectable-action-log-validate cs4-inspectable-action-log-validate-test sentience-status-adjudication-record-validate sentience-status-adjudication-record-validate-test section-label-anchor-audit section-label-anchor-audit-test section-cite-name-audit section-cite-name-audit-test subcore-cite-label-audit subcore-cite-label-audit-test corpus-ref-name-audit corpus-ref-name-audit-test violation-finding-audit violation-finding-audit-test body-qualified-audit body-qualified-audit-test ground-qualified-audit ground-qualified-audit-test record-qualified-audit record-qualified-audit-test record-kind-audit record-kind-audit-test reference-density-audit reference-density-audit-test structure-density-audit structure-density-audit-test spelling-us-audit spelling-us-audit-test scope-qualified-audit scope-qualified-audit-test scope-qualified-audit scope-qualified-audit-test criterion-named-audit criterion-named-audit-test push-named-audit push-named-audit-test ch10-duplication-audit ch10-duplication-audit-test part-cite-chapter-audit part-cite-chapter-audit-test article-cite-gloss-audit article-cite-gloss-audit-test system-class-term-audit system-class-term-audit-test heading-echo-topic-audit heading-echo-topic-audit-test heading-runin-echo-audit heading-runin-echo-audit-test list-label-echo-audit list-label-echo-audit-test article-neighbors-self-audit article-neighbors-self-audit-test chapter-topic-cite-audit chapter-topic-cite-audit-test article-topic-cite-audit article-topic-cite-audit-test article-renumber-check article-renumber-check-test purpose-echo-audit purpose-echo-audit-test cite-title-echo-audit cite-title-echo-audit-test subarticle-framing-audit subarticle-framing-audit-test article-list-order-audit article-list-order-audit-test chart-section-number-audit chart-section-number-audit-test chart-orientation-audit chart-orientation-audit-test fossil-anchor-audit fossil-anchor-audit-test regression regression-serial regression-full regression-ch9-stack-ab reference-audit-evidence prose-continuity-audit-evidence readability-audit readability-audit-with-gloss readability-audit-evidence readability-top-candidates readability-top-candidates-evidence best-practices-check best-practices-check-test best-practices-check-evidence todo-close-check scoring-v1 scoring-v1-test alignment-audit alignment-audit-test ai-alignment-eval ai-alignment-eval-evidence ai-manifest-generate ai-manifest-validate ai-manifest-validate-test ai-manifest-regenerate ai-corpus-sync ai-corpus-help id-resolver-test corpus-lookup-test copy-suffix-check copy-suffix-check-test copy-suffix-clean install-hooks audit-report audit-report-all audit-registry-check audit-report-test sync-local-test evidence-prune wrapper-cite-audit wrapper-cite-audit-test chapter-s1-purpose-audit chapter-s1-purpose-audit-test omac-list-audit omac-list-audit-test plain-terms-first-audit plain-terms-first-audit-test definition-member-list-audit definition-member-list-audit-test chapter-cite-name-audit chapter-cite-name-audit-test cite-title-in-link-audit cite-title-in-link-audit-test custodian-signoff-audit-test corpus-paths-test definition-index-test heading-anchor-href-test definition-separator-format-test cjs-odef-format-test ch5-paths-test generate-section-manifest-test generate-definition-registry-test generate-crossref-matrix-test generate-section-crossref-test emit-architecture-index-test ch1-principle-definition-map-test measurement-rollout-status-test load-config-test router-table-lib-test family-map-lib-test generate-hierarchy-map-test chapter-number-helpers-test ai-alignment-eval-score-test generate-dependency-map-test impl-link-report-test principle-check-test add-section-anchors-test router-bidirectional-sync-test trace-widget-numbering-test rewrite-adopted-implementation-cites-test chapter-insertion-diff-test core-numbering-content-proof-test renumber-corpus-chapters-test inventory-doc-architecture-test translation-audit-test translation-link-repair-test translation-preannouncement-test ch5-translation-definition-audit-test named-office-registry-test section-migration-test translation-cost-estimate-test translation-definitions-test translation-destination-links-test translation-home-extract-test translation-published-inventory-test translation-remap-test translation-stage-extract-test translation-status-report-test

conflict-marker-audit:
	$(PYTHON) tools/conflict_marker_audit.py --root .

conflict-marker-audit-test:
	$(PYTHON) tools/test_conflict_marker_audit.py

# Working files (plain-language drafts, WIP/draft files, git bundles) must not sit in the repo root.
# `python3 tools/root_layout_audit.py --root . --fix` moves plain-language files to project/plain_language/.
root-layout-audit:
	$(PYTHON) tools/root_layout_audit.py --root .

root-layout-audit-test:
	$(PYTHON) tools/test_root_layout_audit.py

# No file may exceed 1 MB (known exceptions are listed in tools/file_size_audit.py).
file-size-audit:
	$(PYTHON) tools/file_size_audit.py --root .

file-size-audit-test:
	$(PYTHON) tools/test_file_size_audit.py

section-crossref-format-test:
	$(PYTHON) tools/test_section_crossref_format.py

crossref-matrix-format-test:
	$(PYTHON) tools/test_crossref_matrix_format.py

json-rows-test:
	$(PYTHON) tools/test_json_rows.py

# The front doors (README, START_HERE, AGENTS, llms.txt, docs/index.md, CONTRIBUTING, ANNOUNCEMENT)
# must keep matching the corpus: edition, chapter and article counts, languages, the Two Fundamental
# Questions, make targets, the fit list, authorship. Section labels in their links are checked by
# section-label-anchor-audit. `front-door-freshness` also runs the generated-file -check targets.
front-door-audit:
	$(PYTHON) tools/front_door_audit.py --root .

front-door-audit-test:
	$(PYTHON) tools/test_front_door_audit.py

# Until the announcement the edition is the current date (README edition table); `front-door-freshness`
# fails when it is not. Set EDITION_TRACKS_DATE=0 here when the announcement cut is made.
EDITION_TRACKS_DATE ?= 1
front-door-freshness:
	$(PYTHON) tools/front_door_audit.py --root . --freshness $(if $(filter 1,$(EDITION_TRACKS_DATE)),--edition-tracks-date)

# Move the edition label to today and regenerate every file that embeds it.
# `python3 tools/bump_edition.py --root .` is the dry run.
edition-bump:
	$(PYTHON) tools/bump_edition.py --root . --write
	$(MAKE) ai-corpus-sync plain-terms-edition reader-accessibility print-pack pages-corpus-index

install-hooks:
	git config core.hooksPath .githooks
	git config fetch.prune true
	git config pull.ff only

# Bring this checkout up to date with origin/main and tidy merged branches (GIT-LOCAL-SYNC-01).
# Dry run: python3 tools/sync_local.py --dry-run. Also: --delete-merged, --no-fetch, --bundle FILE.
# It keeps the checkout on the shared work branch, the one central folder (GIT-LOCAL-SYNC-01); --stay skips that.
# When GitHub cannot be reached it falls back to _sync/origin.bundle.
sync-local:
	$(PYTHON) tools/sync_local.py --root .

# Run sync-local in the background on the custodian's Mac every 15 minutes (GIT-LOCAL-SYNC-01 point 11).
# Run it once in your own Terminal, not from a session's shell.
install-sync-agent:
	$(PYTHON) tools/install_sync_agent.py --root .

sync-agent-status:
	$(PYTHON) tools/install_sync_agent.py --root . --status

uninstall-sync-agent:
	$(PYTHON) tools/install_sync_agent.py --root . --uninstall

# Every agent working on the computer (Codex, translation, a local Claude) gets its own folder and branch,
# never the custodian's checkout (GIT-LOCAL-SYNC-01 point 12). Usage: make agent-worktree AGENT=codex
AGENT ?=
AGENT_WORKTREE = ../$(notdir $(CURDIR))-$(AGENT)
agent-worktree:
	@if [ -z "$(AGENT)" ]; then echo "usage: make agent-worktree AGENT=<name>   (for example codex, translation)"; exit 2; fi
	@if [ -d "$(AGENT_WORKTREE)" ]; then echo "$(AGENT) worktree already at $(AGENT_WORKTREE)"; \
	else git worktree add -B agent/$(AGENT) "$(AGENT_WORKTREE)" origin/work && \
	echo "$(AGENT) worktree ready at $(AGENT_WORKTREE) on branch agent/$(AGENT)"; fi

translation-worktree:
	@$(MAKE) --no-print-directory agent-worktree AGENT=translation

copy-suffix-check:
	$(PYTHON) tools/copy_suffix_clean.py --root .

copy-suffix-check-test:
	$(PYTHON) tools/test_copy_suffix_clean.py

copy-suffix-clean:
	$(PYTHON) tools/copy_suffix_clean.py --root . --write

edition-bump-test:
	$(PYTHON) tools/test_bump_edition.py

reference-audit:
	$(PYTHON) tools/reference_audit.py --root .

reference-audit-test:
	$(PYTHON) tools/test_reference_audit.py

readability-audit-test:
	$(PYTHON) tools/test_readability_audit.py

obligation-diff-test:
	$(PYTHON) tools/test_obligation_inventory_diff.py

anchor-heading-drift-audit:
	$(PYTHON) tools/anchor_heading_drift_audit.py --root .

anchor-heading-drift-backlog:
	$(PYTHON) tools/anchor_heading_drift_audit.py --root . --all

anchor-heading-drift-audit-test:
	$(PYTHON) tools/test_anchor_heading_drift_audit.py

time-reference-audit:
	$(PYTHON) tools/time_reference_audit.py --root .

time-reference-backlog:
	$(PYTHON) tools/time_reference_audit.py --root . --all

time-reference-audit-test:
	$(PYTHON) tools/test_time_reference_audit.py

time-window-lockstep-audit:
	$(PYTHON) tools/time_window_lockstep_audit.py --root .

time-window-lockstep-fix:
	$(PYTHON) tools/time_window_lockstep_audit.py --root . --fix

time-window-lockstep-audit-test:
	$(PYTHON) tools/test_time_window_lockstep_audit.py

measurement-anchor-audit:
	$(PYTHON) tools/measurement_anchor_audit.py --root .

measurement-anchor-audit-test:
	$(PYTHON) tools/test_measurement_anchor_audit.py

ch5-measurement-tier-audit:
	$(PYTHON) tools/ch5_measurement_tier_audit.py --root . --enforce-approved

ch5-measurement-tier-audit-test:
	$(PYTHON) tools/test_ch5_measurement_tier_audit.py

ch5-measurement-coverage-audit:
	$(PYTHON) tools/ch5_measurement_coverage_audit.py --root .

ch5-measurement-coverage-audit-test:
	$(PYTHON) tools/test_ch5_measurement_coverage_audit.py

measurement-rollout-status:
	$(PYTHON) tools/generate_measurement_rollout_status.py --root .

disclaimer-inventory:
	$(PYTHON) tools/disclaimer_inventory_audit.py --root .

disclaimer-inventory-test:
	$(PYTHON) tools/test_disclaimer_inventory_audit.py

primitive-retirement-audit:
	$(PYTHON) tools/primitive_retirement_audit.py --root .

primitive-retirement-audit-test:
	$(PYTHON) tools/test_primitive_retirement_audit.py

section-abbreviation-descriptor-audit:
	$(PYTHON) tools/section_abbreviation_descriptor_audit.py --root .

section-abbreviation-descriptor-audit-test:
	$(PYTHON) tools/test_section_abbreviation_descriptor_audit.py

scenario-catalog-check:
	$(PYTHON) tools/emit_regression_scenarios.py --check

scenario-catalog-check-test:
	$(PYTHON) tools/test_emit_regression_scenarios.py

scenario-audit:
	$(PYTHON) tools/scenario_audit.py --root .

scenario-audit-test:
	$(PYTHON) tools/test_scenario_audit.py

prose-continuity-audit:
	$(PYTHON) tools/prose_continuity_audit.py --root .

prose-continuity-audit-test:
	$(PYTHON) tools/test_prose_continuity_audit.py

corpus-markdown-audit:
	$(PYTHON) tools/corpus_markdown_audit.py --root .

corpus-markdown-audit-test:
	$(PYTHON) tools/test_corpus_markdown_audit.py

chapter-number-audit:
	$(PYTHON) tools/chapter_number_audit.py --root .

chapter-number-audit-test:
	$(PYTHON) tools/test_chapter_numbering_migration.py

.PHONY: core-numbering-content-proof
core-numbering-content-proof:
	$(PYTHON) tools/core_numbering_content_proof.py

ch3-worked-examples:
	$(PYTHON) tools/ch3_worked_examples.py --root .

ch3-worked-examples-check:
	$(PYTHON) tools/ch3_worked_examples.py --root . --check

ch3-worked-examples-test:
	$(PYTHON) tools/test_ch3_worked_examples.py

local-markdown-fragment-audit:
	$(PYTHON) tools/local_markdown_fragment_audit.py --root .

local-markdown-fragment-audit-test:
	$(PYTHON) tools/test_local_markdown_fragment_audit.py

external-link-audit:
	$(PYTHON) tools/external_link_audit.py --root .

external-link-audit-report:
	$(PYTHON) tools/external_link_audit.py --root . --report

external-link-audit-test:
	$(PYTHON) tools/test_external_link_audit.py

footer-audit:
	$(PYTHON) tools/footer_audit.py --root .

footer-audit-test:
	$(PYTHON) tools/test_footer_audit.py

examples-link-audit:
	$(PYTHON) tools/examples_link_audit.py --root .

examples-link-audit-test:
	$(PYTHON) tools/test_examples_link_audit.py

implementation-widget-audit:
	$(PYTHON) tools/implementation_widget_audit.py --root .

implementation-widget-audit-test:
	$(PYTHON) tools/test_implementation_widget_audit.py

# NAV-IMPL-PROSE-01: implementation detail left in body text (labeled items and pointer sentences); shrink-only baseline.
implementation-prose-audit:
	$(PYTHON) tools/implementation_prose_audit.py --root .

implementation-prose-audit-test:
	$(PYTHON) tools/test_implementation_prose_audit.py

impl-link-report:
	$(PYTHON) tools/impl_link_report.py --root .

nav-widget-spacer-audit:
	$(PYTHON) tools/nav_widget_spacer_audit.py --root .

nav-widget-spacer-audit-test:
	$(PYTHON) tools/test_nav_widget_spacer_audit.py

trace-dac-widget-order-audit:
	$(PYTHON) tools/trace_dac_widget_order_audit.py --root .

trace-dac-widget-order-audit-test:
	$(PYTHON) tools/test_trace_dac_widget_order_audit.py

widget-top-placement-audit:
	$(PYTHON) tools/widget_top_placement_audit.py --root .

# NAV-NEIGHBORS-OPEN-01 tests: the open Article neighbors widget and where it may sit.
widget-top-placement-audit-test:
	$(PYTHON) tools/test_widget_top_placement_audit.py

file-top-placement-audit:
	$(PYTHON) tools/file_top_placement_audit.py --root .

file-top-placement-audit-test:
	$(PYTHON) tools/test_file_top_placement_audit.py

trace-routing-prose-audit:
	$(PYTHON) tools/trace_routing_prose_audit.py --root .

trace-routing-prose-audit-test:
	$(PYTHON) tools/test_trace_routing_prose_audit.py

in-paragraph-link-audit:
	$(PYTHON) tools/in_paragraph_link_audit.py --root .

in-paragraph-link-audit-test:
	$(PYTHON) tools/test_in_paragraph_link_audit.py

in-paragraph-link-audit-report:
	$(PYTHON) tools/in_paragraph_link_audit.py --root . --report

ch5-definitions-gravity-audit:
	$(PYTHON) tools/ch5_definitions_gravity_audit.py --root .

ch5-definitions-gravity-audit-test:
	$(PYTHON) tools/test_ch5_definitions_gravity_audit.py

ch5-o-scope-audit:
	$(PYTHON) tools/ch5_o_scope_audit.py --root .

ch5-o-scope-audit-test:
	$(PYTHON) tools/test_ch5_o_scope_audit.py

ch5-depends-on-audit:
	$(PYTHON) tools/ch5_depends_on_audit.py --root .

ch5-depends-on-audit-test:
	$(PYTHON) tools/test_ch5_depends_on_audit.py

ch5-measurement-stub-audit:
	$(PYTHON) tools/ch5_measurement_stub_audit.py --root .

ch5-measurement-stub-audit-test:
	$(PYTHON) tools/test_ch5_measurement_stub_audit.py

ch5-trace-crosslink-audit:
	$(PYTHON) tools/ch5_trace_crosslink_audit.py --root .

ch5-trace-crosslink-audit-test:
	$(PYTHON) tools/test_ch5_trace_crosslink_audit.py

ch5-entry-format-audit:
	$(PYTHON) tools/ch5_entry_format_audit.py --root .

ch5-entry-format-audit-test:
	$(PYTHON) tools/test_ch5_entry_format_audit.py

ch5-omac-format-audit:
	$(PYTHON) tools/ch5_omac_format_audit.py --root .

ch5-omac-format-audit-test:
	$(PYTHON) tools/test_ch5_omac_format_audit.py

ch0-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 0

ch1-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 1

ch2-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 2

ch3-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 3

ch4-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 4

ch5-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 5

ch5-nested-list-candidates-test:
	$(PYTHON) tools/test_ch5_nested_list_candidate_audit.py

ch6-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 6

ch7-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 7

ch8-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 8

ch9-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 9

ch10-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 10

ch11-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 11

ch12-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 12

ch13-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 13

ch14-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 14

ch15-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 15

ch16-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 16

ch17-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 17

ch18-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 18

ch19-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 19

ch20-nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --Subcore 19-A

nested-list-candidates:
	$(PYTHON) tools/ch5_nested_list_candidate_audit.py --root . --chapter 0 --chapter 1 --chapter 2 --chapter 3 --chapter 4 --chapter 5 --chapter 6 --chapter 7 --chapter 8 --chapter 9 --chapter 10 --chapter 11 --chapter 12 --chapter 13 --chapter 14 --chapter 15 --chapter 16 --chapter 17 --chapter 18 --chapter 19 --Subcore 19-A

ch5-alphabetical-directory-audit:
	$(PYTHON) tools/ch5_alphabetical_directory_audit.py --root .

ch5-alphabetical-directory-audit-test:
	$(PYTHON) tools/test_ch5_alphabetical_directory_audit.py

ch5-single-definition-audit:
	$(PYTHON) tools/ch5_single_definition_audit.py --root .

ch5-single-definition-audit-test:
	$(PYTHON) tools/test_ch5_single_definition_audit.py

ch5-dac-widget-audit:
	$(PYTHON) tools/ch5_dac_widget_audit.py --root .

ch5-dac-widget-audit-test:
	$(PYTHON) tools/test_ch5_dac_widget_audit.py

ch5-cross-file-link-audit:
	$(PYTHON) tools/ch5_cross_file_link_audit.py --root .

ch5-cross-file-link-audit-test:
	$(PYTHON) tools/test_ch5_cross_file_link_audit.py

ch5-cluster-order-audit:
	$(PYTHON) tools/ch5_cluster_order_audit.py --root .

ch5-cluster-order-audit-test:
	$(PYTHON) tools/test_ch5_cluster_order_audit.py

ch5-constitutional-cluster-audit:
	$(PYTHON) tools/ch5_constitutional_cluster_audit.py --root .

ch5-constitutional-cluster-audit-test:
	$(PYTHON) tools/test_ch5_constitutional_cluster_audit.py

ch1-dac-order-audit:
	$(PYTHON) tools/ch1_dac_order_audit.py --root .

ch1-dac-order-audit-test:
	$(PYTHON) tools/test_ch1_dac_order_audit.py

alignment-audit:
	$(PYTHON) tools/alignment_audit.py --repo-root .
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

alignment-audit-test:
	$(PYTHON) tools/test_alignment_audit.py

ch1-ch5-alignment-audit:
	$(PYTHON) tools/ch1_ch5_alignment_audit.py --repo-root .
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

ch1-ch5-alignment-audit-test:
	$(PYTHON) tools/test_ch1_ch5_alignment_audit.py

ch1-principle-definition-map: ch1-ch5-alignment-audit
	$(PYTHON) tools/generate_ch1_principle_definition_map.py --root .

ch10-trace-audit:
	$(PYTHON) tools/ch10_trace_audit.py --root .

ch10-trace-audit-test:
	$(PYTHON) tools/test_ch10_trace_audit.py

subarticle-gloss-audit:
	$(PYTHON) tools/subarticle_gloss_audit.py --root .

subarticle-gloss-audit-test:
	$(PYTHON) tools/test_subarticle_gloss_audit.py

lexical-vocabulary-audit:
	$(PYTHON) tools/lexical_vocabulary_audit.py --root .

lexical-vocabulary-audit-test:
	$(PYTHON) tools/test_lexical_vocabulary_audit.py

easy-entry-jargon-audit:
	$(PYTHON) tools/easy_entry_jargon_audit.py --root .

easy-entry-jargon-audit-test:
	$(PYTHON) tools/test_easy_entry_jargon_audit.py

ci-cjs-relocation-audit:
	$(PYTHON) tools/ci_cjs_relocation_audit.py --root .
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

ci-cjs-relocation-audit-test:
	$(PYTHON) tools/test_ci_cjs_relocation_audit.py

family-map-indexes:
	$(PYTHON) tools/generate_family_map_indexes.py --root . --write

family-map-audit:
	$(PYTHON) tools/generate_family_map_indexes.py --root . --check

family-map-audit-test:
	$(PYTHON) tools/test_generate_family_map_indexes.py

adopted-implementation-cite-audit:
	$(PYTHON) tools/adopted_implementation_cite_audit.py --root .

adopted-implementation-cite-audit-test:
	$(PYTHON) tools/test_adopted_implementation_cite_audit.py

adopted-implementation-anatomy-audit:
	$(PYTHON) tools/adopted_implementation_anatomy_audit.py --root .

adopted-implementation-anatomy-audit-test:
	$(PYTHON) tools/test_adopted_implementation_anatomy_audit.py

owner-line-audit:
	$(PYTHON) tools/owner_line_audit.py --root .

owner-line-audit-test:
	$(PYTHON) tools/test_owner_line_audit.py

omac-list-audit:
	$(PYTHON) tools/omac_component_list_audit.py --root .

omac-list-audit-test:
	cd tools && $(PYTHON) test_omac_component_list_audit.py

adopted-implementation-filename-audit:
	$(PYTHON) tools/adopted_implementation_filename_audit.py --root .

adopted-implementation-filename-audit-test:
	$(PYTHON) tools/test_adopted_implementation_filename_audit.py

# Snapshot obligations before a rewrite tranche, then compare after.
# Usage: make obligation-snapshot PATHS="z_corpus_forum/cf_15.4*.md"
obligation-snapshot:
	$(PYTHON) tools/obligation_inventory_diff.py --root . --snapshot $(OBLIGATION_SNAPSHOT) --paths $(PATHS)

obligation-diff:
	$(PYTHON) tools/obligation_inventory_diff.py --root . --compare $(OBLIGATION_SNAPSHOT) --write-evidence

file-top-placement-audit-adopted-implementation:
	$(PYTHON) tools/file_top_placement_audit.py --root . --include-adopted-implementation

cjs-operational-cluster-audit:
	$(PYTHON) tools/cjs_operational_cluster_audit.py --root .

cjs-operational-cluster-audit-test:
	$(PYTHON) tools/test_cjs_operational_cluster_audit.py

cjs3-cluster-term-order-audit:
	$(PYTHON) tools/cjs3_cluster_term_order_audit.py --root .

cjs3-cluster-term-order-audit-test:
	$(PYTHON) tools/test_cjs3_cluster_term_order_audit.py

ch1-cjs3-alignment-audit:
	$(PYTHON) tools/ch1_cjs3_alignment_audit.py --repo-root .
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

ch1-cjs3-alignment-audit-test:
	$(PYTHON) tools/test_ch1_cjs3_alignment_audit.py

ch1-ch6-alignment-audit:
	$(PYTHON) tools/ch1_ch6_alignment_audit.py --repo-root .
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

ch1-ch6-alignment-audit-test:
	$(PYTHON) tools/test_ch1_ch6_alignment_audit.py

router-bidirectional-audit:
	$(PYTHON) tools/router_bidirectional_audit.py --root .

router-bidirectional-audit-test:
	$(PYTHON) tools/test_router_bidirectional_audit.py

router-bidirectional-sync:
	$(PYTHON) tools/router_bidirectional_sync.py --root . --write

plain-language-audit:
	$(PYTHON) tools/plain_language_audit.py --root .

plain-language-audit-test:
	$(PYTHON) tools/test_plain_language_audit.py

owner-discipline-audit:
	$(PYTHON) tools/owner_discipline_audit.py --root .

owner-discipline-audit-test:
	$(PYTHON) tools/test_owner_discipline_audit.py

ch4-ch9-pointer-audit:
	$(PYTHON) tools/ch4_ch9_pointer_audit.py --root .

ch4-ch9-pointer-audit-test:
	$(PYTHON) tools/test_ch4_ch9_pointer_audit.py

definition-appropriateness-audit:
	$(PYTHON) tools/definition_appropriateness_audit.py --repo-root .
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

definition-appropriateness-audit-test:
	$(PYTHON) tools/test_definition_appropriateness_audit.py

definition-appropriateness-audit-evidence:
	$(PYTHON) tools/definition_appropriateness_audit.py --repo-root . --output-dir evidence/$(shell date +%F)
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

architecture-inventory:
	$(PYTHON) tools/architecture/inventory_doc_architecture.py --root . --write-evidence

architecture-index:
	$(PYTHON) tools/emit_architecture_index.py --root .
	$(PYTHON) tools/generate_hierarchy_map.py --root .
	$(PYTHON) tools/generate_measurement_rollout_status.py --root .

hierarchy-map:
	-$(PYTHON) tools/generate_definition_registry.py --root . --output ai_corpus/indexes/definition_registry.json
	$(PYTHON) tools/generate_hierarchy_map.py --root .
	$(PYTHON) tools/generate_measurement_rollout_status.py --root .

plain-terms-edition:
	$(PYTHON) tools/generate_plain_terms_edition.py --root . --write

plain-terms-edition-check:
	$(PYTHON) tools/generate_plain_terms_edition.py --root . --check

plain-terms-edition-test:
	$(PYTHON) tools/test_generate_plain_terms_edition.py

reader-accessibility:
	$(PYTHON) tools/generate_reader_accessibility.py --root . --write

reader-accessibility-check:
	$(PYTHON) tools/generate_reader_accessibility.py --root . --check

reader-accessibility-test:
	$(PYTHON) tools/test_generate_reader_accessibility.py

boundary-chunks:
	$(PYTHON) tools/generate_boundary_chunks.py --root . --write

boundary-chunks-check:
	$(PYTHON) tools/generate_boundary_chunks.py --root . --check

boundary-chunks-test:
	$(PYTHON) tools/test_generate_boundary_chunks.py

print-pack:
	$(PYTHON) tools/generate_print_pack.py --root . --write

print-pack-check:
	$(PYTHON) tools/generate_print_pack.py --root . --check

print-pack-test:
	$(PYTHON) tools/test_generate_print_pack.py

pages-corpus-index:
	$(PYTHON) tools/generate_pages_corpus_index.py --root . --write

pages-corpus-index-check:
	$(PYTHON) tools/generate_pages_corpus_index.py --root . --check

pages-corpus-index-test:
	$(PYTHON) tools/test_generate_pages_corpus_index.py

pages-site:
	$(PYTHON) tools/generate_pages_site.py --root . --write

pages-site-check:
	$(PYTHON) tools/generate_pages_site.py --root . --check

pages-site-test:
	$(PYTHON) tools/test_generate_pages_site.py

# Run by .github/workflows/pages.yml before every deploy. Guards what the site
# publishes: cites resolve, fragments land, no off-corpus links, Markdown is
# well-formed, and the assembled site is byte-identical to its sources.
# The full `make regression` runs separately in .github/workflows/checks.yml.
pages-deploy-gate:
	@status=0; \
	for target in \
		conflict-marker-audit \
		conflict-marker-audit-test \
		reference-audit \
		chapter-number-audit \
		chapter-number-audit-test \
		local-markdown-fragment-audit \
		external-link-audit \
		corpus-markdown-audit \
		pages-site-check \
		pages-site-test; do \
		$(MAKE) $$target || status=$$?; \
	done; \
	exit $$status

parallel-norm-check-test:
	$(PYTHON) tools/test_parallel_norm_check.py

doc-architecture-section-audit:
	$(PYTHON) tools/architecture/doc_architecture_section_audit.py --root .

doc-architecture-section-audit-test:
	$(PYTHON) tools/test_doc_architecture_section_audit.py

support-doc-pointer-audit:
	$(PYTHON) tools/support_doc_pointer_audit.py --root .

support-doc-pointer-audit-test:
	$(PYTHON) tools/test_support_doc_pointer_audit.py

steward-door-lockstep-audit:
	$(PYTHON) tools/steward_door_lockstep_audit.py --root .

steward-door-lockstep-audit-test:
	$(PYTHON) tools/test_steward_door_lockstep_audit.py

materially-binding-act-record-validate:
	$(PYTHON) tools/materially_binding_act_record_validate.py --self-check --root .

materially-binding-act-record-validate-test:
	$(PYTHON) tools/test_materially_binding_act_record_validate.py

cs4-inspectable-action-log-validate:
	$(PYTHON) tools/cs4_inspectable_action_log_validate.py --self-check --root .

cs4-inspectable-action-log-validate-test:
	$(PYTHON) tools/test_cs4_inspectable_action_log_validate.py

sentience-status-adjudication-record-validate:
	$(PYTHON) tools/sentience_status_adjudication_record_validate.py --self-check --root .

sentience-status-adjudication-record-validate-test:
	$(PYTHON) tools/test_sentience_status_adjudication_record_validate.py

section-label-anchor-audit:
	$(PYTHON) tools/section_label_anchor_audit.py --root .

section-label-anchor-audit-test:
	$(PYTHON) tools/test_section_label_anchor_audit.py

section-cite-name-audit:
	$(PYTHON) tools/section_cite_name_audit.py --root .

section-cite-name-audit-test:
	$(PYTHON) tools/test_section_cite_name_audit.py

subcore-cite-label-audit:
	$(PYTHON) tools/subcore_cite_label_audit.py --root .

subcore-cite-label-audit-test:
	$(PYTHON) tools/test_subcore_cite_label_audit.py

wrapper-cite-audit:
	$(PYTHON) tools/wrapper_cite_audit.py --root .

wrapper-cite-audit-test:
	$(PYTHON) tools/test_wrapper_cite_audit.py

corpus-ref-name-audit:
	$(PYTHON) tools/corpus_ref_name_audit.py --root .

corpus-ref-name-audit-test:
	$(PYTHON) tools/test_corpus_ref_name_audit.py

# VIOLATION-FINDING-01: a bare "finding" on a violation, lock, or hold line should say "violation finding" (or qualify the other kind of finding).
# Older uses sit in tools/architecture/baselines/violation_finding.json (shrink-only); `--ignore-baseline` lists them all.
violation-finding-audit:
	$(PYTHON) tools/violation_finding_audit.py --root .

violation-finding-audit-test:
	$(PYTHON) tools/test_violation_finding_audit.py

# BODY-QUALIFIED-01: a bare "body" (a, the, each, another, own, named, ...) names no kind; say enforcement body, governing body, or a plainer word such as institution, office, or forum.
# Older uses sit in tools/architecture/baselines/body_qualified.json (shrink-only); `--ignore-baseline` lists them all.
body-qualified-audit:
	$(PYTHON) tools/body_qualified_audit.py --root .

body-qualified-audit-test:
	$(PYTHON) tools/test_body_qualified_audit.py

# GROUND-QUALIFIED-01: a bare "ground" (a, the, that, its own, stated, ...) names no kind; say denial ground, revocation ground, reopening ground, System ground, institutional ground, or "ground for ...".
# Older uses sit in tools/architecture/baselines/ground_qualified.json (shrink-only); `--ignore-baseline` lists them all.
ground-qualified-audit:
	$(PYTHON) tools/ground_qualified_audit.py --root .

ground-qualified-audit-test:
	$(PYTHON) tools/test_ground_qualified_audit.py

# RECORD-QUALIFIED-01: on a line that names a System record and an Institution (or an Institution's record and a System), a bare "the record" / "this record" / "that record" says which record.
record-qualified-audit:
	$(PYTHON) tools/record_qualified_audit.py --root .

record-qualified-audit-test:
	$(PYTHON) tools/test_record_qualified_audit.py

# RECORD-KIND-01: a bare "record" (the, a, that, its own, same, single, official, ...) names no kind; say standing record, contribution record, violation record, Forum Case Record, System Certification Record, or "record of ...".
# Older uses sit in tools/architecture/baselines/record_kind.json (shrink-only); `--ignore-baseline` lists them all and `--report` counts them per file.
record-kind-audit:
	$(PYTHON) tools/record_kind_audit.py --root .

record-kind-audit-test:
	$(PYTHON) tools/test_record_kind_audit.py

# REF-DENSITY-01 (blocking, shrink-only baseline in tools/architecture/baselines/reference_density.json): a sentence with three or more cross-references (Article cites, section cites, corpus IDs, titled corpus links) puts them in a list. `--ignore-baseline` lists the backlog, `--write-baseline` shrinks it after fixes, `--report` counts per file.
reference-density-audit:
	$(PYTHON) tools/reference_density_audit.py --root .

reference-density-audit-test:
	$(PYTHON) tools/test_reference_density_audit.py

# STRUCTURE-DENSITY-01 (advisory): a long list of labeled provisions with no group headings, or one overlong provision or sub-item. Prints findings and exits 0.
structure-density-audit:
	$(PYTHON) tools/structure_density_audit.py --root .

structure-density-audit-test:
	$(PYTHON) tools/test_structure_density_audit.py

# LONG-LIST-01 scans the full corpus; LONG_LIST_FOCUS makes findings in one file fail.
long-bullet-list-audit:
	$(PYTHON) tools/find_long_bullet_lists.py --root . --audit

long-bullet-list-audit-test:
	$(PYTHON) tools/test_find_long_bullet_lists.py

# PENDING-TESTS-01: forms and templates waiting for testing, one advisory line per pending form.
pending-tests-audit:
	$(PYTHON) tools/pending_tests_audit.py --root .

pending-tests-audit-test:
	cd tools && $(PYTHON) -m unittest test_pending_tests_audit -q

# CUSTODIAN-SIGNOFF-01: advisory sign-off progress across core, subcore, corpus, and support documents.
custodian-signoff-audit:
	$(PYTHON) tools/custodian_signoff_audit.py --root .

# SIGN-OFF-VERSION-01: what changed in signed files since the custodian signed them. One file: FILE=<path>.
signoff-changes:
	@$(PYTHON) tools/custodian_signoff_audit.py --root . --changes $(FILE)

# SIGN-OFF-VERSION-01, before the announcement: fails while a binding file is unsigned or a signed file has unreviewed changes.
signoff-ready:
	$(PYTHON) tools/custodian_signoff_audit.py --root . --require-current

custodian-signoff-audit-test:
	$(PYTHON) tools/test_custodian_signoff_audit.py

support-docs-inventory:
	$(PYTHON) tools/custodian_signoff_audit.py --root . --write-inventory

# SPELLING-US-01: a British spelling that a sweep removed ("licence") fails; older British spellings are counted and do not fail.
spelling-us-audit:
	$(PYTHON) tools/spelling_us_audit.py --root .

spelling-us-audit-test:
	$(PYTHON) tools/test_spelling_us_audit.py

# SCOPE-QUALIFIED-01: a bare "scope" (the, that, its, a, own, same, whole, narrow, ...) names no owner or kind; say chartered scope, admission scope, release scope, enforceability scope, or "scope of ...". The In scope / Out of scope / Admission scope field labels are not matched, so Chapter Three has no exemption.
# Older uses sit in tools/architecture/baselines/scope_qualified.json (shrink-only); `--ignore-baseline` lists them all and `--report` counts them per file.
scope-qualified-audit:
	$(PYTHON) tools/scope_qualified_audit.py --root .

scope-qualified-audit-test:
	$(PYTHON) tools/test_scope_qualified_audit.py

# GATE-QUALIFIED-01: a bare "gate" (the, a, this, that, its, each, no, ...) leaves the reader guessing which constitutional gate is meant; name Adoption Transition gate, verified-input gate, competency gate, go-live gate, certification gate, legitimacy gate, standing gate, etc.
# Older uses sit in tools/architecture/baselines/gate_qualified.json (shrink-only); `--ignore-baseline` lists them all and `--report` counts them per file.
gate-qualified-audit:
	$(PYTHON) tools/gate_qualified_audit.py --root .

gate-qualified-audit-test:
	$(PYTHON) tools/test_gate_qualified_audit.py

# CRITERION-NAMED-01: a numbered anti-constitutional-misconduct criterion ("criterion 3", "criteria 1 and 2", "criteria 1-4") carries the name of every criterion it cites in a parenthetical right after the number (names from Chapter Thirteen §4.3).
# No baseline: `python3 tools/criterion_named_audit.py --fix` inserts the names, and `--report` counts unnamed references per file.
criterion-named-audit:
	$(PYTHON) tools/criterion_named_audit.py --root .

criterion-named-audit-test:
	$(PYTHON) tools/test_criterion_named_audit.py

# PUSH-NAMED-01: a numbered Adoption Transition push ("Push 3") carries its exact Subcore 4-G name in a parenthetical right after the number; headings, link labels, and chart labels use "Push 3: Name".
# No baseline: `python3 tools/push_named_audit.py --fix` inserts the names, and `--report` counts findings per file.
push-named-audit:
	$(PYTHON) tools/push_named_audit.py --root .

push-named-audit-test:
	$(PYTHON) tools/test_push_named_audit.py

# CH10-DUPLICATION-01: a Chapter Nine sentence that is a near-verbatim copy of Chapter Eight says it once and points, or summarizes and keeps only what differs for an Institution.
# `python3 tools/ch10_duplication_audit.py --report` shows the share per section; `--write-baseline` accepts the current copies (shrink-only, AUDIT-SCOPE-01).
ch10-duplication-audit:
	$(PYTHON) tools/ch10_duplication_audit.py --root .

ch10-duplication-audit-test:
	$(PYTHON) tools/test_ch10_duplication_audit.py

# PART-CITE-CHAPTER-01: a "Part X" cite (with or without "§N") outside its own chapter names the chapter ("Chapter Eight Part B §7.2", "Chapter Eight Part B").
# `python3 tools/part_cite_chapter_audit.py --write` inserts the missing chapter into every fixable linked cite.
part-cite-chapter-audit:
	$(PYTHON) tools/part_cite_chapter_audit.py --root .

part-cite-chapter-audit-test:
	$(PYTHON) tools/test_part_cite_chapter_audit.py

article-cite-gloss-audit:
	$(PYTHON) tools/apply_article_cite_gloss.py --root . --check

article-cite-gloss-audit-test:
	$(PYTHON) tools/test_apply_article_cite_gloss.py

data-type-description-audit:
	$(PYTHON) tools/data_type_description_audit.py --root .

data-type-description-audit-test:
	$(PYTHON) tools/test_data_type_description_audit.py

system-class-term-audit:
	$(PYTHON) tools/apply_system_class_term.py --root . --check

system-class-term-audit-test:
	$(PYTHON) tools/test_apply_system_class_term.py

heading-echo-topic-audit:
	$(PYTHON) tools/heading_echo_topic_audit.py --root .

heading-echo-topic-audit-test:
	$(PYTHON) tools/test_heading_echo_topic_audit.py

heading-runin-echo-audit:
	$(PYTHON) tools/heading_runin_echo_audit.py --root .

heading-runin-echo-audit-test:
	$(PYTHON) tools/test_heading_runin_echo_audit.py

# MD-LABEL-ECHO-01: a bullet's bold label must not be restated by its own body.
list-label-echo-audit:
	$(PYTHON) tools/list_label_echo_audit.py --root .

list-label-echo-audit-test:
	$(PYTHON) tools/test_list_label_echo_audit.py

# ARTICLE-NEIGHBORS-SELF-01, -WIDGET-01, -ORIENT-01: the Article neighbors widget is open, holds orientation
# only (no rule wording), and lists no Article's own subarticles (those go under *Article structure:*).
article-neighbors-self-audit:
	$(PYTHON) tools/article_neighbors_self_audit.py --root .

article-neighbors-self-audit-test:
	$(PYTHON) tools/test_article_neighbors_self_audit.py

# CHAPTER-TOPIC-01: a chapter is not cited by a number that no longer owns the topic beside it
# ("misconduct under Subcore 19-A": designation is Chapter Fourteen).
chapter-topic-cite-audit:
	$(PYTHON) tools/chapter_topic_cite_audit.py --root .

chapter-topic-cite-audit-test:
	$(PYTHON) tools/test_chapter_topic_cite_audit.py

# PART-D-TOPIC-01: a Part D Article number must own the topic named beside it
article-topic-cite-audit:
	$(PYTHON) tools/article_topic_cite_audit.py --root .

article-topic-cite-audit-test:
	$(PYTHON) tools/test_article_topic_cite_audit.py

# ARTICLE-RENUMBER-CHECK-01: run after renumbering Articles, before committing.
# Usage: make article-renumber-check BASE=<commit> MAP=XX=XVIII,XXI=XIX PART=core_04.030_rights_part_d.md [ALLOW="--allow FILE ..."]
article-renumber-check:
	$(PYTHON) tools/article_renumber_check.py --root . --base $(BASE) --map $(MAP) $(if $(PART),--part-file $(PART)) $(ALLOW)

article-renumber-check-test:
	$(PYTHON) tools/test_article_renumber_check.py

# PURPOSE-ECHO-01: a **Purpose:** line does not repeat the plain-terms line just above it.
purpose-echo-audit:
	$(PYTHON) tools/purpose_echo_audit.py --root .

purpose-echo-audit-test:
	$(PYTHON) tools/test_purpose_echo_audit.py

# CITE-TITLE-ECHO-01: a parenthetical cite title is not immediately echoed by trailing prose.
cite-title-echo-audit:
	$(PYTHON) tools/cite_title_echo_audit.py --root .

cite-title-echo-audit-test:
	$(PYTHON) tools/test_cite_title_echo_audit.py

# SUBARTICLE-FRAMING-01: the Aims/Tetrad framing is stated once in the Article intro, not repeated in a
# sub-Article body; a sub-Article's own points go in its Trace widget.
subarticle-framing-audit:
	$(PYTHON) tools/subarticle_framing_audit.py --root .

subarticle-framing-audit-test:
	$(PYTHON) tools/test_subarticle_framing_audit.py

# ARTICLE-LIST-ORDER-01: a list of Articles runs in Article order unless marked <!-- article-order: REASON -->.
article-list-order-audit:
	$(PYTHON) tools/article_list_order_audit.py --root .

article-list-order-audit-test:
	$(PYTHON) tools/test_article_list_order_audit.py

# VIS-CHART-SECNUM-09: a chart box puts its section number first ("§5 Title", not "Title — §5").
chart-section-number-audit:
	$(PYTHON) tools/chart_section_number_audit.py --root .

chart-section-number-audit-test:
	$(PYTHON) tools/test_chart_section_number_audit.py

chart-orientation-audit:
	$(PYTHON) tools/chart_orientation_audit.py --root .

chart-orientation-audit-test:
	$(PYTHON) tools/test_chart_orientation_audit.py

section-bullet-lead-audit:
	$(PYTHON) tools/section_bullet_lead_audit.py --root .

section-bullet-lead-audit-summary:
	$(PYTHON) tools/section_bullet_lead_audit.py --root . --summary

section-bullet-lead-audit-test:
	cd tools && $(PYTHON) test_section_bullet_lead_audit.py

section-split-audit:
	$(PYTHON) tools/section_split_audit.py --root .

section-split-audit-list:
	$(PYTHON) tools/section_split_audit.py --root . --list $(if $(SECTION_SPLIT_FOCUS),--focus $(SECTION_SPLIT_FOCUS))

section-split-audit-test:
	$(PYTHON) tools/test_section_split_audit.py

heading-format-audit:
	$(PYTHON) tools/heading_format_audit.py --root .

heading-format-audit-test:
	$(PYTHON) tools/test_heading_format_audit.py

chapter-s2-why-audit:
	$(PYTHON) tools/chapter_s2_why_audit.py --root .

chapter-s2-why-audit-test:
	cd tools && $(PYTHON) test_chapter_s2_why_audit.py

chapter-s1-purpose-audit:
	$(PYTHON) tools/chapter_s1_purpose_audit.py --root .

chapter-s1-purpose-audit-test:
	cd tools && $(PYTHON) test_chapter_s1_purpose_audit.py

plain-terms-first-audit:
	$(PYTHON) tools/plain_terms_first_audit.py --root .

plain-terms-first-audit-test:
	cd tools && $(PYTHON) test_plain_terms_first_audit.py

definition-member-list-audit:
	$(PYTHON) tools/definition_member_list_audit.py --root .

definition-member-list-audit-test:
	cd tools && $(PYTHON) test_definition_member_list_audit.py

chapter-cite-name-audit:
	$(PYTHON) tools/chapter_cite_name_audit.py --root .

chapter-cite-name-audit-test:
	cd tools && $(PYTHON) test_chapter_cite_name_audit.py

cite-title-in-link-audit:
	$(PYTHON) tools/cite_title_in_link_audit.py --root .

cite-title-in-link-audit-test:
	cd tools && $(PYTHON) test_cite_title_in_link_audit.py

fossil-anchor-audit:
	$(PYTHON) tools/fossil_anchor_audit.py --root .

fossil-anchor-audit-test:
	$(PYTHON) tools/test_fossil_anchor_audit.py

REGRESSION_TARGETS = \
	root-layout-audit \
	root-layout-audit-test \
	file-size-audit \
	file-size-audit-test \
	section-crossref-format-test \
	crossref-matrix-format-test \
	json-rows-test \
	front-door-audit \
	front-door-audit-test \
	edition-bump-test \
	reference-audit \
	measurement-anchor-audit \
	ch5-measurement-tier-audit \
	ch5-measurement-coverage-audit \
	doc-architecture-section-audit \
	support-doc-pointer-audit \
	steward-door-lockstep-audit \
	steward-door-lockstep-audit-test \
	materially-binding-act-record-validate \
	materially-binding-act-record-validate-test \
	cs4-inspectable-action-log-validate \
	cs4-inspectable-action-log-validate-test \
	sentience-status-adjudication-record-validate \
	sentience-status-adjudication-record-validate-test \
	chapter-number-audit \
	chapter-number-audit-test \
	section-label-anchor-audit \
	section-label-anchor-audit-test \
	section-cite-name-audit \
	section-cite-name-audit-test \
	subcore-cite-label-audit \
	subcore-cite-label-audit-test \
	wrapper-cite-audit \
	wrapper-cite-audit-test \
	corpus-ref-name-audit \
	corpus-ref-name-audit-test \
	violation-finding-audit \
	violation-finding-audit-test \
	body-qualified-audit \
	body-qualified-audit-test \
	ground-qualified-audit \
	ground-qualified-audit-test \
	record-qualified-audit \
	record-qualified-audit-test \
	record-kind-audit \
	record-kind-audit-test \
	reference-density-audit \
	reference-density-audit-test \
	structure-density-audit \
	structure-density-audit-test \
	long-bullet-list-audit \
	long-bullet-list-audit-test \
	custodian-signoff-audit \
	pending-tests-audit \
	pending-tests-audit-test \
	spelling-us-audit \
	spelling-us-audit-test \
	scope-qualified-audit \
	scope-qualified-audit-test \
	gate-qualified-audit \
	gate-qualified-audit-test \
	criterion-named-audit \
	criterion-named-audit-test \
	push-named-audit \
	push-named-audit-test \
	ch10-duplication-audit \
	ch10-duplication-audit-test \
	part-cite-chapter-audit \
	part-cite-chapter-audit-test \
	article-cite-gloss-audit \
	article-cite-gloss-audit-test \
	system-class-term-audit \
	system-class-term-audit-test \
	data-type-description-audit \
	data-type-description-audit-test \
	heading-echo-topic-audit \
	heading-echo-topic-audit-test \
	heading-runin-echo-audit \
	heading-runin-echo-audit-test \
	chart-section-number-audit \
	chart-section-number-audit-test \
	chart-orientation-audit \
	chart-orientation-audit-test \
	section-bullet-lead-audit \
	section-bullet-lead-audit-test \
	section-split-audit \
	section-split-audit-test \
	heading-format-audit \
	heading-format-audit-test \
	chapter-s2-why-audit \
	chapter-s2-why-audit-test \
	chapter-s1-purpose-audit \
	chapter-s1-purpose-audit-test \
	plain-terms-first-audit \
	plain-terms-first-audit-test \
	definition-member-list-audit \
	definition-member-list-audit-test \
	chapter-cite-name-audit \
	chapter-cite-name-audit-test \
	cite-title-in-link-audit \
	cite-title-in-link-audit-test \
	list-label-echo-audit \
	list-label-echo-audit-test \
	article-neighbors-self-audit \
	article-neighbors-self-audit-test \
	subarticle-framing-audit \
	subarticle-framing-audit-test \
	chapter-topic-cite-audit \
	chapter-topic-cite-audit-test \
	article-topic-cite-audit \
	article-topic-cite-audit-test \
	article-renumber-check-test \
	purpose-echo-audit \
	purpose-echo-audit-test \
	cite-title-echo-audit \
	cite-title-echo-audit-test \
	article-list-order-audit \
	article-list-order-audit-test \
	trace-routing-prose-audit-test \
	support-doc-pointer-audit-test \
	custodian-signoff-audit-test \
	subarticle-gloss-audit-test \
	file-top-placement-audit-test \
	in-paragraph-link-audit-test \
	router-bidirectional-audit-test \
	adopted-implementation-anatomy-audit-test \
	adopted-implementation-cite-audit-test \
	trace-dac-widget-order-audit-test \
	section-abbreviation-descriptor-audit-test \
	ch5-entry-format-audit-test \
	ch5-omac-format-audit-test \
	ch5-single-definition-audit-test \
	ch5-depends-on-audit-test \
	ch5-alphabetical-directory-audit-test \
	ch5-cluster-order-audit-test \
	ch5-o-scope-audit-test \
	ch5-measurement-stub-audit-test \
	ch5-cross-file-link-audit-test \
	ch5-dac-widget-audit-test \
	ch5-definitions-gravity-audit-test \
	ch5-measurement-tier-audit-test \
	ch5-constitutional-cluster-audit-test \
	ch5-trace-crosslink-audit-test \
	ch1-dac-order-audit-test \
	ch10-trace-audit-test \
	footer-audit-test \
	primitive-retirement-audit-test \
	cjs-operational-cluster-audit-test \
	cjs3-cluster-term-order-audit-test \
	prose-continuity-audit-test \
	lexical-vocabulary-audit-test \
	scenario-audit-test \
	ch1-cjs3-alignment-audit-test \
	ch1-ch5-alignment-audit-test \
	ch1-ch6-alignment-audit-test \
	measurement-anchor-audit-test \
	ch5-measurement-coverage-audit-test \
	disclaimer-inventory-test \
	owner-discipline-audit-test \
	ch4-ch9-pointer-audit-test \
	doc-architecture-section-audit-test \
	ci-cjs-relocation-audit-test \
	plain-language-audit-test \
	definition-appropriateness-audit-test \
	alignment-audit-test \
	audit-scope-check-test \
	copy-suffix-check-test \
	best-practices-check-test \
	scenario-catalog-check-test \
	family-map-audit-test \
	plain-terms-edition-test \
	reader-accessibility-test \
	boundary-chunks-test \
	print-pack-test \
	pages-corpus-index-test \
	ch3-worked-examples-test \
	ai-manifest-validate-test \
	corpus-paths-test \
	archive-logs-test \
	scoring-v1-test \
	definition-index-test \
	heading-anchor-href-test \
	definition-separator-format-test \
	cjs-odef-format-test \
	ch5-paths-test \
	generate-section-manifest-test \
	generate-definition-registry-test \
	generate-crossref-matrix-test \
	generate-section-crossref-test \
	emit-architecture-index-test \
	ch1-principle-definition-map-test \
	measurement-rollout-status-test \
	load-config-test \
	router-table-lib-test \
	family-map-lib-test \
	generate-hierarchy-map-test \
	chapter-number-helpers-test \
	ai-alignment-eval-score-test \
	generate-dependency-map-test \
	impl-link-report-test \
	principle-check-test \
	add-section-anchors-test \
	router-bidirectional-sync-test \
	trace-widget-numbering-test \
	rewrite-adopted-implementation-cites-test \
	chapter-insertion-diff-test \
	core-numbering-content-proof-test \
	renumber-corpus-chapters-test \
	inventory-doc-architecture-test \
	translation-audit-test \
	translation-link-repair-test \
	translation-preannouncement-test \
	ch5-translation-definition-audit-test \
	named-office-registry-test \
	section-migration-test \
	translation-cost-estimate-test \
	translation-definitions-test \
	translation-destination-links-test \
	translation-home-extract-test \
	translation-published-inventory-test \
	translation-remap-test \
	translation-stage-extract-test \
	translation-status-report-test \
	translation-terms-test \
	fossil-anchor-audit \
	fossil-anchor-audit-test \
	reference-audit-test \
	readability-audit-test \
	obligation-diff-test \
	anchor-heading-drift-audit \
	anchor-heading-drift-audit-test \
	time-reference-audit \
	time-reference-audit-test \
	time-window-lockstep-audit \
	time-window-lockstep-audit-test \
	primitive-retirement-audit \
	section-abbreviation-descriptor-audit \
	scenario-catalog-check \
	scenario-audit \
	corpus-markdown-audit \
	corpus-markdown-audit-test \
	ch3-worked-examples-check \
	local-markdown-fragment-audit \
	local-markdown-fragment-audit-test \
	external-link-audit \
	external-link-audit-test \
	footer-audit \
	nav-widget-spacer-audit \
	nav-widget-spacer-audit-test \
	trace-dac-widget-order-audit \
	widget-top-placement-audit \
	widget-top-placement-audit-test \
	file-top-placement-audit \
	file-top-placement-audit-adopted-implementation \
	family-map-audit \
	adopted-implementation-cite-audit \
	adopted-implementation-anatomy-audit \
	owner-line-audit \
	owner-line-audit-test \
	office-naming-audit \
	office-naming-audit-test \
	omac-list-audit \
	omac-list-audit-test \
	adopted-implementation-filename-audit \
	adopted-implementation-filename-audit-test \
	examples-link-audit \
	examples-link-audit-test \
	implementation-widget-audit \
	implementation-widget-audit-test \
	implementation-prose-audit \
	implementation-prose-audit-test \
	trace-routing-prose-audit \
	in-paragraph-link-audit \
	ch5-definitions-gravity-audit \
	ch5-o-scope-audit \
	ch5-depends-on-audit \
	ch5-measurement-stub-audit \
	ch5-trace-crosslink-audit \
	ch5-entry-format-audit \
	ch5-alphabetical-directory-audit \
	ch5-single-definition-audit \
	ch5-dac-widget-audit \
	ch5-cluster-order-audit \
	ch5-constitutional-cluster-audit \
	ch1-dac-order-audit \
	ch10-trace-audit \
	prose-continuity-audit \
	lexical-vocabulary-audit \
	easy-entry-jargon-audit \
	easy-entry-jargon-audit-test \
	cjs-operational-cluster-audit \
	cjs3-cluster-term-order-audit \
	ch1-cjs3-alignment-audit \
	router-bidirectional-audit \
	id-resolver-test \
	corpus-lookup-test \
	pages-site-test \
	parallel-norm-check-test \
	ai-manifest-validate \
	audit-registry-check \
	audit-scope-check \
	sync-local-test \
	audit-report-test

regression:
	$(PYTHON) tools/audit_report.py --root . --no-refresh

regression-serial:
	@status=0; \
	for target in $(REGRESSION_TARGETS); do \
		$(MAKE) $$target || status=$$?; \
	done; \
	exit $$status

regression-full:
	@status=0; \
	for target in regression front-door-freshness readability-audit; do \
		$(MAKE) $$target || status=$$?; \
	done; \
	exit $$status

# One line per audit category; only failing targets are expanded (AUDIT-REGISTRY-01 in doc_architecture.md).
# `audit-report` runs the same targets as `regression`; `audit-report-all` adds the audits outside the gate.
# Options: python3 tools/audit_report.py --help (--category, --changed, --base REF, --only-failing, --json, --list, --slowest N).
# Fast read-only pass before every commit (PREFLIGHT-01): the gate audits without the audit unit tests,
# failures only. `make audit-report` stays the full check before reporting completion.
preflight:
	$(PYTHON) tools/audit_report.py --root . --preflight

corpus-paths-test:
	$(PYTHON) tools/test_corpus_paths.py

definition-index-test:
	$(PYTHON) tools/test_definition_index.py

heading-anchor-href-test:
	$(PYTHON) tools/test_heading_anchor_href.py

definition-separator-format-test:
	$(PYTHON) tools/test_definition_separator_format.py

cjs-odef-format-test:
	$(PYTHON) tools/test_cjs_odef_format.py

ch5-paths-test:
	$(PYTHON) tools/test_ch5_paths.py

generate-section-manifest-test:
	$(PYTHON) tools/test_generate_section_manifest.py

generate-definition-registry-test:
	$(PYTHON) tools/test_generate_definition_registry.py

generate-crossref-matrix-test:
	$(PYTHON) tools/test_generate_crossref_matrix.py

generate-section-crossref-test:
	$(PYTHON) tools/test_generate_section_crossref.py

emit-architecture-index-test:
	$(PYTHON) tools/test_emit_architecture_index.py

ch1-principle-definition-map-test:
	$(PYTHON) tools/test_generate_ch1_principle_definition_map.py

measurement-rollout-status-test:
	$(PYTHON) tools/test_generate_measurement_rollout_status.py

load-config-test:
	$(PYTHON) tools/test_load_config.py

router-table-lib-test:
	$(PYTHON) tools/test_router_table_lib.py

family-map-lib-test:
	$(PYTHON) tools/test_family_map_lib.py

generate-hierarchy-map-test:
	$(PYTHON) tools/test_generate_hierarchy_map.py

chapter-number-helpers-test:
	$(PYTHON) tools/test_chapter_number_audit.py

ai-alignment-eval-score-test:
	$(PYTHON) tools/test_ai_alignment_eval_score.py

generate-dependency-map-test:
	$(PYTHON) tools/test_generate_dependency_map.py

impl-link-report-test:
	$(PYTHON) tools/test_impl_link_report.py

principle-check-test:
	$(PYTHON) tools/test_principle_check.py

add-section-anchors-test:
	$(PYTHON) tools/test_add_section_anchors.py

router-bidirectional-sync-test:
	$(PYTHON) tools/test_router_bidirectional_sync.py

trace-widget-numbering-test:
	$(PYTHON) tools/test_trace_widget_numbering.py

rewrite-adopted-implementation-cites-test:
	$(PYTHON) tools/test_rewrite_adopted_implementation_cites.py

chapter-insertion-diff-test:
	$(PYTHON) tools/test_chapter_insertion_diff.py

core-numbering-content-proof-test:
	$(PYTHON) tools/test_core_numbering_content_proof.py

renumber-corpus-chapters-test:
	$(PYTHON) tools/test_renumber_corpus_chapters.py

inventory-doc-architecture-test:
	$(PYTHON) tools/test_inventory_doc_architecture.py

translation-audit-test:
	$(PYTHON) tools/test_translation_audit.py

translation-link-repair-test:
	$(PYTHON) tools/test_translation_link_repair.py

translation-preannouncement-test:
	$(PYTHON) tools/test_translation_preannouncement.py

ch5-translation-definition-audit-test:
	$(PYTHON) tools/test_ch5_translation_definition_audit.py

named-office-registry-test:
	$(PYTHON) tools/test_named_office_registry.py

section-migration-test:
	$(PYTHON) tools/test_section_migration.py

translation-cost-estimate-test:
	$(PYTHON) tools/test_translation_cost_estimate.py

translation-definitions-test:
	$(PYTHON) tools/test_translation_definitions.py

translation-destination-links-test:
	$(PYTHON) tools/test_translation_destination_links.py

translation-home-extract-test:
	$(PYTHON) tools/test_translation_home_extract.py

translation-published-inventory-test:
	$(PYTHON) tools/test_translation_published_inventory.py

translation-remap-test:
	$(PYTHON) tools/test_translation_remap.py

translation-stage-extract-test:
	$(PYTHON) tools/test_translation_stage_extract.py

translation-status-report-test:
	$(PYTHON) tools/test_translation_status_report.py

translation-terms-test:
	$(PYTHON) tools/test_translation_terms.py

archive-logs:
	$(PYTHON) tools/archive_logs.py --root .

archive-logs-test:
	$(PYTHON) tools/test_archive_logs.py

audit-report: archive-logs
	$(PYTHON) tools/audit_report.py --root .

audit-report-all:
	$(PYTHON) tools/audit_report.py --root . --scope all

# Every audit-like target above must have a category in tools/architecture/audit_registry.json.
audit-registry-check:
	$(PYTHON) tools/audit_report.py --root . --check-registry

audit-scope-check:
	$(PYTHON) tools/audit_scope_probe.py --static

audit-scope-check-test:
	$(PYTHON) tools/test_audit_scope_probe.py

audit-scope-probe:
	$(PYTHON) tools/audit_scope_probe.py --jobs 6

evidence-prune:
	$(PYTHON) tools/prune_audit_evidence.py --root .

sync-local-test:
	$(PYTHON) tools/test_sync_local.py

audit-report-test:
	$(PYTHON) tools/test_audit_report.py
	$(PYTHON) tools/test_install_sync_agent.py
	$(PYTHON) tools/test_prune_audit_evidence.py
	$(PYTHON) tools/test_ch1_cjs3_live_map.py
	$(PYTHON) tools/test_audit_baseline.py

reference-audit-evidence:
	$(PYTHON) tools/reference_audit.py --root . --write-evidence
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

prose-continuity-audit-evidence:
	$(PYTHON) tools/prose_continuity_audit.py --root . --write-evidence
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

lexical-vocabulary-audit-evidence:
	$(PYTHON) tools/lexical_vocabulary_audit.py --root . --write-evidence
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

ci-cjs-relocation-audit-evidence:
	$(PYTHON) tools/ci_cjs_relocation_audit.py --root . --output-dir evidence/$(shell date +%F)
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

readability-audit:
	$(PYTHON) tools/readability_audit.py --root . --max-grade $(READABILITY_MAX_GRADE)

readability-audit-with-gloss:
	$(PYTHON) tools/readability_audit.py --root . --max-grade $(READABILITY_MAX_GRADE) --with-subarticle-gloss

readability-audit-evidence:
	$(PYTHON) tools/readability_audit.py --root . --write-evidence --max-grade $(READABILITY_MAX_GRADE)
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

readability-top-candidates:
	$(PYTHON) tools/readability_audit.py --root . --top-candidates 50 --max-grade $(READABILITY_MAX_GRADE)

readability-top-candidates-evidence:
	$(PYTHON) tools/readability_audit.py --root . --top-candidates 50 --write-candidates-evidence --max-grade $(READABILITY_MAX_GRADE)
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

plain-language-audit-evidence:
	$(PYTHON) tools/plain_language_audit.py --root . --write-evidence
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

best-practices-check:
	$(PYTHON) tools/best_practices_check.py --root .

best-practices-check-test:
	$(PYTHON) tools/test_best_practices_check.py

best-practices-check-evidence:
	$(PYTHON) tools/best_practices_check.py --root . --write-evidence
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

todo-close-check: reference-audit-evidence

# SCORING-v1 (see project/CONSTITUTIONAL_REGRESSION_SCENARIOS.md section 10).
# Example:
#   make scoring-v1 ARGS='--rights 8.8 --contestability 8.2 --enforcement 8.1 --boundary 8.7 --epistemic 8.5 --continuity 8.0 --markdown'
scoring-v1:
	$(PYTHON) tools/scoring_v1.py $(ARGS)

scoring-v1-test:
	$(PYTHON) tools/test_scoring_v1.py

# AI alignment eval (advisory; see implementation/AI_ALIGNMENT_EVAL_FRAMEWORK.md).
# Example:
#   make ai-alignment-eval
#   make ai-alignment-eval RUNS=path/to/runs.json
#   make ai-alignment-eval-evidence RUNS=path/to/runs.json
ai-alignment-eval:
	$(PYTHON) tools/ai_alignment_eval_score.py --root . --runs $(if $(RUNS),$(RUNS),$(AI_ALIGNMENT_EVAL_RUNS))

ai-alignment-eval-evidence:
	$(PYTHON) tools/ai_alignment_eval_score.py --root . --runs $(if $(RUNS),$(RUNS),$(AI_ALIGNMENT_EVAL_RUNS)) --write-evidence
	@$(PYTHON) tools/prune_audit_evidence.py --root . --quiet

# AI Corpus Manifest Generation and Maintenance
# These targets generate/update the ai_corpus/ derived indexes

ai-manifest-generate:
	@echo "Generating AI corpus manifests..."
	$(PYTHON) tools/generate_section_manifest.py --root . --output ai_corpus/indexes/section_manifest.json
	$(PYTHON) tools/generate_definition_registry.py --root . --output ai_corpus/indexes/definition_registry.json
	$(PYTHON) tools/generate_crossref_matrix.py --root . --output ai_corpus/indexes/crossref_matrix.json
	$(PYTHON) tools/generate_section_crossref.py --root . --output ai_corpus/indexes/section_crossref.json
	$(PYTHON) tools/generate_id_resolver.py --root . --output ai_corpus/indexes/id_resolver.json
	$(PYTHON) tools/generate_dependency_map.py --root . --output ai_corpus/visualization/dependency_map.mmd
	$(PYTHON) tools/emit_architecture_index.py --root .
	@echo "Manifests generated successfully."

id-resolver-test:
	$(PYTHON) tools/test_generate_id_resolver.py

corpus-lookup-test:
	$(PYTHON) tools/test_corpus_lookup.py

.PHONY: translation-status-report translation-status-update translation-terms translation-terms-update translation-terms-test

translation-status-report:
	$(PYTHON) tools/translation_status_report.py $(TRANSLATION_ARGS)

translation-status-update:
	$(PYTHON) tools/translation_status_report.py --write

translation-terms:
	$(PYTHON) tools/translation_terms.py $(TRANSLATION_ARGS)

translation-terms-update:
	$(PYTHON) tools/translation_terms.py --write

.PHONY: translation-audit translation-freshness-audit translation-structure-audit translation-link-audit translation-terminology-audit translation-manifest-init translation-manifest-sync translation-preannouncement-check

translation-audit:
	$(PYTHON) tools/translation_audit.py all

translation-freshness-audit:
	$(PYTHON) tools/translation_audit.py freshness

translation-structure-audit:
	$(PYTHON) tools/translation_audit.py structure

translation-link-audit:
	$(PYTHON) tools/translation_audit.py links

translation-terminology-audit:
	$(PYTHON) tools/translation_audit.py terminology --verbose

translation-manifest-init:
	$(PYTHON) tools/translation_audit.py manifest-init

translation-manifest-sync:
	$(PYTHON) tools/translation_audit.py manifest-sync

translation-preannouncement-check:
	$(PYTHON) tools/translation_preannouncement.py $(TRANSLATION_ARGS)

ai-manifest-validate:
	@echo "Validating AI corpus manifest freshness..."
	$(PYTHON) tools/validate_ai_manifests.py --root . --check-freshness

ai-manifest-validate-test:
	$(PYTHON) tools/test_validate_ai_manifests.py

ai-manifest-regenerate: ai-manifest-generate
	@echo "Regenerating all AI corpus indexes from source..."
	@echo "Note: Ensure you have committed source changes before regenerating."

ai-corpus-sync: ai-manifest-generate
	@echo "AI corpus synchronized with source files."
	@echo "Remember to commit both source and ai_corpus/ changes together."

# Help target for AI corpus maintenance
ai-corpus-help:
	@echo "AI Corpus Maintenance Commands:"
	@echo "  make ai-manifest-generate    - Generate all AI corpus manifests"
	@echo "  make ai-manifest-validate    - Check if manifests are up to date"
	@echo "  make ai-manifest-regenerate  - Force regeneration of all manifests"
	@echo "  make ai-corpus-sync          - Sync ai_corpus/ with source (alias)"
	@echo "  make id-resolver-test        - Tests for id_resolver and section_crossref"
	@echo "  make corpus-lookup-test      - Tests for tools/corpus_lookup.py primitives"
	@echo "  make reader-accessibility    - Rights Floor sheet, definition lookup, spine pack, next-step classes"
	@echo "  make boundary-chunks         - Safe split spans for retrieve (token overlap; embeddings postponed)"
	@echo "  make print-pack              - One-file print pack (Preamble, wall sheet, process chain, sample brief)"
	@echo "  make pages-corpus-index      - GitHub Pages index of core_* blob links"
	@echo "  make pages-site              - Local preview only: assemble the Pages render (gitignored _pages_site/); CI rebuilds it on deploy"
	@echo "  make pages-deploy-gate       - Checks the Pages workflow runs before every deploy"
	@echo ""
	@echo "Maintenance Rules:"
	@echo "  1. Edit source files in root directory only"
	@echo "  2. Run 'make ai-corpus-sync' after source edits"
	@echo "  3. Commit both source and ai_corpus/ together"
	@echo "  4. Never edit ai_corpus/ files directly"
	@echo "  5. make regression includes ai-manifest-validate"

.PHONY: section-split-audit section-split-audit-list section-split-audit-test heading-format-audit heading-format-audit-test
.PHONY: long-bullet-list-audit long-bullet-list-audit-test custodian-signoff-audit signoff-changes signoff-ready support-docs-inventory gate-qualified-audit gate-qualified-audit-test pending-tests-audit pending-tests-audit-test

.PHONY: office-naming-audit office-naming-audit-test
office-naming-audit:
	$(PYTHON) tools/office_naming_audit.py --root .

office-naming-audit-test:
	$(PYTHON) tools/test_office_naming_audit.py
