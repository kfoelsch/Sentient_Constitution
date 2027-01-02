#!/usr/bin/env python3
"""Audit corpus navigation footers for chain integrity and human-readable formatting."""

from __future__ import annotations

from corpus_paths import SYSTEMS_DIR, INSTITUTIONS_DIR, FORUM_DIR

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from corpus_paths import binding_corpus_scope, DEFINITIONS_DIR, OFFICES_DIR, FORUM_DIR, INSTITUTIONS_DIR, JOINT_STRUCTURE_DIR, SYSTEMS_DIR  # noqa: E402  (AUDIT-SCOPE-01)

def office_path(name: str) -> str:
    return name if OFFICES_DIR == "." else f"{OFFICES_DIR}/{name}"


CORE_CHAIN = (
    "core_00.000_preamble.md",
    "core_01.000_constitutional_map.md",
    "core_02.000_values_principles.md",
    "core_02.010_values_principles_continuity_aim.md",
    "core_02.020_interaction_interpretation.md",
    "core_02.030_constitutional_interpretation.md",
    "core_02.040_stewardship_capacity_principles.md",
    "core_02.050_governance_incentive_application.md",
    "subcore_02.010_process_monitoring_statistical_process_control.md",
    "subcore_02.020_root_cause_analysis_and_corrective_action.md",
    "core_03.000_definitions_home.md",
    "subcore_03.010_definition_structure.md",
    "subcore_03.020_definition_integrity.md",
    "subcore_03.030_burden_traceability_verification.md",
    f"{DEFINITIONS_DIR}/subcore_03.apex_accountability_leg.md",
    f"{DEFINITIONS_DIR}/subcore_03.apex_constitutional_performance.md",
    f"{DEFINITIONS_DIR}/subcore_03.apex_continuity_aim.md",
    f"{DEFINITIONS_DIR}/subcore_03.apex_flourishing_aim.md",
    f"{DEFINITIONS_DIR}/subcore_03.apex_oversight_leg.md",
    f"{DEFINITIONS_DIR}/subcore_03.apex_participation_leg.md",
    f"{DEFINITIONS_DIR}/subcore_03.apex_timeliness_leg.md",
    f"{DEFINITIONS_DIR}/subcore_03.integrative_corpus_and_authority.md",
    f"{DEFINITIONS_DIR}/subcore_03.integrative_interpretation_and_compliance.md",
    f"{DEFINITIONS_DIR}/subcore_03.participation_sentience_and_personhood.md",
    f"{DEFINITIONS_DIR}/subcore_03.participation_agency_consent_expression.md",
    f"{DEFINITIONS_DIR}/subcore_03.participation_development_family_care.md",
    f"{DEFINITIONS_DIR}/subcore_03.participation_community_and_fairness.md",
    f"{DEFINITIONS_DIR}/subcore_03.participation_collective_choice_and_association.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_living_conditions_and_belonging.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_labor_and_economic_floor.md",
    f"{DEFINITIONS_DIR}/subcore_03.integrative_markets_incentives_innovation.md",
    f"{DEFINITIONS_DIR}/subcore_03.accountability_governance_architecture.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_stewardship_and_trust.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_privacy_and_information.md",
    f"{DEFINITIONS_DIR}/subcore_03.oversight_truth_and_publication.md",
    f"{DEFINITIONS_DIR}/subcore_03.oversight_transparency_and_audit.md",
    f"{DEFINITIONS_DIR}/subcore_03.oversight_materiality_and_scrutiny.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_safety_resilience_emergency.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_ecology_and_sustainability.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_efficiency_capacity_dependency.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_systems_institutions_charters.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_capture_and_resistance.md",
    f"{DEFINITIONS_DIR}/subcore_03.accountability_harm_and_proportionality.md",
    f"{DEFINITIONS_DIR}/subcore_03.accountability_force_and_coercion.md",
    f"{DEFINITIONS_DIR}/subcore_03.accountability_forums_and_routing.md",
    f"{DEFINITIONS_DIR}/subcore_03.accountability_accountability_and_redress.md",
    f"{DEFINITIONS_DIR}/subcore_03.accountability_standing.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_system_certification.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_institutional_certification.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_reopening_and_review.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_timing_and_urgency.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_adoption_and_transition.md",
    f"{DEFINITIONS_DIR}/subcore_03.continuity_inter_adopter_relations.md",
    "core_04.000_rights_part_a.md",
    "core_04.010_rights_part_b.md",
    "core_04.020_rights_part_c.md",
    "core_04.030_rights_part_d.md",
    "core_04.040_rights_part_e.md",
    "core_04.050_rights_part_f.md",
    "core_04.060_rights_part_g.md",
    "subcore_04.010_data_types.md",
    "subcore_04.020_data_governance_and_control.md",
    "subcore_04.030_data_types_open_and_audit.md",
    "subcore_04.040_data_types_restricted_and_non_accessible.md",
    "subcore_04.050_data_types_creative_works_and_grants.md",
    "subcore_04.060_integrity_triggers_enforcement.md",
    "subcore_04.070_adoption_transition_architecture.md",
    "subcore_04.080_securing_essentials.md",
    "subcore_04.090_civil_calendar.md",
    "subcore_04.100_contracts.md",
    "core_05.000_charters.md",
    "core_06.000_functional_independence_separation_of_duties.md",
    "subcore_06.010_constitutional_lanes.md",
    "core_07.000_independent_bodies.md",
    "subcore_07.010_independent_body_requirements.md",
    office_path("subcore_07.finance_compensation.md"),
    office_path("subcore_07.finance_contracting.md"),
    office_path("subcore_07.finance_financial_supervision.md"),
    office_path("subcore_07.finance_monetary.md"),
    office_path("subcore_07.finance_reserve.md"),
    office_path("subcore_07.finance_tax.md"),
    office_path("subcore_07.living_education.md"),
    office_path("subcore_07.living_essentials_supply.md"),
    office_path("subcore_07.living_health.md"),
    office_path("subcore_07.living_housing.md"),
    office_path("subcore_07.living_support_and_care.md"),
    office_path("subcore_07.markets_labor.md"),
    office_path("subcore_07.markets_market_integrity.md"),
    office_path("subcore_07.markets_registry_and_licensing.md"),
    office_path("subcore_07.oversight_audit.md"),
    office_path("subcore_07.oversight_exceptional_powers_review.md"),
    office_path("subcore_07.oversight_inspection.md"),
    office_path("subcore_07.oversight_safety.md"),
    office_path("subcore_07.planning_backup.md"),
    office_path("subcore_07.planning_policy.md"),
    office_path("subcore_07.planning_stewardship.md"),
    office_path("subcore_07.records_archives.md"),
    office_path("subcore_07.records_creation_and_invention.md"),
    office_path("subcore_07.records_data_protection.md"),
    office_path("subcore_07.records_disclosure.md"),
    office_path("subcore_07.records_information.md"),
    office_path("subcore_07.resilience_ecology.md"),
    office_path("subcore_07.resilience_emergency_management.md"),
    office_path("subcore_07.resilience_infrastructure.md"),
    office_path("subcore_07.security_defense_readiness.md"),
    office_path("subcore_07.security_external_intelligence.md"),
    office_path("subcore_07.security_internal_intelligence.md"),
    office_path("subcore_07.services_advocate.md"),
    office_path("subcore_07.services_consular_and_treaty.md"),
    office_path("subcore_07.services_electoral.md"),
    office_path("subcore_07.services_refuge_and_civil_registry.md"),
    office_path("subcore_07.services_remedy_and_restoration.md"),
    office_path("subcore_07.technical_research_evaluation.md"),
    office_path("subcore_07.technical_risk.md"),
    office_path("subcore_07.technical_root_cause_evaluation.md"),
    office_path("subcore_07.technical_standards.md"),
    "core_08.000_system_alignment_certification_evaluation.md",
    "subcore_08.010_system_classification.md",
    "subcore_08.020_system_alignment_certification_evaluation.md",
    "subcore_08.030_certification_seats_forum_roles_sequence.md",
    "subcore_08.040_system_alignment_certification_forum_process_outcomes.md",
    "subcore_08.050_system_certification_record_contents.md",
    "subcore_08.060_system_alignment_certification_records_recertification.md",
    "subcore_08.070_duties_by_system_class.md",
    "core_09.000_institutional_alignment_certification_evaluation.md",
    "subcore_09.010_institution_class_evaluation_items.md",
    "subcore_09.020_institutional_alignment_certification_evaluation.md",
    "subcore_09.030_institutional_certification_seats_sequence_readiness.md",
    "subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md",
    "subcore_09.050_new_material_authority_system_reopening.md",
    "subcore_09.060_institutional_alignment_certification_records_recertification.md",
    "core_10.000_standing_assessment.md",
    "subcore_10.010_standing_record_event_types_fields_custody.md",
    "subcore_10.020_standing_assessment.md",
    "subcore_10.030_route_descriptor_constitutional_input_tables.md",
    "subcore_10.040_standing_measurement.md",
    "subcore_10.050_integration_record_processing_order.md",
    "subcore_10.060_standing_integration.md",
    "core_11.000_contribution_consequences.md",
    "subcore_11.010_recency_competency_clearance.md",
    "core_12.000_violation_consequences.md",
    "subcore_12.010_special_locks.md",
    "subcore_12.020_protective_containment_and_stasis.md",
    "subcore_12.030_consequence_orders_dissolution.md",
    "core_13.000_final_effect_restoration_enforcement.md",
    "subcore_13.010_cross_adopter_checks_remedy_durability.md",
    "core_14.000_misconduct_designation.md",
    "subcore_14.010_misconduct_pattern_applications.md",
    "core_15.000_forum.md",
    "subcore_15.010_forum_intake_default_venue.md",
    "subcore_15.020_forum_case_seats_contest_routing.md",
    "core_16.000_forum_families_escalation_timeliness_support.md",
    "subcore_16.010_shared_technical_standards.md",
    "subcore_16.020_stage_targets_outer_bounds.md",
    "subcore_16.030_forum_continuity.md",
    "subcore_16.040_forum_record_retention_custody.md",
    "core_17.000_assemblies.md",
    "subcore_17.010_taxation.md",
    "subcore_17.020_public_spending.md",
    "core_18.000_enforcement.md",
    "subcore_18.010_special_enforcement.md",
    "subcore_18.020_special_enforcement_procedure.md",
    "subcore_18.030_domestic_violence_and_coercive_control.md",
    "subcore_18.040_violence_risk_and_survivor_safeguards.md",
    "subcore_18.050_trauma_informed_participation_safe_contact_and_data_protection.md",
    "subcore_18.060_exceptional_powers_oversight.md",
    "subcore_18.070_defense.md",
    "core_19.000_governance.md",
    "subcore_19.010_governance_disclosure.md",
    "subcore_19.020_selection_funding.md",
    "subcore_19.030_voting_entitlement.md",
    "subcore_19.040_sortition_integrity.md",
    "subcore_19.050_role_holders_interpretive_bodies.md",
    "subcore_19.060_binding_collective_choice.md",
    "subcore_19.070_public_function_handover.md",
    "core_20.000_non_regression.md",
    "subcore_20.010_non_regression_determinations.md",
    "core_21.000_amendment_ratification.md",
    "core_22.000_expansion_supremacy.md",
    "core_23.000_incorporation.md",
)

