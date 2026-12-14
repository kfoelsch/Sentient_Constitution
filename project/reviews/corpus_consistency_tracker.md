# Implementation corpus consistency review tracker

Working file, not corpus text. Started 2026-12-14 for the custodian's pre-announcement pass over the four implementation corpora (CJS, CS, CI, CF), after the subcore pass in [subcore_consistency_tracker.md](subcore_consistency_tracker.md).

**Standard:** [CONSISTENCY-CHECK-01](../../doc_architecture.md#consistency-check-before-editing-consistency-check-01), the same routine as the subcore pass.

**What each check covers:**
1. the core and subcore text the file implements or cites: stale chapter names and codes, broken or unnamed pointers, and restatements that drift from the owner text;
2. the other implementation files that cite it;
3. house style: placement block, plain-terms lines, Trace blocks, long lists grouped, plain wording; and
4. **migration to the subcore (custodian, 2026-12-14):** binding content (a duty, authority, threshold, clock, or scope that adopters cannot change) that belongs in the subcore rather than in implementation text. Each candidate is a decision for the custodian, since moving it changes which layer owns the rule.

**Reporting (custodian, 2026-12-14):** files with cleanup only are committed and the pass moves on. Decisions go to the custodian one card at a time, with cleanup given as a count.

**Statuses:** Not checked · Checked · Done.

**Order:** Joint Structure first (it carries the shared operational terms), then Systems, Institutions, and Forum, each hub file before its numbered files.

| # | File | Status | Notes |
|---|---|---|---|
| 1 | [corpus_joint_structure.md](../../corpus_joint_structure.md) | Done |  |
| 2 | [cjs_00.105_registry_and_reading_rules.md](../../corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md) | Checked | Migration candidate: "promptly" reading rule (§4) |  |
| 3 | [cjs_00.110_scope_purpose_boundary_interface.md](../../corpus_joint_structure/cjs_00.110_scope_purpose_boundary_interface.md) | Not checked |  |
| 4 | [cjs_03.105_cross_implementation_operational_terms.md](../../corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md) | Not checked |  |
| 5 | [cjs_03.110_oversight_operations.md](../../corpus_joint_structure/cjs_03.110_oversight_operations.md) | Not checked |  |
| 6 | [cjs_03.115_audit_process.md](../../corpus_joint_structure/cjs_03.115_audit_process.md) | Not checked |  |
| 7 | [cjs_03.120_participation_operations.md](../../corpus_joint_structure/cjs_03.120_participation_operations.md) | Not checked |  |
| 8 | [cjs_03.125_accountability_operations.md](../../corpus_joint_structure/cjs_03.125_accountability_operations.md) | Not checked |  |
| 9 | [cjs_03.130_continuity_operations.md](../../corpus_joint_structure/cjs_03.130_continuity_operations.md) | Not checked |  |
| 10 | [cjs_03.135_integrative_operations.md](../../corpus_joint_structure/cjs_03.135_integrative_operations.md) | Not checked |  |
| 11 | [cjs_03.140_odef_parse_mechanics.md](../../corpus_joint_structure/cjs_03.140_odef_parse_mechanics.md) | Not checked |  |
| 12 | [cjs_06.105_support_hosting_classification.md](../../corpus_joint_structure/cjs_06.105_support_hosting_classification.md) | Not checked |  |
| 13 | [cjs_14.105_application_vignettes.md](../../corpus_joint_structure/cjs_14.105_application_vignettes.md) | Not checked |  |
| 14 | [cjs_24.105_drafting_contracts.md](../../corpus_joint_structure/cjs_24.105_drafting_contracts.md) | Not checked |  |
| 15 | [cjs_24.110_specific_joint_interlocks.md](../../corpus_joint_structure/cjs_24.110_specific_joint_interlocks.md) | Not checked |  |
| 16 | [cjs_reader_guide.md](../../corpus_joint_structure/cjs_reader_guide.md) | Done |  |
| 17 | [corpus_systems.md](../../corpus_systems.md) | Done |  |
| 18 | [cs_00.305_registry_and_reading_rules.md](../../corpus_systems/cs_00.305_registry_and_reading_rules.md) | Not checked |  |
| 19 | [cs_00.310_scope_purpose_identifier_rules.md](../../corpus_systems/cs_00.310_scope_purpose_identifier_rules.md) | Not checked |  |
| 20 | [cs_04.305_information_types_and_handling.md](../../corpus_systems/cs_04.305_information_types_and_handling.md) | Not checked |  |
| 21 | [cs_04.315_comprehensibility_complexity_stewardship.md](../../corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md) | Not checked |  |
| 22 | [cs_04.320_justice_safeguards_restitution_rehabilitation.md](../../corpus_systems/cs_04.320_justice_safeguards_restitution_rehabilitation.md) | Not checked |  |
| 23 | [cs_04.325_adaptive_sustainability_ecosystem_resilience.md](../../corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md) | Not checked |  |
| 24 | [cs_04.330_decentralized_continuity_partition_resilience.md](../../corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md) | Not checked |  |
| 25 | [cs_04.335_resource_allocation_funding_stewardship.md](../../corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md) | Not checked |  |
| 26 | [cs_04.340_system_requirements.md](../../corpus_systems/cs_04.340_system_requirements.md) | Not checked |  |
| 27 | [cs_04.345_design_testing_verification_deployment.md](../../corpus_systems/cs_04.345_design_testing_verification_deployment.md) | Not checked |  |
| 28 | [cs_04.350_adoption_transition_constitution_migration_governance.md](../../corpus_systems/cs_04.350_adoption_transition_constitution_migration_governance.md) | Not checked |  |
| 29 | [cs_04.355_subversion_response_replacement_reconstitution.md](../../corpus_systems/cs_04.355_subversion_response_replacement_reconstitution.md) | Not checked |  |
| 30 | [cs_08.305_system_classification_machinery.md](../../corpus_systems/cs_08.305_system_classification_machinery.md) | Not checked |  |
| 31 | [cs_08.315_system_alignment_certification_run_sheet.md](../../corpus_systems/cs_08.315_system_alignment_certification_run_sheet.md) | Not checked |  |
| 32 | [cs_08.320_system_alignment_certification_illustrations.md](../../corpus_systems/cs_08.320_system_alignment_certification_illustrations.md) | Not checked |  |
| 33 | [cs_20.305_critical_system_stewardship.md](../../corpus_systems/cs_20.305_critical_system_stewardship.md) | Not checked |  |
| 34 | [corpus_institutions.md](../../corpus_institutions.md) | Done |  |
| 35 | [ci_00.205_registry_and_reading_rules.md](../../corpus_institutions/ci_00.205_registry_and_reading_rules.md) | Not checked |  |
| 36 | [ci_00.210_scope_purpose_legitimacy_interface.md](../../corpus_institutions/ci_00.210_scope_purpose_legitimacy_interface.md) | Not checked |  |
| 37 | [ci_00.215_compliance_mapping_stable_registry.md](../../corpus_institutions/ci_00.215_compliance_mapping_stable_registry.md) | Not checked |  |
| 38 | [ci_04.205_transparency_participation_accessible_pathways.md](../../corpus_institutions/ci_04.205_transparency_participation_accessible_pathways.md) | Not checked |  |
| 39 | [ci_04.210_public_revenue_fees_recurring_charges_billing_integrity.md](../../corpus_institutions/ci_04.210_public_revenue_fees_recurring_charges_billing_integrity.md) | Not checked |  |
| 40 | [ci_04.215_resource_stewardship_incentive_integrity.md](../../corpus_institutions/ci_04.215_resource_stewardship_incentive_integrity.md) | Not checked |  |
| 41 | [ci_04.220_neurodiversity_disability_justice_trauma_informed_participation.md](../../corpus_institutions/ci_04.220_neurodiversity_disability_justice_trauma_informed_participation.md) | Not checked |  |
| 42 | [ci_04.225_care_labor_dependent_support_respite_care_economy_fairness.md](../../corpus_institutions/ci_04.225_care_labor_dependent_support_respite_care_economy_fairness.md) | Not checked |  |
| 43 | [ci_04.230_end_of_life_continuity_memorial_dignity_posthumous_data.md](../../corpus_institutions/ci_04.230_end_of_life_continuity_memorial_dignity_posthumous_data.md) | Not checked |  |
| 44 | [ci_04.235_collective_public_health_epidemic_response_addiction_informed_care.md](../../corpus_institutions/ci_04.235_collective_public_health_epidemic_response_addiction_informed_care.md) | Not checked |  |
| 45 | [ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md](../../corpus_institutions/ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md) | Not checked |  |
| 46 | [ci_04.245_relational_coercive_control_intimate_power_anti_domination.md](../../corpus_institutions/ci_04.245_relational_coercive_control_intimate_power_anti_domination.md) | Not checked |  |
| 47 | [ci_04.250_community_life_voluntary_association_non_instrumental_time.md](../../corpus_institutions/ci_04.250_community_life_voluntary_association_non_instrumental_time.md) | Not checked |  |
| 48 | [ci_04.255_commons_cooperatives_mutual_aid_non_market_governance.md](../../corpus_institutions/ci_04.255_commons_cooperatives_mutual_aid_non_market_governance.md) | Not checked |  |
| 49 | [ci_04.260_place_based_stewardship_indigenous_continuity_consultation.md](../../corpus_institutions/ci_04.260_place_based_stewardship_indigenous_continuity_consultation.md) | Not checked |  |
| 50 | [ci_04.265_innovation_reward_disclosure_anti_enclosure.md](../../corpus_institutions/ci_04.265_innovation_reward_disclosure_anti_enclosure.md) | Not checked |  |
| 51 | [ci_04.270_scientific_publication_peer_review_replication_evidence_stewardship.md](../../corpus_institutions/ci_04.270_scientific_publication_peer_review_replication_evidence_stewardship.md) | Not checked |  |
| 52 | [ci_04.275_adoption_transition_governance_institutional_evolution.md](../../corpus_institutions/ci_04.275_adoption_transition_governance_institutional_evolution.md) | Not checked |  |
| 53 | [ci_06.205_institutional_design_separation_of_powers.md](../../corpus_institutions/ci_06.205_institutional_design_separation_of_powers.md) | Not checked |  |
| 54 | [ci_06.210_conflict_integrity_anti_capture_anti_corruption.md](../../corpus_institutions/ci_06.210_conflict_integrity_anti_capture_anti_corruption.md) | Not checked |  |
| 55 | [ci_06.215_oversight_assurance_controls_evidence.md](../../corpus_institutions/ci_06.215_oversight_assurance_controls_evidence.md) | Not checked |  |
| 56 | [ci_08.210_classification_linked_institutional_obligations.md](../../corpus_institutions/ci_08.210_classification_linked_institutional_obligations.md) | Not checked |  |
| 57 | [ci_12.210_institutional_failure_dissolution.md](../../corpus_institutions/ci_12.210_institutional_failure_dissolution.md) | Not checked |  |
| 58 | [ci_16.205_procedure_integrity_contestability_secondary_review.md](../../corpus_institutions/ci_16.205_procedure_integrity_contestability_secondary_review.md) | Not checked |  |
| 59 | [ci_16.210_cross_institution_coordination_escalation.md](../../corpus_institutions/ci_16.210_cross_institution_coordination_escalation.md) | Not checked |  |
| 60 | [ci_19.205_institutional_accountability_sanctions.md](../../corpus_institutions/ci_19.205_institutional_accountability_sanctions.md) | Not checked |  |
| 61 | [ci_19.210_remedy_systems_institutional_redress_capacity.md](../../corpus_institutions/ci_19.210_remedy_systems_institutional_redress_capacity.md) | Not checked |  |
| 62 | [ci_20.205_appointment_competency_rotation_removal.md](../../corpus_institutions/ci_20.205_appointment_competency_rotation_removal.md) | Not checked |  |
| 63 | [corpus_forum.md](../../corpus_forum.md) | Done |  |
| 64 | [cf_00.405_registry_and_reading_rules.md](../../corpus_forum/cf_00.405_registry_and_reading_rules.md) | Not checked |  |
| 65 | [cf_00.410_scope_authority_boundary_rules.md](../../corpus_forum/cf_00.410_scope_authority_boundary_rules.md) | Not checked |  |
| 66 | [cf_16.405_forum_formation_chamber_structure.md](../../corpus_forum/cf_16.405_forum_formation_chamber_structure.md) | Not checked |  |
| 67 | [cf_16.410_panel_formation_disclosure_recusal_bench_constitution.md](../../corpus_forum/cf_16.410_panel_formation_disclosure_recusal_bench_constitution.md) | Not checked |  |
| 68 | [cf_16.415_routing_operations_transfer_certification_representative_treatment.md](../../corpus_forum/cf_16.415_routing_operations_transfer_certification_representative_treatment.md) | Not checked |  |
| 69 | [cf_16.420_appeal_secondary_review_exhaustion_pathways.md](../../corpus_forum/cf_16.420_appeal_secondary_review_exhaustion_pathways.md) | Not checked |  |
| 70 | [cf_16.425_integrity_safeguards_anti_capture_anti_self_judging.md](../../corpus_forum/cf_16.425_integrity_safeguards_anti_capture_anti_self_judging.md) | Not checked |  |
| 71 | [cf_16.430_forum_forensic_analytical_support.md](../../corpus_forum/cf_16.430_forum_forensic_analytical_support.md) | Not checked |  |
| 72 | [cf_16.435_independent_investigative_service_prosecution_interface.md](../../corpus_forum/cf_16.435_independent_investigative_service_prosecution_interface.md) | Not checked |  |
| 73 | [cf_16.440_technical_specialist_forums_specialist_chambers.md](../../corpus_forum/cf_16.440_technical_specialist_forums_specialist_chambers.md) | Not checked |  |
| 74 | [cf_16.445_performance_backlog_publication_accessibility.md](../../corpus_forum/cf_16.445_performance_backlog_publication_accessibility.md) | Not checked |  |
| 75 | [cf_16.450_forum_continuity.md](../../corpus_forum/cf_16.450_forum_continuity.md) | Not checked |  |
| 76 | [cf_16.455_fallback_operation.md](../../corpus_forum/cf_16.455_fallback_operation.md) | Not checked |  |
| 77 | [cf_16.460_emergency_adjudication.md](../../corpus_forum/cf_16.460_emergency_adjudication.md) | Not checked |  |
| 78 | [cf_16.465_standard_records_forms_evidence_artifacts.md](../../corpus_forum/cf_16.465_standard_records_forms_evidence_artifacts.md) | Not checked |  |
| 79 | [cf_16.470_staffing_reserve_capacity_structural_records.md](../../corpus_forum/cf_16.470_staffing_reserve_capacity_structural_records.md) | Not checked |  |
| 80 | [cf_16.475_sentience_status_record.md](../../corpus_forum/cf_16.475_sentience_status_record.md) | Not checked |  |
