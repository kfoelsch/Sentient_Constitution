"""Paths for Sentient Constitution Chapter Three (index + apex + band files)."""

from __future__ import annotations

CH5_INDEX = "core_03.000_definitions_home.md"
CH5_PART_A = CH5_INDEX  # alias for legacy imports

CH5_BAND_M = "definitions/apex_constitutional_performance.md"

CH5_AIM_F = "definitions/apex_flourishing_aim.md"
CH5_AIM_G = "definitions/apex_continuity_aim.md"

CH5_LEG_A = "definitions/apex_accountability_leg.md"
CH5_LEG_O = "definitions/apex_oversight_leg.md"
CH5_LEG_P = "definitions/apex_participation_leg.md"
CH5_LEG_T = "definitions/apex_timeliness_leg.md"

CH5_BAND_A_PARTS = ('definitions/markets_incentives_innovation.md', 'definitions/governance_architecture.md', 'definitions/truth_and_publication.md', 'definitions/capture_and_resistance.md', 'definitions/harm_and_proportionality.md', 'definitions/force_and_coercion.md', 'definitions/forums_and_routing.md', 'definitions/accountability_and_redress.md', 'definitions/standing.md')
CH5_BAND_A = CH5_BAND_A_PARTS[0]
CH5_BAND_C_PARTS = ('definitions/living_conditions_and_belonging.md', 'definitions/labor_and_economic_floor.md', 'definitions/stewardship_and_trust.md', 'definitions/privacy_and_information.md', 'definitions/materiality_and_scrutiny.md', 'definitions/safety_resilience_emergency.md', 'definitions/ecology_and_sustainability.md', 'definitions/efficiency_capacity_dependency.md', 'definitions/systems_institutions_charters.md', 'definitions/capture_and_resistance.md', 'definitions/forums_and_routing.md', 'definitions/standing.md', 'definitions/system_certification.md', 'definitions/institutional_certification.md', 'definitions/reopening_and_review.md', 'definitions/timing_and_urgency.md', 'definitions/adoption_and_transition.md', 'definitions/inter_adopter_relations.md')
CH5_BAND_C = CH5_BAND_C_PARTS[0]
CH5_BAND_I_PARTS = ('definitions/corpus_and_authority.md', 'definitions/interpretation_and_compliance.md', 'definitions/markets_incentives_innovation.md', 'definitions/privacy_and_information.md')
CH5_BAND_I = CH5_BAND_I_PARTS[0]
CH5_BAND_O_PARTS = ('definitions/privacy_and_information.md', 'definitions/truth_and_publication.md', 'definitions/transparency_and_audit.md', 'definitions/materiality_and_scrutiny.md', 'definitions/adoption_and_transition.md')
CH5_BAND_O = CH5_BAND_O_PARTS[0]
CH5_BAND_P_PARTS = ('definitions/sentience_and_personhood.md', 'definitions/agency_consent_expression.md', 'definitions/development_family_care.md', 'definitions/community_and_fairness.md', 'definitions/collective_choice_and_association.md', 'definitions/living_conditions_and_belonging.md', 'definitions/privacy_and_information.md')
CH5_BAND_P = CH5_BAND_P_PARTS[0]
CH5_BANDS = ('definitions/corpus_and_authority.md', 'definitions/interpretation_and_compliance.md', 'definitions/sentience_and_personhood.md', 'definitions/agency_consent_expression.md', 'definitions/development_family_care.md', 'definitions/community_and_fairness.md', 'definitions/collective_choice_and_association.md', 'definitions/living_conditions_and_belonging.md', 'definitions/labor_and_economic_floor.md', 'definitions/markets_incentives_innovation.md', 'definitions/governance_architecture.md', 'definitions/stewardship_and_trust.md', 'definitions/privacy_and_information.md', 'definitions/truth_and_publication.md', 'definitions/transparency_and_audit.md', 'definitions/materiality_and_scrutiny.md', 'definitions/safety_resilience_emergency.md', 'definitions/ecology_and_sustainability.md', 'definitions/efficiency_capacity_dependency.md', 'definitions/systems_institutions_charters.md', 'definitions/capture_and_resistance.md', 'definitions/harm_and_proportionality.md', 'definitions/force_and_coercion.md', 'definitions/forums_and_routing.md', 'definitions/accountability_and_redress.md', 'definitions/standing.md', 'definitions/system_certification.md', 'definitions/institutional_certification.md', 'definitions/reopening_and_review.md', 'definitions/timing_and_urgency.md', 'definitions/adoption_and_transition.md', 'definitions/inter_adopter_relations.md')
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