CJS_CHAIN = (
    f"{JOINT_STRUCTURE_DIR}/cjs_reader_guide.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_00.110_scope_purpose_boundary_interface.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_23.105_drafting_contracts.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_03.140_odef_parse_mechanics.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_23.110_specific_joint_interlocks.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_06.105_support_hosting_classification.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_14.105_application_vignettes.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_03.105_cross_implementation_operational_terms.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_03.115_audit_process.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_03.110_oversight_operations.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_03.120_participation_operations.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_03.125_accountability_operations.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_03.130_continuity_operations.md",
    f"{JOINT_STRUCTURE_DIR}/cjs_03.135_integrative_operations.md",
)

# Side-path registry annexes: not in the default wrapper → *-1 reading order.
CJS_REGISTRY_ANNEX = f"{JOINT_STRUCTURE_DIR}/cjs_00.105_registry_and_reading_rules.md"

CS_CHAIN = tuple(
    f"{SYSTEMS_DIR}/{name}"
    for name in (
        "cs_00.310_scope_purpose_identifier_rules.md",
        "cs_04.305_information_types_and_handling.md",
        "cs_08.305_system_classification_machinery.md",
        "cs_08.315_system_alignment_certification_run_sheet.md",
        "cs_08.320_system_alignment_certification_illustrations.md",
        "cs_19.305_critical_system_stewardship.md",
        "cs_04.345_design_testing_verification_deployment.md",
        "cs_04.340_system_requirements.md",
        "cs_04.315_comprehensibility_complexity_stewardship.md",
        "cs_04.320_justice_safeguards_restitution_rehabilitation.md",
        "cs_04.325_adaptive_sustainability_ecosystem_resilience.md",
        "cs_04.335_resource_allocation_funding_stewardship.md",
        "cs_04.350_adoption_transition_constitution_migration_governance.md",
        "cs_04.355_subversion_response_replacement_reconstitution.md",
        "cs_04.330_decentralized_continuity_partition_resilience.md",
    )
)

