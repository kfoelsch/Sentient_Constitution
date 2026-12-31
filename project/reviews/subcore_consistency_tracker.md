# Subcore consistency review tracker

Working file, not corpus text. Started 2026-12-11 for the custodian's pre-announcement pass over every `subcore_*` file.

**Standard:** [CONSISTENCY-CHECK-01](../../doc_architecture.md#consistency-check-before-editing-consistency-check-01).

**How it works:** before the custodian edits a file, Claude runs a consistency check on it and reports what works, gaps ranked by importance, and fixes marked either *meaning* (needs the custodian's sign-off) or *wiring/cleanup* (applied after the custodian says go). Claude stays one file ahead.

**What each check covers:**
1. the finished core (`core_*`): the file's chapter, the Chapter One owner register, and any core text it cites or restates;
2. its own chapter's subcore files and the rest of the subcore;
3. the implementation corpora (CJS, CS, CI, CF) that cite it;
4. house style: placement block with Upstream/Downstream lines, §1 Purpose, Role, and Scope, plain-terms lines, Trace blocks, canonical anchors; and
5. layout: every section that `SECTION_SPLIT_FOCUS=<file> make section-split-audit-list` lists, and every sub-bullet that does not complete the line above it.

**Report timing (custodian preference, 2026-12-11):** show the custodian only the report for the file being worked on. The next file is checked ahead, but its report is held until the custodian finishes the current file.

**Statuses:** Not checked · Checked · Custodian editing · Done.

**Subcore 3 band-file plan (custodian approved 2026-12-11):** [Subcore 3 band files: readability and consistency plan](https://claude.ai/artifact/69J9A9Qg4nTKfg97k1p4fg). Decisions: split 3-L into 3-L1 to 3-L4, 3-K into 3-K1 to 3-K3, and 3-O into 3-O1 and 3-O2, with numbered sub-letters (3-M and 3-N keep their letters; letters follow the 2026-12-11 re-lettering, move 1532, which moved Constitutional Performance to 3-J); split before the mechanical passes; In scope template labels Covers, Rule, and Not a defense (Excludes dropped, since Out of scope does that job), confirmed on a 3-M pilot and written into CONSISTENCY-CHECK-01 (move 1534). Phases:
1. Apex files 3-D to 3-I and 3-J: standard check, one file at a time (custodian, 2026-12-11); the shared findings below are applied file by file.
2. Template pilot: about five 3-M entries; template then written into CONSISTENCY-CHECK-01. Done (moves 1533 and 1534). The custodian then asked for the rest of 3-M on the template before the splits; done in move 1535.
3. Split 3-L, 3-K, 3-O (one move each; anchors unchanged, file paths rewritten). 3-L split into 3-L1–3-L4 in move 1626; 3-K split into 3-K1–3-K3 in move 1627; 3-O split into 3-O1–3-O2 in move 1628.
4. Mechanical passes on all band files: Trace grouping and implementation pointers into widgets; measure and failure fields; variant labels; inline lists (each flag from the INLINE-LIST count reviewed, then split into sub-items where the semicolons or links separate real items).
5. File by file: consistency check and In scope rewrite. Order: 3-M, 3-N, 3-L2, 3-L3, 3-L4, 3-O1, 3-O2, 3-K1, 3-K2, 3-K3, 3-L1.
6. Close-out: full audit report, tracker done, merge.

Baseline counts (2026-12-11; heavy bullets, over 350 visible characters per `LONG_LIST_FOCUS=<file> make long-bullet-list-audit` / long lists): 3-K 61 / 188; 3-L 57 / 228; 3-M 10 / 33; 3-N 28 / 65; 3-O 27 / 159. (Counted on raw line length, links included, the heavy figures were 218, 235, 56, 100, and 159.) Inline lists (INLINE-LIST, added 2026-12-11): 3-D 3, 3-E 4, 3-F 8, 3-G 5, 3-H 5, 3-I 6, 3-K 124, 3-L 153, 3-M 25, 3-N 50, 3-O 58, 3-J 2.

**Order:** numeric (the files are already in dependency order: Chapter Three's mechanics and definitions come first). Adjustments: the five large band files (3-K, 3-L, 3-M, 3-N, 3-O) are checked in cluster-sized chunks with one report each; each Chapter Nine certification file is checked against its Chapter Eight twin. The implementation corpora are a later phase, after the subcore settles.

**Cross-file themes found so far** (good candidates for one theme pass rather than file by file):
- *Former-chapter residue:* 14 files that were chapters until 2026-11-20 still say "this chapter" and use a **Chapter scope:** label (marked below).
- *Placement block:* 8 files still have the old placement block without explicit **Upstream:**/**Downstream:** links to their chapter (marked below).

| # | Subcore | File | Status | Notes |
|---|---|---|---|---|
| 1 | 3-A | [subcore_03.010_definition_structure.md](../../subcore_03.010_definition_structure.md) | Done 2026-12-11 (moves 1503–1506; custodian signed off) | former chapter: "this chapter" / "Chapter scope" residue |
| 2 | 3-B | [subcore_03.020_definition_integrity.md](../../subcore_03.020_definition_integrity.md) | Done 2026-12-11 (moves 1507–1513; custodian signed off) | former chapter: "this chapter" / "Chapter scope" residue |
| 3 | 3-C | [subcore_03.030_burden_traceability_verification.md](../../subcore_03.030_burden_traceability_verification.md) | Done 2026-12-11 (moves 1514–1518; custodian signed off) | former chapter: "this chapter" / "Chapter scope" residue |
| 4 | 3-D | [subcore_03.040_apex_accountability_leg.md](../../z_subcore_definitions/subcore_03.apex_accountability_leg.md) | Done 2026-12-11 (moves 1520–1521; custodian signed off) |  |
| 5 | 3-E | [subcore_03.045_apex_continuity_aim.md](../../z_subcore_definitions/subcore_03.apex_continuity_aim.md) | Done 2026-12-11 (moves 1522–1525; custodian signed off) |  |
| 6 | 3-F | [subcore_03.050_apex_flourishing_aim.md](../../z_subcore_definitions/subcore_03.apex_flourishing_aim.md) | Done 2026-12-11 (move 1526; custodian signed off) |  |
| 7 | 3-G | [subcore_03.055_apex_oversight_leg.md](../../z_subcore_definitions/subcore_03.apex_oversight_leg.md) | Done 2026-12-11 (move 1527; custodian signed off) |  |
| 8 | 3-H | [subcore_03.060_apex_participation_leg.md](../../z_subcore_definitions/subcore_03.apex_participation_leg.md) | Done 2026-12-11 (move 1528; custodian signed off) |  |
| 9 | 3-I | [subcore_03.065_apex_timeliness_leg.md](../../z_subcore_definitions/subcore_03.apex_timeliness_leg.md) | Done 2026-12-11 (move 1529; custodian signed off) |  |
| 10 | 3-J | [subcore_03.068_apex_constitutional_performance.md](../../z_subcore_definitions/subcore_03.apex_constitutional_performance.md) | Done 2026-12-11 (moves 1531–1532; custodian signed off; re-lettered from 3-O) |  |
| 11 | 3-K | [subcore_03.070_band_accountability.md](../../core_03.000_definitions_home.md) | Split 2026-12-14 (move 1627; 3-K1–3-K3); general cleanup applied, custodian confirmation pending | Large: consistency review follows the split and mechanical pass |
| 12 | 3-L | [subcore_03.075_band_continuity.md](../../core_03.000_definitions_home.md) | Split 2026-12-14 (move 1626; 3-L1–3-L4); cleanup applied, custodian confirmation pending | 3-L2: fixed split labels and duplicate heading; moved implementation pointers; all 18 In scope entries now have Covers; grouped three topic lists; move 1717 grouped the System Alignment Certification Trace links and corrected the Chapter Fifteen locator; 1722 corrected three Chapter Fifteen parenthetical labels from 20.000 to 15.000; 1728 split the semi-independent joint-invocation, scope, and canonical-owner packed bullets into sub-items; 1731 separated SAC’s audit-process status from its non-substitution rule; 1732 replaced the packed canonical-process pointer sentence with two plain sentences; 1733 separated the canonical owner from supporting references; 1734 clarified the canonical Subcore 8-F pointer and Chapter Three boundary; 1735 separated the System Classification Record’s canonical owners from read-with references; 1736 separated the System Data Types Record’s canonical content owners from read-with references; 1737 separated canonical Subcore 4-A content from the Subcore 8-B/8-F incorporation note; 1738 separated the System Classification Record owner statement from its incorporation note; 1739 separated the System Data Types Record subject from its material-audited-information status; 1740 split Risk Evaluation secondary co-measures into items; 1741 separated Shared-System Capacity cluster-component pointers; 1749 grouped the System Certification, System Classification, and System Data Types Record read-with references by topic; 1751 grouped System Certification Record assessment fields by topic; 1752 grouped Risk Evaluation and Wellbeing read-with, co-measure, and failure lists by topic; 1753 grouped System Alignment Certification Rule statements by role; 1754 grouped Shared-System Capacity, Constitutional Efficiency, and Avoidable Burden Trace pointers by topic; 1755 grouped Avoidable Burden and Burden-Reduction Duty measures and read-with references; 1756 separated Shared-System Capacity outcome measures from traceability; 1757 grouped System Data Types Record required fields into four topics; 1758 grouped Self-Healing assessment dimensions into three topics; 1765 corrected the Burden-Reduction Duty Chapter Nineteen label; focused list review (31 long lists and 0 inline lists remain). 3-L3: 1767 corrected four Chapter Nineteen and Twenty-One numbering labels; corrected ecological cluster owner floors and anchor routing; applied Covers, Rule, and Not a defense to five ecological definitions using Articles I-A to I-D and XVIII-C; moved CS-4.335 to Implementation owner; corrected four §5.1 chapter labels and trace Owner floor placement; aligned continuation wording with §5.1 reauthorization; applied the template to Emergency and Contingency, Constitutional Emergency, Stakeholder Emergency, and Emergency Pre-Deliberation Action using existing Chapters Sixteen and Nineteen rules; grouped Dependency relationship features by structure/balance and visibility/exit; grouped the Ecological Integrity Trace, assessment, co-measures, outcomes, and failure indicators; grouped Ecological Recovery Capacity Trace, causal pathways, and co-measures; grouped Ecological Footprint and Sustainability Trace links by role; grouped Intergenerational Responsibility ecology, co-measures, and failure lists. Focused list review is at 61 long lists and 25 inline lists and continues. 3-L4: 1768 corrected two Chapter Nineteen §5 labels; 1773 removed a duplicate heading and corrected the Continuity frame and Read with labels; 1774 applied Covers, Rule, and Not a defense to Fair Compensation and Safe Conditions. 1778 applied the template to Leisure and Rest, Creative Work Attribution, Training-Data Use, and Anti-Displacement Floor and clarified the rest gloss. 1781 applied the template to four privacy definitions and to Trust and Trustworthiness. Consistency review continues. |
| 13 | 3-M | [subcore_03.080_band_integrative.md](../../core_03.000_definitions_home.md) | Checked 2026-12-14 (move 1630; cleanup applied; custodian confirmation pending) | Compared with the core, the rest of the subcore, and implementation files; no meaning change identified. Mechanical list flags reviewed; real grouped items were split and implementation references routed. |
| 14 | 3-N | [subcore_03.085_band_oversight.md](../../core_03.000_definitions_home.md) | Checked 2026-12-14 (move 1631; cleanup applied; custodian confirmation pending) | Compared with core, the rest of Subcore 3, and implementation corpora. Materiality ownership wording clarified against 3-M. In scope template gaps and list flags recorded for follow-up. |
| 15 | 3-O | [subcore_03.090_band_participation.md](../../core_03.000_definitions_home.md) | Split 2026-12-14 (move 1628; 3-O1–3-O2); cleanup applied, custodian confirmation pending | Large: consistency review follows the split and mechanical pass |
| 16 | 4-A | [subcore_04.010_data_types.md](../../subcore_04.010_data_types.md) | Checked 2026-12-11 (data type pass, moves 1500–1502) |  |
| 16b | 4-B | [subcore_04.020_data_governance_and_control.md](../../subcore_04.020_data_governance_and_control.md) | Done 2026-12-19 (move 1998; custodian signed off) | Body text checked with 4-A on 2026-12-11 |
| 16c | 4-C | [subcore_04.030_data_types_open_and_audit.md](../../subcore_04.030_data_types_open_and_audit.md) | Done 2026-12-19 (move 1998; custodian signed off) | Body text checked with 4-A on 2026-12-11 |
| 16d | 4-D | [subcore_04.040_data_types_restricted_and_non_accessible.md](../../subcore_04.040_data_types_restricted_and_non_accessible.md) | Done 2026-12-19 (move 1998; custodian signed off) | Body text checked with 4-A on 2026-12-11 |
| 16e | 4-E | [subcore_04.050_data_types_creative_works_and_grants.md](../../subcore_04.050_data_types_creative_works_and_grants.md) | Done 2026-12-19 (move 1998; custodian signed off) | Body text checked with 4-A on 2026-12-11 |
| 17 | 4-F | [subcore_04.060_integrity_triggers_enforcement.md](../../subcore_04.060_integrity_triggers_enforcement.md) | Done 2026-12-13 (move 1566; custodian signed off); rechecked 2026-12-25 (moves 2499, 2501, 2503, 2507, 2510, 2511, 2513, 2516, 2519, 2524, 2525, 2527, 2531, 2532, 2535, 2536, 2539) | Seven meaning changes and cleanup applied at the custodian's request; custodian signed off 2026-12-25 (move 2537) |
| 18 | 4-G | [subcore_04.070_adoption_transition_architecture.md](../../subcore_04.070_adoption_transition_architecture.md) | Done 2026-12-13 (move 1567; custodian signed off); reorganized 2026-12-27 (moves 2676–2732) and signed off again in move 2734 |  |
| 19 | 6-A | [subcore_06.010_constitutional_lanes.md](../../subcore_06.010_constitutional_lanes.md) | Done 2026-12-13 (move 1568; custodian signed off) |  |
| 20 | Electoral Office | [subcore_07.services_electoral.md](../../z_subcore_offices/subcore_07.services_electoral.md) | Done 2026-12-19 (move 1992; custodian renewed sign-off) |  |
| 21 | Public Policy Office | [subcore_07.planning_policy.md](../../z_subcore_offices/subcore_07.planning_policy.md) | Done 2026-12-19 (move 2007; custodian signed off) |  |
| 22 | Public Stewardship Office | [subcore_07.planning_stewardship.md](../../z_subcore_offices/subcore_07.planning_stewardship.md) | Done 2026-12-19 (move 2026; custodian signed off) |  |
| 23 | Public Information Office | [subcore_07.records_information.md](../../z_subcore_offices/subcore_07.records_information.md) | Done 2026-12-13 (move 1572; custodian signed off) |  |
| 24 | Public Risk Office | [subcore_07.technical_risk.md](../../z_subcore_offices/subcore_07.technical_risk.md) | Done 2026-12-13 (moves 1551, 1553–1555; custodian signed off) |  |
| 25 | Public Safety Office | [subcore_07.oversight_safety.md](../../z_subcore_offices/subcore_07.oversight_safety.md) | Checked 2026-12-26 (move 2562; eight meaning changes and cleanup applied; combined causes and shared exposures added in move 2563; inspections and danger stops added in move 2566; entry rules tied to Articles VII-F and XVIII-E in move 2571; further changes through move 2612; custodian signed off 2026-12-26 in move 2614 and again in move 2674) | Purpose edit and readability pass 2026-12-13 (move 1558). |
| 26 | Public Audit Office | [subcore_07.oversight_audit.md](../../z_subcore_offices/subcore_07.oversight_audit.md) | Done 2026-12-13 (move 1574; custodian signed off); changed 2026-12-25 (move 2524) |  |
| 27 | Public Tax Office | [subcore_07.finance_tax.md](../../z_subcore_offices/subcore_07.finance_tax.md) | Done 2026-12-13 (move 1575; custodian signed off) |  |
| 28 | Public Disclosure Office | [subcore_07.records_disclosure.md](../../z_subcore_offices/subcore_07.records_disclosure.md) | Done |  |
| 29 | Public Research Evaluation Office | [subcore_07.technical_research_evaluation.md](../../z_subcore_offices/subcore_07.technical_research_evaluation.md) | Done |  |
| 30 | Public Creation and Invention Office | [subcore_07.records_creation_and_invention.md](../../z_subcore_offices/subcore_07.records_creation_and_invention.md) | Done |  |
| 31 | Public Remedy and Restoration Office | [subcore_07.services_remedy_and_restoration.md](../../z_subcore_offices/subcore_07.services_remedy_and_restoration.md) | Done |  |
| 31a | Public Backup Office | [subcore_07.planning_backup.md](../../z_subcore_offices/subcore_07.planning_backup.md) | Done | New 2026-12-12 (move 1553) |
| 31b | Public Compensation Office | [subcore_07.finance_compensation.md](../../z_subcore_offices/subcore_07.finance_compensation.md) | Done | New 2026-12-13 (move 1556); Named parties added 2026-12-26 |
| 31c | Public Consular and Treaty Office | [subcore_07.services_consular_and_treaty.md](../../z_subcore_offices/subcore_07.services_consular_and_treaty.md) | Done | Signed off |
| 31d | Public Infrastructure Office | [subcore_07.resilience_infrastructure.md](../../z_subcore_offices/subcore_07.resilience_infrastructure.md) | Done | Signed off |
| 31e | Public Ecology Office | [subcore_07.resilience_ecology.md](../../z_subcore_offices/subcore_07.resilience_ecology.md) | Done | Signed off |
| 31f | Public Contracting Office | [subcore_07.finance_contracting.md](../../z_subcore_offices/subcore_07.finance_contracting.md) | Done | Signed off |
| 31g | Public Standards Office | [subcore_07.technical_standards.md](../../z_subcore_offices/subcore_07.technical_standards.md) | Checked 2026-12-27 | Cleanup applied (4 bare chapter cites, 5 structure-density items, §9 SPC split); 8 newer `core_07.000` §8.3 *Works with* back-links noted below; custodian confirmation pending |
| 31h | Public Root-Cause Evaluation Office | [subcore_07.technical_root_cause_evaluation.md](../../z_subcore_offices/subcore_07.technical_root_cause_evaluation.md) | Checked 2026-12-27 | Cleanup applied (2 structure-density items, §4 and §9 SPC splits); 4 newer `core_07.000` §8.3 *Works with* back-links noted below; custodian confirmation pending |
| 31i | Public Reserve Office | [subcore_07.finance_reserve.md](../../z_subcore_offices/subcore_07.finance_reserve.md) | Checked 2026-12-27 | Cleanup applied (4 structure-density items, §9 SPC split); 1 newer `core_07.000` §8.3 *Works with* back-link (`Public Monetary Office`) noted below; custodian confirmation pending |
| 31j | Public Education Office | [subcore_07.living_education.md](../../z_subcore_offices/subcore_07.living_education.md) | Checked 2026-12-27 | Cleanup applied (4 structure-density items, §9 SPC split); 2 newer `core_07.000` §8.3 *Works with* back-links (`Public Support and Care Office`, `Public Registry and Licensing Office`) noted below; custodian confirmation pending |
| 31k | Exceptional Powers Review Office | [subcore_07.oversight_exceptional_powers_review.md](../../z_subcore_offices/subcore_07.oversight_exceptional_powers_review.md) | Checked 2026-12-27 | Expanded for custody inspection (move 2644); Named parties added; cleanup applied (3 structure-density items, §9 SPC split); 2 newer *Works with* back-links (`Public Data Protection Office`, `Public Advocate Office`) noted below; custodian confirmation pending |
| 31l | External Intelligence Office | [subcore_07.security_external_intelligence.md](../../z_subcore_offices/subcore_07.security_external_intelligence.md) | Checked 2026-12-27 | Fixed 3 broken `Article XXVII (*...*)-A/-B/-C` citations; cleanup applied (4 structure-density items, §9 SPC split); 1 newer *Works with* back-link (`Public Data Protection Office`) noted below; custodian confirmation pending |
| 31m | Public Health Office | [subcore_07.living_health.md](../../z_subcore_offices/subcore_07.living_health.md) | Checked | Expanded for food/water recall handoff (move 2644); re-sign-off pending |
| 31n | Public Housing Office | [subcore_07.living_housing.md](../../z_subcore_offices/subcore_07.living_housing.md) | Checked 2026-12-27 | New 2026-12-26 (move 2576); clean on all layout/cite audits; 4 newer *Works with* back-links (`Public Support and Care Office`, `Public Refuge and Civil Registry Office`, `Public Emergency Management Office`, `Public Advocate Office`) noted below; custodian confirmation pending |
| 31o | Public Inspection Office | [subcore_07.oversight_inspection.md](../../z_subcore_offices/subcore_07.oversight_inspection.md) | Checked 2026-12-27 | New 2026-12-26 (move 2602); expanded (move 2644); clean on all layout/cite audits; 1 newer *Works with* back-link (`Public Labor Office`) noted below; custodian confirmation pending |
| 31p | Public Monetary Office | [subcore_07.finance_monetary.md](../../z_subcore_offices/subcore_07.finance_monetary.md) | Checked 2026-12-27 | New 2026-12-26 (move 2627); clean on all layout, cite, and *Works with* checks; custodian confirmation pending |
| 31q | Public Financial Supervision Office | [subcore_07.finance_financial_supervision.md](../../z_subcore_offices/subcore_07.finance_financial_supervision.md) | Checked 2026-12-27 | New 2026-12-26 (move 2628); clean on all layout, cite, and *Works with* checks; custodian confirmation pending |
| 31r | Public Market Integrity Office | [subcore_07.markets_market_integrity.md](../../z_subcore_offices/subcore_07.markets_market_integrity.md) | Checked 2026-12-27 | New 2026-12-26 (move 2629); clean on all layout/cite audits; 2 newer *Works with* back-links (`Public Labor Office`, `Public Registry and Licensing Office`) noted below; custodian confirmation pending |
| 31s | Public Data Protection Office | [subcore_07.records_data_protection.md](../../z_subcore_offices/subcore_07.records_data_protection.md) | Checked 2026-12-27 | New 2026-12-26 (move 2630); clean on all layout/cite audits; 2 newer *Works with* back-links (`Public Refuge and Civil Registry Office`, `Public Archives Office`) noted below; custodian confirmation pending |
| 31t | Public Support and Care Office | [subcore_07.living_support_and_care.md](../../z_subcore_offices/subcore_07.living_support_and_care.md) | Checked 2026-12-27 | New 2026-12-26 (move 2631); clean on all layout/cite audits; 3 newer *Works with* back-links (`Public Refuge and Civil Registry Office`, `Public Emergency Management Office`, `Public Advocate Office`) noted below; custodian confirmation pending |
| 31u | Public Labor Office | [subcore_07.markets_labor.md](../../z_subcore_offices/subcore_07.markets_labor.md) | Checked 2026-12-27 | New 2026-12-26 (move 2632); clean on all layout, cite, and *Works with* checks; custodian confirmation pending |
| 31v | Public Refuge and Civil Registry Office | [subcore_07.services_refuge_and_civil_registry.md](../../z_subcore_offices/subcore_07.services_refuge_and_civil_registry.md) | Checked 2026-12-27 | New 2026-12-26 (move 2635); clean on all layout, cite, and *Works with* checks; custodian confirmation pending |
| 31w | Public Emergency Management Office | [subcore_07.resilience_emergency_management.md](../../z_subcore_offices/subcore_07.resilience_emergency_management.md) | Checked 2026-12-27 | New 2026-12-26 (move 2637); clean on all layout, cite, and *Works with* checks; custodian confirmation pending |
| 31x | Public Advocate Office | [subcore_07.services_advocate.md](../../z_subcore_offices/subcore_07.services_advocate.md) | Checked 2026-12-27 | New 2026-12-26 (move 2639); clean on all layout, cite, and *Works with* checks; custodian confirmation pending |
| 31y | Public Registry and Licensing Office | [subcore_07.markets_registry_and_licensing.md](../../z_subcore_offices/subcore_07.markets_registry_and_licensing.md) | Checked 2026-12-27 | New 2026-12-26 (move 2641); clean on all layout, cite, and *Works with* checks; custodian confirmation pending |
| 31z | Public Archives Office | [subcore_07.records_archives.md](../../z_subcore_offices/subcore_07.records_archives.md) | Checked 2026-12-27 | New 2026-12-26 (move 2643); clean on all layout, cite, and *Works with* checks; custodian confirmation pending |
| 32 | 8-A | [subcore_08.010_system_classification.md](../../subcore_08.010_system_classification.md) | Done 2026-12-25 (move 2412; custodian signed off) |  |
| 33 | 8-B | [subcore_08.020_system_alignment_certification_evaluation.md](../../subcore_08.020_system_alignment_certification_evaluation.md) | Done | former chapter: "this chapter" / "Chapter scope" residue |
| 34 | 8-C | [subcore_08.030_certification_seats_forum_roles_sequence.md](../../subcore_08.030_certification_seats_forum_roles_sequence.md) | Done |  |
| 35 | 8-D | [subcore_08.040_system_alignment_certification_forum_process_outcomes.md](../../subcore_08.040_system_alignment_certification_forum_process_outcomes.md) | Done | former chapter: "this chapter" / "Chapter scope" residue |
| 36 | 8-E | [subcore_08.050_system_certification_record_contents.md](../../subcore_08.050_system_certification_record_contents.md) | Done |  |
| 37 | 8-F | [subcore_08.060_system_alignment_certification_records_recertification.md](../../subcore_08.060_system_alignment_certification_records_recertification.md) | Done | former chapter: "this chapter" / "Chapter scope" residue |
| 38 | 9-A | [subcore_09.010_institution_class_evaluation_items.md](../../subcore_09.010_institution_class_evaluation_items.md) | Done |  |
| 39 | 9-B | [subcore_09.020_institutional_alignment_certification_evaluation.md](../../subcore_09.020_institutional_alignment_certification_evaluation.md) | Done | Compare with twin 8-B; former chapter: "this chapter" / "Chapter scope" residue |
| 40 | 9-C | [subcore_09.030_institutional_certification_seats_sequence_readiness.md](../../subcore_09.030_institutional_certification_seats_sequence_readiness.md) | Done |  |
| 41 | 9-D | [subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md](../../subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md) | Done | Compare with twin 8-D; former chapter: "this chapter" / "Chapter scope" residue; placement block lacks Upstream/Downstream lines |
| 42 | 9-E | [subcore_09.050_new_material_authority_system_reopening.md](../../subcore_09.050_new_material_authority_system_reopening.md) | Done |  |
| 43 | 9-F | [subcore_09.060_institutional_alignment_certification_records_recertification.md](../../subcore_09.060_institutional_alignment_certification_records_recertification.md) | Done | Compare with twin 8-F; former chapter: "this chapter" / "Chapter scope" residue; placement block lacks Upstream/Downstream lines |
| 44 | 10-A | [subcore_10.010_standing_record_event_types_fields_custody.md](../../subcore_10.010_standing_record_event_types_fields_custody.md) | Done |  |
| 45 | 10-B | [subcore_10.020_standing_assessment.md](../../subcore_10.020_standing_assessment.md) | Done | former chapter: "this chapter" / "Chapter scope" residue; placement block lacks Upstream/Downstream lines |
| 46 | 10-C | [subcore_10.030_route_descriptor_constitutional_input_tables.md](../../subcore_10.030_route_descriptor_constitutional_input_tables.md) | Done |  |
| 47 | 10-D | [subcore_10.040_standing_measurement.md](../../subcore_10.040_standing_measurement.md) | Done | former chapter: "this chapter" / "Chapter scope" residue; placement block lacks Upstream/Downstream lines |
| 48 | 10-E | [subcore_10.050_integration_record_processing_order.md](../../subcore_10.050_integration_record_processing_order.md) | Done |  |
| 49 | 10-F | [subcore_10.060_standing_integration.md](../../subcore_10.060_standing_integration.md) | Done | former chapter: "this chapter" / "Chapter scope" residue; placement block lacks Upstream/Downstream lines |
| 50 | 11-A | [subcore_11.010_recency_competency_clearance.md](../../subcore_11.010_recency_competency_clearance.md) | Done |  |
| 51 | 12-A | [subcore_12.010_special_locks.md](../../subcore_12.010_special_locks.md) | Done |  |
| 52 | 12-B | [subcore_12.020_protective_containment_and_stasis.md](../../subcore_12.020_protective_containment_and_stasis.md) | Done |  |
| 52a | 12-C | [subcore_12.030_consequence_orders_dissolution.md](../../subcore_12.030_consequence_orders_dissolution.md) | Done | Added 2026-12-14 from CI-12.210 and CI-18.205 |
| 53 | 13-A | [subcore_13.010_cross_adopter_checks_remedy_durability.md](../../subcore_13.010_cross_adopter_checks_remedy_durability.md) | Done |  |
| 54 | 14-A | [subcore_14.010_misconduct_pattern_applications.md](../../subcore_14.010_misconduct_pattern_applications.md) | Done | former chapter: "this chapter" / "Chapter scope" residue |
| 55 | 16-A | [subcore_15.010_forum_intake_default_venue.md](../../subcore_15.010_forum_intake_default_venue.md) | Done |  |
| 56 | 16-B | [subcore_15.020_forum_case_seats_contest_routing.md](../../subcore_15.020_forum_case_seats_contest_routing.md) | Done |  |
| 56a | 17-A | [subcore_16.010_shared_technical_standards.md](../../subcore_16.010_shared_technical_standards.md) | Done | Added 2026-12-15 from CF-15.440 |
| 56b | 17-B | [subcore_16.020_stage_targets_outer_bounds.md](../../subcore_16.020_stage_targets_outer_bounds.md) | Done | Added 2026-12-15 from CF-15.445 |
| 56c | 17-C | [subcore_16.030_forum_continuity.md](../../subcore_16.030_forum_continuity.md) | Done | Added 2026-12-15 from CF-15.450 |
| 56d | 17-D | [subcore_16.040_forum_record_retention_custody.md](../../subcore_16.040_forum_record_retention_custody.md) | Done | Added 2026-12-15 from CF-15.465 |
| 57 | 18-A | [subcore_17.010_taxation.md](../../subcore_17.010_taxation.md) | Done |  |
| 57a | 17-B (new numbering) | [subcore_17.020_public_spending.md](../../subcore_17.020_public_spending.md) | Done 2026-12-27 (move 2818; custodian signed off) | New 2026-12-27 (move 2761) |
| 58 | 19-A | [subcore_18.010_special_enforcement.md](../../subcore_18.010_special_enforcement.md) | Done 2026-12-18 (custodian signed off) | former chapter: "this chapter" / "Chapter scope" residue; placement block lacks Upstream/Downstream lines |
| 59 | 19-B | [subcore_18.020_special_enforcement_procedure.md](../../subcore_18.020_special_enforcement_procedure.md) | Done 2026-12-18 (custodian signed off) |  |
| 60 | 19-C | [subcore_18.030_domestic_violence_and_coercive_control.md](../../subcore_18.030_domestic_violence_and_coercive_control.md) | Done 2026-12-18 (custodian signed off) | placement block lacks Upstream/Downstream lines |
| 61 | 19-D | [subcore_18.040_violence_risk_and_survivor_safeguards.md](../../subcore_18.040_violence_risk_and_survivor_safeguards.md) | Done 2026-12-18 (custodian signed off) | placement block lacks Upstream/Downstream lines |
| 61a | 19-E | [subcore_18.050_trauma_informed_participation_safe_contact_and_data_protection.md](../../subcore_18.050_trauma_informed_participation_safe_contact_and_data_protection.md) | Done 2026-12-18 (custodian signed off) | row added 2026-12-18 (was missing from the tracker) |
| 62 | 20-A | [subcore_19.010_governance_disclosure.md](../../subcore_19.010_governance_disclosure.md) | Done |  |
| 63 | 20-B | [subcore_19.020_selection_funding.md](../../subcore_19.020_selection_funding.md) | Done |  |
| 64 | 20-C | [subcore_19.030_voting_entitlement.md](../../subcore_19.030_voting_entitlement.md) | Done |  |
| 65 | 20-D | [subcore_19.040_sortition_integrity.md](../../subcore_19.040_sortition_integrity.md) | Done |  |
| 66 | 20-E | [subcore_19.050_role_holders_interpretive_bodies.md](../../subcore_19.050_role_holders_interpretive_bodies.md) | Done |  |
| 67 | 20-F | [subcore_19.060_binding_collective_choice.md](../../subcore_19.060_binding_collective_choice.md) | Done |  |
| 67a | 20-G | [subcore_19.070_public_function_handover.md](../../subcore_19.070_public_function_handover.md) | Done | New 2026-12-12 (move 1553) |
| 68 | 21-A | [subcore_20.010_non_regression_determinations.md](../../subcore_20.010_non_regression_determinations.md) | Done |  |

## Phase 2 (optional): implementation corpora

CJS, CS, CI, and CF files (80), after the subcore pass. Not yet listed file by file.

## Open findings by file

### 3-A Definition structure (checked 2026-12-11)

All recommended fixes applied in move 1503; long lists, topic paragraph, and Implementation line in moves 1504–1505. Left for the 3-B review: the circular ownership of "evasion is non-compliance" (3-B §4 and the Non-Compliance definition in 3-M). Left for the band-file checks: 23 definitions with variant O labels ("In scope — X:", "Protection level:").

### 3-B Definition integrity (checked 2026-12-11)

Reported in the project thread. Open: §5.2–§5.3 standing text omits Subcore 10-B's fault requirement and honest-error rule (meaning); circular ownership of "evasion is non-compliance" between 3-A §4.2, 3-B §4, and the Non-Compliance definition in 3-M (meaning, decide with 3-A); Chapter One promises a misconduct routing hook that 3-B lacks; placement-block Upstream names 3-A instead of Chapter Three; missing Anti-Segmentation cite; plain-terms lines missing in §§4.2–5.4; §5.4 overstates what CJS sets.

Layout to fix with the cleanup: 4 lists flagged by the focused LONG-LIST-01 audit (§4 Trace Downstream, §4.1 fake-measures items, §5 Trace Downstream, §5.3 link types); the CJS-3.105 pointer in the §5 Trace Downstream list belongs in an Implementation line.

Noted for later files: 3-C §7 Trace labels 3-B §4.5 as "§4.6"; the Non-Compliance Trace in 3-M calls Compliance Evidence Standard "§5" (it is §7).

### 3-C Burden, traceability, verification (checked 2026-12-11; all fixes applied in moves 1514–1515)

Gaps, most important first:
1. Stale section numbers from the 2026-11-20 insertion of §2 (cleanup, but it decides what the exclusive pathway covers): §3 says the exclusive enforcement pathway and the one pipeline are "sections 1 through 6", which now leaves out §7 *Compliance Evidence Standard*, though §3's own five-step table runs §3–§7; §8 repeats "sections 1 through 6"; §4 says "sections 5 through 6" twice (should take in §7); §1 Role and the reader guidance send readers to "section 7" for the certification relationship, which is §8.
2. Stale chapter references from the reorganization: reader guidance says Chapter Fourteen owns Standing Records and verified input (it is Chapter Ten and Subcore 10-B; Chapter Fourteen is misconduct); §8 says Subcore 8-B supplies a "verified-input bridge to Chapter Fourteen" and calls 8-B "Chapters Eight through Thirteen"; §8 plain terms says "a free pass around Two through Four" (Subcores 3-A to 3-C); "those chapters", "Chapters Three and 4".
3. §8 covers only system certification. Institutional certification (Chapter Nine, Subcore 9-B) is not named, and §8 credits Subcore 8-B with "System and Institutional Certification Record duties" (records live in 8-E/8-F and 9-F). Wiring fix: name Chapter Nine alongside Chapter Eight.
4. §8 is labeled non-operative, yet holds "Readers must not treat…" rules (a certification does not lower the standards, and verified non-compliance can reopen certification). Meaning choice: make those three lines operative, or point to where they bind (Subcore 8-D §4).
5. Broken Trace links: §7 Upstream "Chapter Three, including its subcore" and §8 "Chapters Three and 4" both link to this file's own §3; §7 labels 3-B §4.5 as "§4.6"; one §7 Read-with item is split across two list items.
6. Stale Foreseeability labels ("Chapter Three Clustered Definitions (Foreseeability)") in §§5–6 Traces, with a duplicated Read-with line in §5; "Chapter Three Truth/Safety" labels should name Subcores 3-N and 3-L.
7. Placement block Upstream names Subcores 3-A and 3-B instead of Chapter Three.
8. Former-chapter residue: "this chapter" (10), "Chapter scope", "The chapter covers/leaves".

Layout: 5 lists flagged by LONG-LIST-01 (§1 Scope, §4 trace-map list, three in §7); the §6 Trace Downstream names CS-4.305 and CS-4.340, which belong in an Implementation widget for §6 (the §6 body duty naming CS-4.305 stays); no buried topic paragraphs found.

What works: the burden sits on the one claiming compliance and matches Chapter Three §5 and the Chapter One register; the five-step table is clear; §6's security limits (least restrictive, time-limited, independently verifiable, non-pretextual) are strong; §7's uncertainty line defers to 3-B §4.5 correctly; scientific-integrity duties for empirical claims are well placed.

### 4-A Data types (checked 2026-12-11)

Fixes applied in moves 1500–1502. No open items from that pass.

### Apex files 3-D to 3-I and 3-J: shared findings (checked 2026-12-11)

Found in all seven files, proposed as one theme pass: §1 opens "Chapter Three, X, is the constitutional owner" with no Purpose/Role/Subcore scope labels and the plain-terms line after the prose; placement Upstream/Downstream chain the files in reading order instead of naming Chapter Three and the band file; the file Trace opens "Downstream: Principles:" and splits list items mid-sentence; "leaf" appears 2 to 8 times per file; Out of scope names CJS; measurement headings mix "Measuring X" and "Measuring X (Preamble Measurement Family)"; italic housekeeping notes sit in plain-terms lines.

### 3-D Accountability and 3-E Continuity (checked 2026-12-11; report sent)

3-D: Primary measure links no measurement family; the Accountability family has only incentive and market rows, nothing measuring attribution and recourse, which is what its Primary failure tests (meaning); one Primary failure item breaks the "Non-compliant when" stem; Def.A1 to Def.A4 bullets repeat each name twice; Read-with labels this file's own anchor as a cluster and uses old "18.000" labels for Chapter Thirteen; 7-item measure list and 6-item failure list to group; Timeliness named as the only sibling leg.
3-E: Trace Read-with holds a rule (short-term gains that hollow the Tetrad fail Continuity) that Chapter Two §9 already states, split across list items; "(2.010 §18)" should be 2.050; Primary failure has no "Non-compliant when" stem; In scope defines the act of judging, not the aim; CS-4.335 in the measurement Trace belongs in an Implementation widget; Def.A4 Use of Force is listed as Continuity-primary but lives in 3-K (affects the 3-K split).

### Public Risk Office (checked 2026-12-12; fixes applied in move 1551)

Custodian decisions: keep the exception for naming a sentient who alone runs the activity, and reconcile §5 with §7; add the Chapter Two §4.1 exceptions (Developing Sentients, no present capacity) to "Not watched"; add Timeliness to *Grounded in*; apply all wiring and cleanup. No open items in the file.

Noted for other files:
- All twelve Chapter Seven office files use **Chapter scope:**, have no Trace blocks, and give an unlinked Downstream line; Public Risk Office's label is fixed, and the rest suit one theme pass.
- The same body is called "Technical Forum Domain" (Chapter Sixteen §3.2), "technical forum" (Subcore 11-A §4.5), and "technical specialist forum" (Article XIII-D): one corpus-wide name to choose.

### 3-F Flourishing (checked 2026-12-11; report sent)

Shared apex findings apply. File-specific: In scope defines the act of judging, not the aim (Preamble §1: sentient wellbeing sustained through truth, safety, trustworthiness, and meaningful agency); Primary measure links no measurement family; the Continuity pairing rule sits in Primary assessment but not in Primary failure (3-E now has its mirror there); Constituents bullets pack the definition and its cluster with semicolons; "Other Flourishing-primary clusters" lead-in needs the 3-E wording, and its 8 items group by band; Read-with list of 10 to group; Out of scope to match 3-E; question whether Def.I1 Corpus and Authority Stack and Def.A2 Forum Families belong among Flourishing-primary clusters.

Noted for the band-file phase: cluster Constitutional frame lines call Continuity and Integrative "legs" (Def.C1 to Def.C4, Def.I1), though Continuity is an aim and Integrative a band; Def.C2 and Def.C4 are Flourishing-primary but listed among the clusters that serve Continuity in 3-E.

### 3-L4 continuation (2026-12-14)

Move 1783 applies the definition template to the remaining likeness, stewardship, and trust-degradation entries. The source conditions and exclusions remain in place. Custodian sign-off remains pending.

### 3-O1 consistency pass (2026-12-14)

Move 1784 applies the definition template to the participation entries and corrects the LEQU scale references to Subcore 10-D §8. The existing exclusions, data classifications, and boundary notes remain. Long-list and plain-wording advisories remain for review. Custodian confirmation is pending.

### 3-O2 consistency pass (2026-12-14)

Move 1786 applies the definition template to the status, stakeholder-choice, and agency entries, corrects chapter-number references, and refreshes the Chapter Three worked examples. Long-list and plain-wording advisories remain. Custodian confirmation is pending.

### 3-K1 consistency pass (2026-12-14)

Move 1790 applies the definition template to the accountability entries and corrects chapter-number references and the Article IX-C citation. Long-list and plain-wording advisories remain. Custodian confirmation is pending.

### 3-K2 consistency pass (2026-12-14)

Move 1791 applies the definition template to governance, authority-seat, and market-structure entries and corrects chapter-number references. Long-list and plain-wording advisories remain. Custodian confirmation is pending.

### 3-K3 consistency pass (2026-12-14)

Move 1793 applies the definition template to the general harm, forum, record, and standing entries. Chapter-number references and the Subcore 10-D unified-scale citation were corrected. Specialized entries remain for custodian review. Long-list and plain-wording advisories remain.

### 3-L1 consistency pass (2026-12-14)

Move 1795 applies the definition template to adoption, certification, and timing entries. Cleanup corrected chapter-number references and linked Article XXXIII. No change of meaning was selected. The focused list scan still flags long and inline lists, so plain-wording review and custodian confirmation remain pending.

### Subcore 3 packed-list cleanup (2026-12-14)

Move 1797 separates 17 packed dependency-reference lists in 3-K1, 3-K2, and 3-L1 and splits two adoption failure lists into individual items. Remaining long-list flags include already structured lists and linked citations that need individual review.

### 3-L3 and 3-K3 definition follow-up (2026-12-14)

Move 1800 applies the definition template to the remaining general 3-L3 entries and two general incident entries in 3-K3. Specialized 3-K3 entries remain for custodian review. Long-list and plain-wording advisories remain.

### Subcore 3 chapter-reference follow-up (2026-12-14)

Move 1801 corrects 14 numeric chapter labels in 3-M, 3-N, 3-O1, and 3-O2 against the chapter registry. Custodian confirmation remains pending for the checked files.

### Subcore 3 close-out review (2026-12-14)

Moves 1827–1831 separated linked dependencies, trace references, measure lists, and failure alternatives. They refreshed the Chapter Three worked example, shrank the reference-density baseline, and added Rule fields from existing failure and measurement text. The full audit passed after those changes.

The general wording and layout pass is complete. Custodian confirmation remains pending for the checked files. Specialized 3-K3 entries remain for custodian review. Earlier sign-offs in the table apply to their recorded moves.

### Sentience and Personhood definitions (checked 2026-12-31; fixes applied in move 3205)

[File](../../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md); [report](https://claude.ai/artifact/8yfKG7sDT1qcCGu475CLCe). The custodian approved all eight changes of meaning and the cleanup on 2026-12-31. The file is not yet signed.

**Decision for the custodian.** Def.P1.7 says subclasses such as *Developing Sentient* do not narrow who counts as a sentient "unless they expressly say so". The Def.P1 introduction says they must not narrow it at all.

### Chapter Seven offices Public Standards Office to Public Archives Office (checked 2026-12-27)

Checked all 19 previously unchecked Chapter Seven office subcores (`Public Standards Office` through `External Intelligence Office` and `Public Housing Office` through `Public Archives Office`) against `core_07.000_independent_bodies.md` §7.3, sibling offices, implementation-corpus citations (`CF-15.440`), house style, and layout audits:

- **What works across all 19:** placement blocks (`Upstream`/`Read with`/`Downstream`), §1 `Purpose`/`Role`/`Subcore scope`/`Out of scope`/`Guarantees to every sentient`, §2 `Grounded in`, §3 `Competency gate` and `Named parties`, Trace blocks, plain-terms lines, internal `§` self-references, and the Previous/Next footer chain (`07.180` → `07.380` → `core_08.000`) are all present and consistent. No meaning conflicts with `core_07.000` §8.3 were found.
- **Cleanup applied (no change of meaning):** fixed 3 broken `**Article XXVII** (*...*)-A/-B/-C` citations in `External Intelligence Office`; qualified 4 bare `Chapter` cites in `Public Standards Office`; split `§9 Statistical Process Control` in `Public Standards Office` through `External Intelligence Office` into the standard `9.1`–`9.4` subsections and split `Public Root-Cause Evaluation Office` §4 into `4.1`–`4.4` (clearing 7 `section_split` baseline entries); and grouped/split all 22 `structure_density` baseline entries across `Public Standards Office` through `External Intelligence Office`.
- **Optional wiring follow-up (for custodian review before adding cross-office bullets):** 11 subcores written before later 2026-12-26 offices were added do not yet mirror back-links in their `Working with Other Bodies` / `Working with the Other Offices` sections for newer siblings already listed under `*Works with:*` in `core_07.000` §8.3:
  - `Public Standards Office` (missing `Public Education Office`, `Public Health Office`, `Public Monetary Office`, `Public Financial Supervision Office`, `Public Market Integrity Office`, `Public Data Protection Office`, `Public Registry and Licensing Office`, `Public Archives Office`);
  - `Public Root-Cause Evaluation Office` (missing `Public Financial Supervision Office`, `Public Data Protection Office`, `Public Emergency Management Office`, `Public Advocate Office`);
  - `Public Reserve Office` (missing `Public Monetary Office`);
  - `Public Education Office` (missing `Public Support and Care Office`, `Public Registry and Licensing Office`);
  - `Exceptional Powers Review Office` (missing `Public Data Protection Office`, `Public Advocate Office`);
  - `External Intelligence Office` (missing `Public Data Protection Office`);
  - `Public Housing Office` (missing `Public Support and Care Office`, `Public Refuge and Civil Registry Office`, `Public Emergency Management Office`, `Public Advocate Office`);
  - `Public Inspection Office` (missing `Public Labor Office`);
  - `Public Market Integrity Office` (missing `Public Labor Office`, `Public Registry and Licensing Office`);
  - `Public Data Protection Office` (missing `Public Refuge and Civil Registry Office`, `Public Archives Office`); and
  - `Public Support and Care Office` (missing `Public Refuge and Civil Registry Office`, `Public Emergency Management Office`, `Public Advocate Office`).

**Decision for the custodian.** [Subcore 3-C §3](../../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation) says verified non-compliance reopens a certification on its own. [Subcore 8-F §4.2](../../subcore_08.060_system_alignment_certification_records_recertification.md#42-reopening-triggers) says review reopens for material verified non-compliance on the certified scope, and [Subcore 9-F §4.2](../../subcore_09.060_institutional_alignment_certification_records_recertification.md#42-reopening-triggers) applies the system triggers to institutions. Recommend stating that material verified non-compliance on the certified scope reopens review. The wording has been left for sign-off because the choice affects when review reopens.
