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
| 2 | [cjs_00.105_registry_and_reading_rules.md](../../z_corpus_joint_structure/cjs_00.105_registry_and_reading_rules.md) | Done | Migrated "promptly" rule to Subcore 3-L (move 1652) |
| 3 | [cjs_00.110_scope_purpose_boundary_interface.md](../../z_corpus_joint_structure/cjs_00.110_scope_purpose_boundary_interface.md) | Done |  |
| 4 | [cjs_03.105_cross_implementation_operational_terms.md](../../z_corpus_joint_structure/cjs_03.105_cross_implementation_operational_terms.md) | Done |  |
| 5 | [cjs_03.110_oversight_operations.md](../../z_corpus_joint_structure/cjs_03.110_oversight_operations.md) | Done |  |
| 6 | [cjs_03.115_audit_process.md](../../z_corpus_joint_structure/cjs_03.115_audit_process.md) | Done |  |
| 7 | [cjs_03.120_participation_operations.md](../../z_corpus_joint_structure/cjs_03.120_participation_operations.md) | Done |  |
| 8 | [cjs_03.125_accountability_operations.md](../../z_corpus_joint_structure/cjs_03.125_accountability_operations.md) | Done |  |
| 9 | [cjs_03.130_continuity_operations.md](../../z_corpus_joint_structure/cjs_03.130_continuity_operations.md) | Done |  |
| 10 | [cjs_03.135_integrative_operations.md](../../z_corpus_joint_structure/cjs_03.135_integrative_operations.md) | Done |  |
| 11 | [cjs_03.140_odef_parse_mechanics.md](../../z_corpus_joint_structure/cjs_03.140_odef_parse_mechanics.md) | Done |  |
| 12 | [cjs_06.105_support_hosting_classification.md](../../z_corpus_joint_structure/cjs_06.105_support_hosting_classification.md) | Done |  |
| 13 | [cjs_14.105_application_vignettes.md](../../z_corpus_joint_structure/cjs_14.105_application_vignettes.md) | Done |  |
| 14 | [cjs_23.105_drafting_contracts.md](../../z_corpus_joint_structure/cjs_23.105_drafting_contracts.md) | Done |  |
| 15 | [cjs_23.110_specific_joint_interlocks.md](../../z_corpus_joint_structure/cjs_23.110_specific_joint_interlocks.md) | Done |  |
| 16 | [cjs_reader_guide.md](../../z_corpus_joint_structure/cjs_reader_guide.md) | Done |  |
| 17 | [corpus_systems.md](../../corpus_systems.md) | Done |  |
| 18 | [cs_00.305_registry_and_reading_rules.md](../../z_corpus_systems/cs_00.305_registry_and_reading_rules.md) | Done |  |
| 19 | [cs_00.310_scope_purpose_identifier_rules.md](../../z_corpus_systems/cs_00.310_scope_purpose_identifier_rules.md) | Done |  |
| 20 | [cs_04.305_information_types_and_handling.md](../../z_corpus_systems/cs_04.305_information_types_and_handling.md) | Done |  |
| 21 | [cs_04.315_comprehensibility_complexity_stewardship.md](../../z_corpus_systems/cs_04.315_comprehensibility_complexity_stewardship.md) | Done |  |
| 22 | [cs_04.320_justice_safeguards_restitution_rehabilitation.md](../../z_corpus_systems/cs_04.320_justice_safeguards_restitution_rehabilitation.md) | Done |  |
| 23 | [cs_04.325_adaptive_sustainability_ecosystem_resilience.md](../../z_corpus_systems/cs_04.325_adaptive_sustainability_ecosystem_resilience.md) | Done |  |
| 24 | [cs_04.330_decentralized_continuity_partition_resilience.md](../../z_corpus_systems/cs_04.330_decentralized_continuity_partition_resilience.md) | Done |  |
| 25 | [cs_04.335_resource_allocation_funding_stewardship.md](../../z_corpus_systems/cs_04.335_resource_allocation_funding_stewardship.md) | Done |  |
| 26 | [cs_04.340_system_requirements.md](../../z_corpus_systems/cs_04.340_system_requirements.md) | Done |  |
| 27 | [cs_04.345_design_testing_verification_deployment.md](../../z_corpus_systems/cs_04.345_design_testing_verification_deployment.md) | Done |  |
| 28 | [cs_04.350_adoption_transition_constitution_migration_governance.md](../../z_corpus_systems/cs_04.350_adoption_transition_constitution_migration_governance.md) | Done |  |
| 29 | [cs_04.355_subversion_response_replacement_reconstitution.md](../../z_corpus_systems/cs_04.355_subversion_response_replacement_reconstitution.md) | Done |  |
| 30 | [cs_08.305_system_classification_machinery.md](../../z_corpus_systems/cs_08.305_system_classification_machinery.md) | Done |  |
| 31 | [cs_08.315_system_alignment_certification_run_sheet.md](../../z_corpus_systems/cs_08.315_system_alignment_certification_run_sheet.md) | Done |  |
| 32 | [cs_08.320_system_alignment_certification_illustrations.md](../../z_corpus_systems/cs_08.320_system_alignment_certification_illustrations.md) | Done |  |
| 33 | [cs_19.305_critical_system_stewardship.md](../../z_corpus_systems/cs_19.305_critical_system_stewardship.md) | Done |  |
| 34 | [corpus_institutions.md](../../corpus_institutions.md) | Done |  |
| 35 | [ci_00.205_registry_and_reading_rules.md](../../z_corpus_institutions/ci_00.205_registry_and_reading_rules.md) | Done |  |
| 36 | [ci_00.210_scope_purpose_legitimacy_interface.md](../../z_corpus_institutions/ci_00.210_scope_purpose_legitimacy_interface.md) | Done |  |
| 37 | [ci_00.215_compliance_mapping_stable_registry.md](../../z_corpus_institutions/ci_00.215_compliance_mapping_stable_registry.md) | Done |  |
| 38 | [ci_04.205_transparency_participation_accessible_pathways.md](../../z_corpus_institutions/ci_04.205_transparency_participation_accessible_pathways.md) | Done |  |
| 39 | [ci_04.210_public_revenue_fees_recurring_charges_billing_integrity.md](../../z_corpus_institutions/ci_04.210_public_revenue_fees_recurring_charges_billing_integrity.md) | Done |  |
| 40 | [ci_04.215_resource_stewardship_incentive_integrity.md](../../z_corpus_institutions/ci_04.215_resource_stewardship_incentive_integrity.md) | Done | Malus and clawback aligned with Public Compensation Office (custodian, 2026-12-14) |
| 41 | [ci_04.220_neurodiversity_disability_justice_trauma_informed_participation.md](../../z_corpus_institutions/ci_04.220_neurodiversity_disability_justice_trauma_informed_participation.md) | Done |  |
| 42 | [ci_04.225_care_labor_dependent_support_respite_care_economy_fairness.md](../../z_corpus_institutions/ci_04.225_care_labor_dependent_support_respite_care_economy_fairness.md) | Done |  |
| 43 | [ci_04.230_end_of_life_continuity_memorial_dignity_posthumous_data.md](../../z_corpus_institutions/ci_04.230_end_of_life_continuity_memorial_dignity_posthumous_data.md) | Done |  |
| 44 | [ci_04.235_collective_public_health_epidemic_response_addiction_informed_care.md](../../z_corpus_institutions/ci_04.235_collective_public_health_epidemic_response_addiction_informed_care.md) | Done |  |
| 45 | [ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md](../../z_corpus_institutions/ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md) | Done |  |
| 46 | [ci_04.245_relational_coercive_control_intimate_power_anti_domination.md](../../z_corpus_institutions/ci_04.245_relational_coercive_control_intimate_power_anti_domination.md) | Done |  |
| 47 | [ci_04.250_community_life_voluntary_association_non_instrumental_time.md](../../z_corpus_institutions/ci_04.250_community_life_voluntary_association_non_instrumental_time.md) | Done |  |
| 48 | [ci_04.255_commons_cooperatives_mutual_aid_non_market_governance.md](../../z_corpus_institutions/ci_04.255_commons_cooperatives_mutual_aid_non_market_governance.md) | Done |  |
| 49 | [ci_04.260_place_based_stewardship_indigenous_continuity_consultation.md](../../z_corpus_institutions/ci_04.260_place_based_stewardship_indigenous_continuity_consultation.md) | Done |  |
| 50 | [ci_04.265_innovation_reward_disclosure_anti_enclosure.md](../../z_corpus_institutions/ci_04.265_innovation_reward_disclosure_anti_enclosure.md) | Done | Default fee curve kept in CI-4.265 (custodian, 2026-12-14) |
| 51 | [ci_04.270_scientific_publication_peer_review_replication_evidence_stewardship.md](../../z_corpus_institutions/ci_04.270_scientific_publication_peer_review_replication_evidence_stewardship.md) | Done |  |
| 52 | [ci_04.275_adoption_transition_governance_institutional_evolution.md](../../z_corpus_institutions/ci_04.275_adoption_transition_governance_institutional_evolution.md) | Done | Attainment-ledger rules moved to Subcore 4-G §11 (custodian, 2026-12-14) |
| 53 | [ci_06.205_institutional_design_separation_of_powers.md](../../z_corpus_institutions/ci_06.205_institutional_design_separation_of_powers.md) | Checked | Cleanup applied; migration candidates for custodian review: §1 non-delegable governing duties and §6.5 Tier A Emergency 3-day substitution check bound |
| 54 | [ci_06.210_conflict_integrity_anti_capture_anti_corruption.md](../../z_corpus_institutions/ci_06.210_conflict_integrity_anti_capture_anti_corruption.md) | Done |  |
| 55 | [ci_06.215_oversight_assurance_controls_evidence.md](../../z_corpus_institutions/ci_06.215_oversight_assurance_controls_evidence.md) | Done |  |
| 56 | [ci_08.210_classification_linked_institutional_obligations.md](../../z_corpus_institutions/ci_08.210_classification_linked_institutional_obligations.md) | Done |  |
| 57 | [ci_12.210_institutional_failure_dissolution.md](../../z_corpus_institutions/ci_12.210_institutional_failure_dissolution.md) | Checked | Migration candidate: consequence and dissolution procedure (with CI-18.205), card to follow |
| 58 | [ci_15.205_procedure_integrity_contestability_secondary_review.md](../../z_corpus_institutions/ci_15.205_procedure_integrity_contestability_secondary_review.md) | Done |  |
| 59 | [ci_15.210_cross_institution_coordination_escalation.md](../../z_corpus_institutions/ci_15.210_cross_institution_coordination_escalation.md) | Done |  |
| 60 | [ci_18.205_institutional_accountability_sanctions.md](../../z_corpus_institutions/ci_18.205_institutional_accountability_sanctions.md) | Checked | Migration candidate with CI-12.210: consequence ladder and dissolution, card to follow |
| 61 | [ci_18.210_remedy_systems_institutional_redress_capacity.md](../../z_corpus_institutions/ci_18.210_remedy_systems_institutional_redress_capacity.md) | Done |  |
| 62 | [ci_19.205_appointment_competency_rotation_removal.md](../../z_corpus_institutions/ci_19.205_appointment_competency_rotation_removal.md) | Done | Moved: §6 to Subcore 6-A §7, §7 to Subcore 11-A §4.6, §9 to Subcore 19-E §5 |
| 63 | [corpus_forum.md](../../corpus_forum.md) | Done |  |
| 64 | [cf_00.405_registry_and_reading_rules.md](../../z_corpus_forum/cf_00.405_registry_and_reading_rules.md) | Done |  |
| 65 | [cf_00.410_scope_authority_boundary_rules.md](../../z_corpus_forum/cf_00.410_scope_authority_boundary_rules.md) | Done |  |
| 66 | [cf_15.405_forum_formation_chamber_structure.md](../../z_corpus_forum/cf_15.405_forum_formation_chamber_structure.md) | Done | §8 Class C floor and one-year maximum moved to Subcore 6-A §4.4 |
| 67 | [cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md](../../z_corpus_forum/cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md) | Done |  |
| 68 | [cf_15.415_routing_operations_transfer_certification_representative_treatment.md](../../z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md) | Done | Migration candidates: §9 Backup Record Authority and §11 Backup Record Custodian (Subcore 10-B §7 relies on them), with the seven-day registrar clocks in §7 and §8 and the §10 restricted-information clock |
| 69 | [cf_15.420_appeal_secondary_review_exhaustion_pathways.md](../../z_corpus_forum/cf_15.420_appeal_secondary_review_exhaustion_pathways.md) | Done | §4.5 review-body assignment and Constitutional Review Panel moved to Subcore 15-B §8 |
| 70 | [cf_15.425_integrity_safeguards_anti_capture_anti_self_judging.md](../../z_corpus_forum/cf_15.425_integrity_safeguards_anti_capture_anti_self_judging.md) | Done |  |
| 71 | [cf_15.430_forum_forensic_analytical_support.md](../../z_corpus_forum/cf_15.430_forum_forensic_analytical_support.md) | Done |  |
| 72 | [cf_15.435_independent_investigative_service_prosecution_interface.md](../../z_corpus_forum/cf_15.435_independent_investigative_service_prosecution_interface.md) | Done |  |
| 73 | [cf_15.440_technical_specialist_forums_specialist_chambers.md](../../z_corpus_forum/cf_15.440_technical_specialist_forums_specialist_chambers.md) | Done |  |
| 74 | [cf_15.445_performance_backlog_publication_accessibility.md](../../z_corpus_forum/cf_15.445_performance_backlog_publication_accessibility.md) | Done |  |
| 75 | [cf_15.450_forum_continuity.md](../../z_corpus_forum/cf_15.450_forum_continuity.md) | Done |  |
| 76 | [cf_15.455_fallback_operation.md](../../z_corpus_forum/cf_15.455_fallback_operation.md) | Done |  |
| 77 | [cf_15.460_emergency_adjudication.md](../../z_corpus_forum/cf_15.460_emergency_adjudication.md) | Done | Cleanup applied; §§3–5 and §7 already moved to Subcore 16-C §§9–12, §6 post-incident review stays local |
| 78 | [cf_15.465_standard_records_forms_evidence_artifacts.md](../../z_corpus_forum/cf_15.465_standard_records_forms_evidence_artifacts.md) | Done |  |
| 79 | [cf_15.470_staffing_reserve_capacity_structural_records.md](../../z_corpus_forum/cf_15.470_staffing_reserve_capacity_structural_records.md) | Done |  |
| 80 | [cf_15.475_sentience_status_record.md](../../z_corpus_forum/cf_15.475_sentience_status_record.md) | Done |  |