CS_REGISTRY_ANNEX = f"{SYSTEMS_DIR}/cs_00.305_registry_and_reading_rules.md"

CI_CHAIN = tuple(
    f"{INSTITUTIONS_DIR}/{name}"
    for name in (
        "ci_00.210_scope_purpose_legitimacy_interface.md",
        "ci_06.205_institutional_design_separation_of_powers.md",
        "ci_19.205_appointment_competency_rotation_removal.md",
        "ci_06.210_conflict_integrity_anti_capture_anti_corruption.md",
        "ci_15.205_procedure_integrity_contestability_secondary_review.md",
        "ci_06.215_oversight_assurance_controls_evidence.md",
        "ci_04.205_transparency_participation_accessible_pathways.md",
        "ci_08.210_classification_linked_institutional_obligations.md",
        "ci_04.210_public_revenue_fees_recurring_charges_billing_integrity.md",
        "ci_04.215_resource_stewardship_incentive_integrity.md",
        "ci_07.205_public_policy_office_templates_forms.md",
        "ci_07.210_public_stewardship_office_templates_forms.md",
        "ci_15.210_cross_institution_coordination_escalation.md",
        "ci_12.210_institutional_failure_dissolution.md",
        "ci_18.205_institutional_accountability_sanctions.md",
        "ci_04.275_adoption_transition_governance_institutional_evolution.md",
        "ci_04.220_neurodiversity_disability_justice_trauma_informed_participation.md",
        "ci_04.225_care_labor_dependent_support_respite_care_economy_fairness.md",
        "ci_04.230_end_of_life_continuity_memorial_dignity_posthumous_data.md",
        "ci_04.235_collective_public_health_epidemic_response_addiction_informed_care.md",
        "ci_04.240_vulnerable_personal_services_markets_article_viie_interface.md",
        "ci_04.245_relational_coercive_control_intimate_power_anti_domination.md",
        "ci_04.250_community_life_voluntary_association_non_instrumental_time.md",
        "ci_04.255_commons_cooperatives_mutual_aid_non_market_governance.md",
        "ci_04.260_place_based_stewardship_indigenous_continuity_consultation.md",
        "ci_04.265_innovation_reward_disclosure_anti_enclosure.md",
        "ci_04.270_scientific_publication_peer_review_replication_evidence_stewardship.md",
        "ci_00.215_compliance_mapping_stable_registry.md",
        "ci_18.210_remedy_systems_institutional_redress_capacity.md",
    )
)

