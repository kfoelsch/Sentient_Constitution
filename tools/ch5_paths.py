"""Paths for Sentient Constitution Chapter Three (index + apex + band files)."""

from __future__ import annotations

from corpus_paths import DEFINITIONS_DIR

CH5_INDEX = "core_03.000_definitions_home.md"
CH5_PART_A = CH5_INDEX  # alias for legacy imports

CH5_BAND_M = f"{DEFINITIONS_DIR}/apex_constitutional_performance.md"

CH5_AIM_F = f"{DEFINITIONS_DIR}/apex_flourishing_aim.md"
CH5_AIM_G = f"{DEFINITIONS_DIR}/apex_continuity_aim.md"

CH5_LEG_A = f"{DEFINITIONS_DIR}/apex_accountability_leg.md"
CH5_LEG_O = f"{DEFINITIONS_DIR}/apex_oversight_leg.md"
CH5_LEG_P = f"{DEFINITIONS_DIR}/apex_participation_leg.md"
CH5_LEG_T = f"{DEFINITIONS_DIR}/apex_timeliness_leg.md"

CH5_BAND_A_PARTS = (f'{DEFINITIONS_DIR}/markets_incentives_innovation.md', f'{DEFINITIONS_DIR}/governance_architecture.md', f'{DEFINITIONS_DIR}/truth_and_publication.md', f'{DEFINITIONS_DIR}/capture_and_resistance.md', f'{DEFINITIONS_DIR}/harm_and_proportionality.md', f'{DEFINITIONS_DIR}/force_and_coercion.md', f'{DEFINITIONS_DIR}/forums_and_routing.md', f'{DEFINITIONS_DIR}/accountability_and_redress.md', f'{DEFINITIONS_DIR}/standing.md')
CH5_BAND_A = CH5_BAND_A_PARTS[0]
CH5_BAND_C_PARTS = (f'{DEFINITIONS_DIR}/living_conditions_and_belonging.md', f'{DEFINITIONS_DIR}/labor_and_economic_floor.md', f'{DEFINITIONS_DIR}/stewardship_and_trust.md', f'{DEFINITIONS_DIR}/privacy_and_information.md', f'{DEFINITIONS_DIR}/materiality_and_scrutiny.md', f'{DEFINITIONS_DIR}/safety_resilience_emergency.md', f'{DEFINITIONS_DIR}/ecology_and_sustainability.md', f'{DEFINITIONS_DIR}/efficiency_capacity_dependency.md', f'{DEFINITIONS_DIR}/systems_institutions_charters.md', f'{DEFINITIONS_DIR}/capture_and_resistance.md', f'{DEFINITIONS_DIR}/forums_and_routing.md', f'{DEFINITIONS_DIR}/standing.md', f'{DEFINITIONS_DIR}/system_certification.md', f'{DEFINITIONS_DIR}/institutional_certification.md', f'{DEFINITIONS_DIR}/reopening_and_review.md', f'{DEFINITIONS_DIR}/timing_and_urgency.md', f'{DEFINITIONS_DIR}/adoption_and_transition.md', f'{DEFINITIONS_DIR}/inter_adopter_relations.md')
CH5_BAND_C = CH5_BAND_C_PARTS[0]
CH5_BAND_I_PARTS = (f'{DEFINITIONS_DIR}/corpus_and_authority.md', f'{DEFINITIONS_DIR}/interpretation_and_compliance.md', f'{DEFINITIONS_DIR}/markets_incentives_innovation.md', f'{DEFINITIONS_DIR}/privacy_and_information.md')
CH5_BAND_I = CH5_BAND_I_PARTS[0]
CH5_BAND_O_PARTS = (f'{DEFINITIONS_DIR}/privacy_and_information.md', f'{DEFINITIONS_DIR}/truth_and_publication.md', f'{DEFINITIONS_DIR}/transparency_and_audit.md', f'{DEFINITIONS_DIR}/materiality_and_scrutiny.md', f'{DEFINITIONS_DIR}/adoption_and_transition.md')
CH5_BAND_O = CH5_BAND_O_PARTS[0]
CH5_BAND_P_PARTS = (f'{DEFINITIONS_DIR}/sentience_and_personhood.md', f'{DEFINITIONS_DIR}/agency_consent_expression.md', f'{DEFINITIONS_DIR}/development_family_care.md', f'{DEFINITIONS_DIR}/community_and_fairness.md', f'{DEFINITIONS_DIR}/collective_choice_and_association.md', f'{DEFINITIONS_DIR}/living_conditions_and_belonging.md', f'{DEFINITIONS_DIR}/privacy_and_information.md')
CH5_BAND_P = CH5_BAND_P_PARTS[0]
CH5_BANDS = (f'{DEFINITIONS_DIR}/corpus_and_authority.md', f'{DEFINITIONS_DIR}/interpretation_and_compliance.md', f'{DEFINITIONS_DIR}/sentience_and_personhood.md', f'{DEFINITIONS_DIR}/agency_consent_expression.md', f'{DEFINITIONS_DIR}/development_family_care.md', f'{DEFINITIONS_DIR}/community_and_fairness.md', f'{DEFINITIONS_DIR}/collective_choice_and_association.md', f'{DEFINITIONS_DIR}/living_conditions_and_belonging.md', f'{DEFINITIONS_DIR}/labor_and_economic_floor.md', f'{DEFINITIONS_DIR}/markets_incentives_innovation.md', f'{DEFINITIONS_DIR}/governance_architecture.md', f'{DEFINITIONS_DIR}/stewardship_and_trust.md', f'{DEFINITIONS_DIR}/privacy_and_information.md', f'{DEFINITIONS_DIR}/truth_and_publication.md', f'{DEFINITIONS_DIR}/transparency_and_audit.md', f'{DEFINITIONS_DIR}/materiality_and_scrutiny.md', f'{DEFINITIONS_DIR}/safety_resilience_emergency.md', f'{DEFINITIONS_DIR}/ecology_and_sustainability.md', f'{DEFINITIONS_DIR}/efficiency_capacity_dependency.md', f'{DEFINITIONS_DIR}/systems_institutions_charters.md', f'{DEFINITIONS_DIR}/capture_and_resistance.md', f'{DEFINITIONS_DIR}/harm_and_proportionality.md', f'{DEFINITIONS_DIR}/force_and_coercion.md', f'{DEFINITIONS_DIR}/forums_and_routing.md', f'{DEFINITIONS_DIR}/accountability_and_redress.md', f'{DEFINITIONS_DIR}/standing.md', f'{DEFINITIONS_DIR}/system_certification.md', f'{DEFINITIONS_DIR}/institutional_certification.md', f'{DEFINITIONS_DIR}/reopening_and_review.md', f'{DEFINITIONS_DIR}/timing_and_urgency.md', f'{DEFINITIONS_DIR}/adoption_and_transition.md', f'{DEFINITIONS_DIR}/inter_adopter_relations.md')
CH5_DEFS: tuple[str, ...] = (
    *CH5_BANDS,
    CH5_BAND_M,
)

CH5_AIMS: tuple[str, ...] = (
    CH5_AIM_F,
    CH5_AIM_G,
)

CH5_LEGS: tuple[str, ...] = (
    CH5_LEG_A,
    CH5_LEG_O,
    CH5_LEG_P,
    CH5_LEG_T,
)

# Apex = constitutional aim heads + Tetrad leg heads (O/M/A/C + decomposition + family rollups)
CH5_APEX: tuple[str, ...] = (*CH5_AIMS, *CH5_LEGS)

CH5_ALL: tuple[str, ...] = (CH5_INDEX, *sorted(CH5_APEX), *CH5_DEFS)

# Retired paths (archive only — do not use in live corpus)
CH5_PART_B_RETIRED = "core_05-05_definitions_b_semi_independent.md"
CH5_PART_C_RETIRED = "core_05-05_definitions_c_dependent_clusters.md"