CI_REGISTRY_ANNEX = f"{INSTITUTIONS_DIR}/ci_00.205_registry_and_reading_rules.md"

CF_CHAIN = tuple(
    f"{FORUM_DIR}/{name}"
    for name in (
        "cf_00.410_scope_authority_boundary_rules.md",
        "cf_15.405_forum_formation_chamber_structure.md",
        "cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md",
        "cf_15.415_routing_operations_transfer_certification_representative_treatment.md",
        "cf_15.420_appeal_secondary_review_exhaustion_pathways.md",
        "cf_15.425_integrity_safeguards_anti_capture_anti_self_judging.md",
        "cf_15.430_forum_forensic_analytical_support.md",
        "cf_15.435_independent_investigative_service_prosecution_interface.md",
        "cf_15.440_technical_specialist_forums_specialist_chambers.md",
        "cf_15.445_performance_backlog_publication_accessibility.md",
        "cf_15.450_forum_continuity.md",
        "cf_15.455_fallback_operation.md",
        "cf_15.460_emergency_adjudication.md",
        "cf_15.465_standard_records_forms_evidence_artifacts.md",
        "cf_15.470_staffing_reserve_capacity_structural_records.md",
        "cf_15.475_sentience_status_record.md",
    )
)

CF_REGISTRY_ANNEX = f"{FORUM_DIR}/cf_00.405_registry_and_reading_rules.md"

REGISTRY_ANNEXES: tuple[tuple[str, str, str], ...] = (
    (CJS_REGISTRY_ANNEX, "corpus_joint_structure.md", CJS_CHAIN[0]),
    (CS_REGISTRY_ANNEX, "corpus_systems.md", CS_CHAIN[0]),
    (CI_REGISTRY_ANNEX, "corpus_institutions.md", CI_CHAIN[0]),
    (CF_REGISTRY_ANNEX, "corpus_forum.md", CF_CHAIN[0]),
)

READING_CHAIN: tuple[str, ...] = (
    ("README.md",)
    + CORE_CHAIN
    + ("corpus_joint_structure.md",)
    + CJS_CHAIN
    + ("corpus_systems.md",)
    + CS_CHAIN
    + ("corpus_institutions.md",)
    + CI_CHAIN
    + ("corpus_forum.md",)
    + CF_CHAIN
    + ("doc_architecture.md",)
)

NEXT_ONLY = {
    "README.md",
    "doc_architecture.md",
    "corpus_joint_structure.md",
    "corpus_systems.md",
    "corpus_institutions.md",
    "corpus_forum.md",
}

WRAPPER_ROOTS = {
    "corpus_joint_structure.md",
    "corpus_systems.md",
    "corpus_institutions.md",
    "corpus_forum.md",
}

TERMINAL_ALIGNMENT_FILES = {
    f"{JOINT_STRUCTURE_DIR}/cjs_03.135_integrative_operations.md",
    f"{SYSTEMS_DIR}/cs_04.330_decentralized_continuity_partition_resilience.md",
    f"{INSTITUTIONS_DIR}/ci_00.215_compliance_mapping_stable_registry.md",
}

CORPUS_ALIGNMENT_RE = re.compile(r"\*Corpus alignment:\* edition")
PREV_RE = re.compile(r"^\*\*Previous file:\*\* \[([^\]]+)\]\(([^)]+)\)\s*$")
NEXT_RE = re.compile(r"^\*\*Next file:\*\* \[([^\]]+)\]\(([^)]+)\)\s*$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument(
        "--repair",
        action="store_true",
        help="Rewrite footers to the canonical template (adopted-implementation subfiles only).",
    )
    return parser.parse_args()


def basename(path: str) -> str:
    return Path(path).name


def expected_next_link(current: str, nxt: str) -> str:
    if any(p.startswith(f"{folder}/") for p in (current, nxt) for folder in (DEFINITIONS_DIR, OFFICES_DIR) if folder != "."):
        import os
        return os.path.relpath(nxt, os.path.dirname(current) or ".")
    """Return the link target string expected in the current file's Next footer."""
    if nxt.startswith("corpus_") and "/" not in nxt:
        if current.startswith(f"{JOINT_STRUCTURE_DIR}/"):
            if nxt == "corpus_systems.md":
                return "../corpus_systems.md"
        if current.startswith(f"{SYSTEMS_DIR}/"):
            if nxt == "corpus_institutions.md":
                return "../corpus_institutions.md"
        if current.startswith(f"{INSTITUTIONS_DIR}/"):
            if nxt == "corpus_forum.md":
                return "../corpus_forum.md"
        if current.startswith(f"{FORUM_DIR}/"):
            if nxt == "doc_architecture.md":
                return "../doc_architecture.md"
    if "/" in current and "/" in nxt:
        return basename(nxt)
    if "/" not in current and "/" in nxt:
        folder = nxt.split("/")[0]
        return f"{folder}/{basename(nxt)}"
    if "/" in current:
        # A repository-root file linked from a subfolder needs the parent hop.
        return "../" * current.count("/") + nxt
    return nxt


def expected_prev_link(current: str, prev: str) -> str:
    if any(p.startswith(f"{folder}/") for p in (current, prev) for folder in (DEFINITIONS_DIR, OFFICES_DIR) if folder != "."):
        import os
        return os.path.relpath(prev, os.path.dirname(current) or ".")
    if "/" in current and prev in WRAPPER_ROOTS:
        return f"../{prev}"
    if "/" in current and "/" in prev:
        return basename(prev)
    if "/" not in current and "/" in prev:
        folder = prev.split("/")[0]
        return f"{folder}/{basename(prev)}"
    return basename(prev) if "/" in prev else prev


NAV_FOOTER_PATTERNS = (
    r"\n---\n\n\*\*Previous file:\*\*[^\n]*\n\n\*\*Next file:\*\*[^\n]*\n",
    r"\n\*\*Previous file:\*\*[^\n]*\n\n\*\*Next file:\*\*[^\n]*\n",
    r"\n---\n\n\*\*Previous file:\*\*[^\n]*\n",
    r"\n---\n\n\*\*Next file:\*\*[^\n]*\n",
    r"\n\*\*Previous file:\*\*[^\n]*\n",
    r"\n\*\*Next file:\*\*[^\n]*\n",
)


# EXAMPLES-LINK-01: a chapter that has worked examples carries its closing
# ``*Worked examples`` line directly under the footer rule, above Previous/Next.
# The line belongs to the footer block, so a rebuild must keep it.
EXAMPLES_FOOTER_RE = re.compile(
    r"\n---\n\n(\*Worked examples\b[^\n]*)\n\n(?=\*\*(?:Previous|Next) file:\*\*)"
)


def take_examples_line(text: str) -> tuple[str, str | None]:
    """Remove the footer's worked-examples line (keeping the rule); return (text, line)."""
    match = EXAMPLES_FOOTER_RE.search(text)
    if not match:
        return text, None
    return text[: match.start()] + "\n---\n\n" + text[match.end():], match.group(1)


def strip_existing_footer(text: str) -> str:
    """Remove navigation footer blocks anywhere in the file (including stale mid-file footers)."""
    text = text.rstrip() + "\n"
    changed = True
    while changed:
        changed = False
        for pattern in NAV_FOOTER_PATTERNS:
            new_text = re.sub(pattern, "\n", text)
            if new_text != text:
                text = new_text
                changed = True
    # Strip terminal corpus-alignment blocks (re-applied only on terminal repair targets).
    while True:
        new_text = text
        new_text = re.sub(
            r"\n---\n\n\*Corpus alignment:\*[^\n]*\n\n---\n?",
            "\n",
            new_text,
        )
        new_text = re.sub(
            r"\n\*Corpus alignment:\*[^\n]*\n---\n?",
            "\n",
            new_text,
        )
        new_text = re.sub(
            r"\n\*Corpus alignment:\*[^\n]*\n?",
            "\n",
            new_text,
        )
        if new_text == text:
            break
        text = new_text
    text = re.sub(r"\n---\n---\n", "\n---\n", text)
    text = re.sub(r"\n---\s*$", "", text.rstrip())
    return text.rstrip() + "\n"


def build_footer(
    current: str,
    prev: str | None,
    nxt: str,
    *,
    with_alignment: bool = False,
    examples_line: str | None = None,
) -> str:
    lines: list[str] = []
    if with_alignment:
        lines.extend(
            [
                "*Corpus alignment:* edition and custody follow "
                "[Subcore 3-M — *Corpus*](../definitions/corpus_and_authority.md#corpus).",
                "",
                "---",
                "",
            ]
        )
    if examples_line:
        lines.append(examples_line)
        lines.append("")
    if prev and current not in NEXT_ONLY:
        lines.append(
            f"**Previous file:** [{expected_prev_link(current, prev)}]"
            f"({expected_prev_link(current, prev)})"
        )
        lines.append("")
    next_target = expected_next_link(current, nxt)
    lines.append(
        f"**Next file:** [{basename(nxt) if '/' in nxt else nxt}]({next_target})"
    )
    lines.append("")
    return "\n\n---\n\n" + "\n".join(lines)


def parse_footer(text: str) -> dict:
    lines = text.splitlines()
    next_idx = None
    for i in range(len(lines) - 1, -1, -1):
        if NEXT_RE.match(lines[i]):
            next_idx = i
            break
    if next_idx is None:
        return {
            "prev_label": None,
            "prev_href": None,
            "next_label": None,
            "next_href": None,
            "has_alignment": False,
            "prev_next_adjacent": False,
            "prev_idx": None,
            "next_idx": None,
        }

    prev_label = prev_href = None
    prev_idx = None
    window_start = max(0, next_idx - 25)
    for i in range(window_start, next_idx):
        if m := PREV_RE.match(lines[i]):
            prev_label, prev_href = m.group(1), m.group(2)
            prev_idx = i

    next_m = NEXT_RE.match(lines[next_idx])
    footer_tail = "\n".join(lines[window_start : next_idx + 1])
    has_alignment = bool(CORPUS_ALIGNMENT_RE.search(footer_tail))
    prev_next_adjacent = (
        prev_idx is not None
        and next_idx == prev_idx + 1
    )
    return {
        "prev_label": prev_label,
        "prev_href": prev_href,
        "next_label": next_m.group(1) if next_m else None,
        "next_href": next_m.group(2) if next_m else None,
        "has_alignment": has_alignment,
        "prev_next_adjacent": prev_next_adjacent,
        "prev_idx": prev_idx,
        "next_idx": next_idx,
    }


def navigation_footer_line_numbers(text: str) -> tuple[list[int], list[int]]:
    prev_lines: list[int] = []
    next_lines: list[int] = []
    for idx, line in enumerate(text.splitlines(), start=1):
        if PREV_RE.match(line):
            prev_lines.append(idx)
        if NEXT_RE.match(line):
            next_lines.append(idx)
    return prev_lines, next_lines


def audit_file(
    root: Path,
    rel: str,
    prev: str | None,
    nxt: str,
    errors: list[str],
) -> None:
    path = root / rel.split("#", 1)[0]
    if not path.exists():
        errors.append(f"{rel}: missing file in reading chain")
        return
    # Fragment-addressed chain nodes (section deep-links) are validated via
    # neighbor Previous/Next hrefs; the host file need not carry end footers.
    if "#" in rel:
        return
    text = path.read_text(encoding="utf-8")
    info = parse_footer(text)
    prev_lines, next_lines = navigation_footer_line_numbers(text)

    if len(next_lines) > 1:
        errors.append(
            f"{rel}: multiple **Next file:** footers at lines {next_lines}"
        )
    if len(prev_lines) > 1:
        errors.append(
            f"{rel}: multiple **Previous file:** footers at lines {prev_lines}"
        )
    if len(next_lines) == 1 and info["next_idx"] is not None:
        last_content_line = len(text.splitlines())
        if info["next_idx"] < last_content_line - 5:
            errors.append(
                f"{rel}: **Next file:** at line {info['next_idx']} is not at file end "
                f"(stale mid-file navigation footer)"
            )

    if not info["next_href"]:
        errors.append(f"{rel}: missing **Next file:** footer")
        return

    exp_next = expected_next_link(rel, nxt)
    if info["next_href"] != exp_next and info["next_href"] != nxt:
        errors.append(
            f"{rel}: Next points to {info['next_href']!r}, expected {exp_next!r}"
        )

    needs_prev = rel not in NEXT_ONLY
    if needs_prev and not info["prev_href"]:
        errors.append(f"{rel}: missing **Previous file:** footer")
    if not needs_prev and info["prev_href"]:
        errors.append(f"{rel}: unexpected **Previous file:** (next-only class)")

    if needs_prev and prev and info["prev_href"]:
        exp_prev = expected_prev_link(rel, prev)
        if info["prev_href"] != exp_prev and info["prev_href"] != prev:
            errors.append(
                f"{rel}: Previous points to {info['prev_href']!r}, expected {exp_prev!r}"
            )

    if info["prev_next_adjacent"]:
        errors.append(f"{rel}: Previous and Next lack blank line between them")

    if info["prev_idx"] is not None and info["next_idx"] is not None:
        if info["prev_idx"] > info["next_idx"]:
            errors.append(f"{rel}: Previous appears after Next")

    if info["has_alignment"] != (rel in TERMINAL_ALIGNMENT_FILES):
        if rel in TERMINAL_ALIGNMENT_FILES and not info["has_alignment"]:
            errors.append(f"{rel}: missing terminal *Corpus alignment:* block")
        elif rel not in TERMINAL_ALIGNMENT_FILES and info["has_alignment"]:
            errors.append(f"{rel}: unexpected *Corpus alignment:* block")

    tail = text.rstrip()
    if re.search(r"\n---\n\n---\n\n\*\*(Previous|Next) file:", tail):
        errors.append(f"{rel}: duplicate --- before navigation footer")


def repair_file(root: Path, rel: str, prev: str | None, nxt: str) -> bool:
    path = root / rel
    if rel in NEXT_ONLY and rel not in TERMINAL_ALIGNMENT_FILES:
        return False
    text = path.read_text(encoding="utf-8")
    stripped, examples_line = take_examples_line(text)
    body = strip_existing_footer(stripped)
    footer = build_footer(
        rel,
        prev,
        nxt,
        with_alignment=rel in TERMINAL_ALIGNMENT_FILES,
        examples_line=examples_line,
    )
    new_text = body.rstrip() + footer
    if new_text != text:
        path.write_text(new_text, encoding="utf-8")
        return True
    return False


def repair_next_only(root: Path, rel: str, nxt: str) -> bool:
    path = root / rel
    text = path.read_text(encoding="utf-8")
    stripped, examples_line = take_examples_line(text)
    body = strip_existing_footer(stripped)
    next_target = expected_next_link(rel, nxt)
    label = basename(nxt) if "/" in nxt else nxt
    example_block = f"{examples_line}\n\n" if examples_line else ""
    footer = f"\n\n---\n\n{example_block}**Next file:** [{label}]({next_target})\n"
    new_text = body.rstrip() + footer
    if new_text != text:
        path.write_text(new_text, encoding="utf-8")
        return True
    return False


def main() -> int:
    args = parse_args()
    root = args.root.resolve()
    errors: list[str] = []
    repaired = 0

    chain = READING_CHAIN

    # AUDIT-SCOPE-01: the chain lists are hand-kept, so check them against the whole corpus.
    # A corpus file that is in no chain (or a chain entry with no file) is a finding.
    chained = {entry.split("#", 1)[0] for entry in chain} | {a[0] for a in REGISTRY_ANNEXES}
    corpus = set(binding_corpus_scope(root, include_support_docs=True))
    for rel in sorted(corpus - chained):
        errors.append(f"{rel}: corpus file is in no reading chain or registry annex")
    for rel in sorted(chained - corpus):
        errors.append(f"{rel}: reading-chain entry is not a corpus file")

    for i, rel in enumerate(chain):
        prev = chain[i - 1] if i > 0 else None
        nxt = chain[i + 1] if i + 1 < len(chain) else "README.md"
        if args.repair:
            if rel in NEXT_ONLY:
                if repair_next_only(root, rel, nxt):
                    repaired += 1
            elif repair_file(root, rel.split("#", 1)[0], prev, nxt):
                repaired += 1
        audit_file(root, rel, prev, nxt, errors)

    # Registry annexes: side path from wrapper → annex → *-1 (not default reading order).
    for annex_rel, annex_prev, annex_nxt in REGISTRY_ANNEXES:
        if args.repair:
            if repair_file(root, annex_rel, annex_prev, annex_nxt):
                repaired += 1
        audit_file(root, annex_rel, annex_prev, annex_nxt, errors)

    if args.repair and repaired:
        print(f"Repaired {repaired} file(s). Re-auditing...")
        errors.clear()
        for i, rel in enumerate(chain):
            prev = chain[i - 1] if i > 0 else None
            nxt = chain[i + 1] if i + 1 < len(chain) else "README.md"
            audit_file(root, rel, prev, nxt, errors)
        for annex_rel, annex_prev, annex_nxt in REGISTRY_ANNEXES:
            audit_file(root, annex_rel, annex_prev, annex_nxt, errors)

    if errors:
        print("Footer audit failures:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"Footer audit OK ({len(chain)} files in reading chain"
        f" + {len(REGISTRY_ANNEXES)} registry annexes)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
