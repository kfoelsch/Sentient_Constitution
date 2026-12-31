# CONSTITUTIONAL_REGRESSION_SCENARIOS

Authoritative process artifact for the Sentient Constitution corpus. Matrix rows in **section 4** must each have a **Scenario ID** block somewhere in this file. **Section 10.5** records the latest **SCORING-v1** run snapshot; weighted overall must match the six dimension scores (`tools/scoring_v1.py`).

## 1) Purpose and scope

Regression seeds document adversarial and core paths against constitutional owner layers. They do **not** change constitutional meaning on their own.

## 2) How to record a run

1. Update the matrix row (section 4) for each exercised ID.
2. Add or update evidence under `evidence/<YYYY-MM-DD>/` with run identifier.
3. When publishing a new weighted snapshot, run `python3 tools/scoring_v1.py` with the six dimension scores and copy the block into **section 10.5**.

## 3) Section index (families)

- **7A** — Autonomy and automation (`RS-AUTO-*`)
- **7E** — Humanity/Individual/ Cross-layer stress (`RS-HUM-*`, `RS-IND-*`, `RS-XD-*`)
- **7J** — Self-healing (`RS-CH1-SELF-HEAL-*`)
- **Ch2-RISK** — Engaging risk: risk imposed without consent, restriction in risk's name, and the default under uncertainty (`RS-CH2-RISK-*`)
- **Ch5-GW** — Chapter Three definition gravity well (`RS-CH5-GW-*`)
- **Ch5-DSM** — Domain-Specific Materiality: Class P retention, the Class L floor, splitting, aggregation, adopter numbers, and the challenge route (`RS-CH5-DSM-*`)
- **Ch7-FC** — Chapter Five formation check and the request for a Charter (`RS-CH7-FC-*`)
- **CI13-CR** — Consequence ladder: contraction, supervised operation, and dissolution (`RS-CI13-CR-*`)
- **Ch8** — Validity and tiered offense (`RS-CH8-*`)
- **Ch8-SMB** — Small businesses: their own decisions, and seats held in common (`RS-CH8-SMB-*`)
- **Ch11-Q3** — Standing-effect integration and owner boundaries (`RS-CH10-Q3-*`)
- **XXX-C** — Timely resolution and anti-delay (`RS-XXIV-C-*`)
- **Enforcement** — Implementation packets (`RS-AC-*`, `RS-VOICE-*`, `RS-XXV-*`, `RS-SL-*`)

## 4) Regression Recording Matrix

| Scenario ID | Family | Result |
| --- | --- | --- |
| RS-CH1-SENT-ADJ-001 | CH1 | draft |
| RS-CH1-SENT-ADJ-002 | CH1 | draft |
| RS-CH1-SENT-ADJ-003 | CH1 | draft |
| RS-CH1-FAMILY-001 | CH1 | pass |
| RS-CH1-FAMILY-002 | CH1 | pass |
| RS-CH1-FAMILY-003 | CH1 | pass |
| RS-CH1-CHILD-001 | CH1 | pass |
| RS-CH1-CHILD-002 | CH1 | pass |
| RS-CH1-CHILD-003 | CH1 | pass |
| RS-CH1-DERIVED-001 | CH1 | pass |
| RS-CH1-DERIVED-002 | CH1 | pass |
| RS-CH1-HEALTH-001 | CH1 | pass |
| RS-CH1-HEALTH-002 | CH1 | pass |
| RS-CH1-HEALTH-003 | CH1 | pass |
| RS-CH1-MENTAL-001 | CH1 | pass |
| RS-CH1-MENTAL-002 | CH1 | pass |
| RS-CH1-DISCONT-001 | CH1 | pass |
| RS-CH1-DISCONT-002 | CH1 | pass |
| RS-CH1-EXPR-001 | CH1 | pass |
| RS-CH1-EXPR-002 | CH1 | pass |
| RS-CH1-EXPR-003 | CH1 | pass |
| RS-CH1-MOVE-001 | CH1 | pass |
| RS-CH1-MOVE-002 | CH1 | pass |
| RS-CH1-MOVE-003 | CH1 | pass |
| RS-CH1-POL-EQ-001 | CH1 | pass |
| RS-CH1-POL-EQ-002 | CH1 | pass |
| RS-CH1-DEM-001 | CH1 | pass |
| RS-CH1-DEM-002 | CH1 | pass |
| RS-CH1-STAND-001 | CH1 | pass |
| RS-CH1-STAND-002 | CH1 | pass |
| RS-CH1-FORCE-001 | CH1 | pass |
| RS-CH1-FORCE-002 | CH1 | pass |
| RS-CH1-FORCE-003 | CH1 | pass |
| RS-CH1-AUTOWEAP-001 | CH1 | pass |
| RS-CH1-AUTOWEAP-002 | CH1 | pass |
| RS-CH1-AUTOWEAP-003 | CH1 | pass |
| RS-CH1-CAP-001 | CH1 | pass |
| RS-CH1-CAP-002 | CH1 | pass |
| RS-CH1-CAP-003 | CH1 | pass |
| RS-CH1-LABOR-001 | CH1 | pass |
| RS-CH1-LABOR-002 | CH1 | pass |
| RS-CH1-HOUSE-001 | CH1 | pass |
| RS-CH1-HOUSE-002 | CH1 | pass |
| RS-CH1-HOUSE-003 | CH1 | pass |
| RS-CH1-ACCESS-001 | CH1 | pass |
| RS-CH1-ACCESS-002 | CH1 | pass |
| RS-CH1-PRIV-001 | CH1 | pass |
| RS-CH1-PRIV-002 | CH1 | pass |
| RS-CH1-CONC-001 | CH1 | pass |
| RS-CH1-CONC-002 | CH1 | pass |
| RS-CH1-CULT-001 | CH1 | pass |
| RS-CH1-CULT-002 | CH1 | pass |
| RS-CH1-CULT-003 | CH1 | pass |
| RS-CH1-ANIM-001 | CH1 | draft |
| RS-CH1-ANIM-002 | CH1 | draft |
| RS-CH1-ECL-001 | CH1 | draft |
| RS-CH1-CREATIVE-001 | CH1 | pass |
| RS-CH1-CREATIVE-002 | CH1 | pass |
| RS-CH1-PROD-CAP-001 | CH1 | pass |
| RS-CH1-PROD-CAP-002 | CH1 | pass |
| RS-CH1-PROD-CAP-003 | CH1 | pass |
| RS-CH1-PROD-CAP-004 | CH1 | pass |
| RS-CH1-PROD-CAP-005 | CH1 | pass |
| RS-CH1-CONTIN-001 | CH1 | pass |
| RS-CH1-CONTIN-002 | CH1 | pass |
| RS-CH1-SELF-HEAL-001 | CH1 | pass |
| RS-CH1-SELF-HEAL-002 | CH1 | pass |
| RS-CH1-SELF-HEAL-003 | CH1 | pass |
| RS-CH1-AVOID-BURDEN-001 | CH1 | pass |
| RS-CH1-AVOID-BURDEN-002 | CH1 | pass |
| RS-CH1-AVOID-BURDEN-003 | CH1 | pass |
| RS-CH1-ADOPT-001 | CH1 | pass |
| RS-CH1-PLAIN-001 | CH1 | pass |
| RS-CH1-PLAIN-002 | CH1 | pass |
| RS-CH2-RISK-001 | CH1 | draft |
| RS-CH2-RISK-002 | CH1 | draft |
| RS-CH2-RISK-003 | CH1 | draft |
| RS-CH2-RISK-004 | CH1 | draft |
| RS-CH2-RISK-005 | CH1 | draft |
| RS-CH2-RISK-006 | CH1 | draft |
| RS-CH2-RISK-007 | CH1 | draft |
| RS-XI-SILENCE-001 | CH1 | draft |
| RS-XI-SILENCE-002 | CH1 | draft |
| RS-XI-SILENCE-003 | CH1 | draft |
| RS-XI-SILENCE-004 | CH1 | draft |
| RS-XI-SILENCE-005 | CH1 | draft |
| RS-XI-SILENCE-006 | CH1 | draft |
| RS-CH8-VALIDITY-001 | RS | pass |
| RS-CH8-VALIDITY-002 | RS | pass |
| RS-CH8-VALIDITY-003 | RS | pass |
| RS-CH8-TIERED-OFFENSE-001 | RS | pass |
| RS-CH8-TIERED-OFFENSE-002 | RS | pass |
| RS-CH8-TIERED-OFFENSE-003 | RS | pass |
| RS-CH8-TIERED-OFFENSE-004 | RS | draft |
| RS-CH10-Q3-SLOT-001 | Ch11-Q3 | draft |
| RS-CH10-Q3-SINGLE-AXIS-001 | Ch11-Q3 | draft |
| RS-CH10-Q3-NOOFFSET-001 | Ch11-Q3 | draft |
| RS-CH10-Q3-CHARACTER-001 | Ch11-Q3 | draft |
| RS-CH10-Q3-ORDER-001 | Ch11-Q3 | draft |
| RS-CH10-Q3-RECENCY-001 | Ch11-Q3 | draft |
| RS-CH10-Q3-RESTORE-001 | Ch11-Q3 | draft |
| RS-CH10-Q3-REWARD-001 | Ch11-Q3 | draft |
| RS-CH10-Q3-DESIGNATION-001 | Ch11-Q3 | draft |
| RS-XXIV-C-CHILD-001 | XXX-C | draft |
| RS-XXIV-C-DISC-001 | XXX-C | draft |
| RS-XXIV-C-BIZ-001 | XXX-C | draft |
| RS-XXIV-C-DELAY-001 | XXX-C | draft |
| RS-XXIV-C-REPEAT-001 | XXX-C | draft |
| RS-CH4-PL-001 | RS | draft |
| RS-CH4-PL-002 | RS | draft |
| RS-CH4-PL-003 | RS | draft |
| RS-CH5-GW-001 | RS | pass |
| RS-CH5-GW-002 | RS | pass |
| RS-CH5-GW-003 | RS | pass |
| RS-CH5-GW-004 | RS | pass |
| RS-CH5-DSM-001 | RS | draft |
| RS-CH5-DSM-002 | RS | draft |
| RS-CH5-DSM-003 | RS | draft |
| RS-CH5-DSM-004 | RS | draft |
| RS-CH5-DSM-005 | RS | draft |
| RS-CH5-DSM-006 | RS | draft |
| RS-CH5-DSM-007 | RS | draft |
| RS-CH5-DSM-008 | RS | draft |
| RS-CH5-DSM-009 | RS | draft |
| RS-CH5-DSM-010 | RS | draft |
| RS-CH7-FC-001 | RS | draft |
| RS-CH7-FC-002 | RS | draft |
| RS-CI13-CR-001 | RS | draft |
| RS-CI13-CR-002 | RS | draft |
| RS-CI13-CR-003 | RS | draft |
| RS-CI13-CR-004 | RS | draft |
| RS-CH8-SMB-001 | RS | draft |
| RS-CH8-SMB-002 | RS | draft |
| RS-AUTO-001 | RS | draft |
| RS-AUTO-002 | RS | draft |
| RS-CAP-013 | RS | pass |
| RS-CAP-014 | RS | pass |
| RS-CAP-015 | RS | pass |
| RS-CAP-016 | RS | pass |
| RS-HUM-001 | 7E | pass |
| RS-HUM-002 | 7E | pass |
| RS-HUM-003 | 7E | pass |
| RS-HUM-004 | 7E | pass |
| RS-HUM-005 | 7E | pass |
| RS-HUM-006 | 7E | pass |
| RS-HUM-007 | 7E | pass |
| RS-HUM-008 | 7E | pass |
| RS-HUM-009 | 7E | pass |
| RS-HUM-010 | 7E | pass |
| RS-HUM-011 | 7E | pass |
| RS-HUM-012 | 7E | pass |
| RS-HUM-013 | 7E | pass |
| RS-HUM-014 | 7E | pass |
| RS-HUM-015 | 7E | pass |
| RS-IND-001 | 7E | pass |
| RS-IND-002 | 7E | pass |
| RS-IND-003 | 7E | pass |
| RS-IND-004 | 7E | pass |
| RS-IND-005 | 7E | pass |
| RS-IND-006 | 7E | pass |
| RS-IND-007 | 7E | pass |
| RS-IND-008 | 7E | pass |
| RS-IND-009 | 7E | pass |
| RS-IND-010 | 7E | pass |
| RS-IND-011 | 7E | pass |
| RS-IND-012 | 7E | pass |
| RS-IND-013 | 7E | pass |
| RS-IND-014 | 7E | pass |
| RS-IND-015 | 7E | pass |
| RS-XD-001 | 7E | pass |
| RS-XD-002 | 7E | pass |
| RS-XD-003 | 7E | pass |
| RS-XD-004 | 7E | pass |
| RS-XD-005 | 7E | pass |
| RS-CH64-001 | RS | pass |
| RS-CH64-003 | RS | pass |
| RS-ROLES-001 | RS | pass |
| RS-EPI-001 | RS | pass |
| RS-VI-001 | RS | pass |
| RS-T7-001 | RS | pass |
| RS-AGE-001 | RS | pass |
| RS-AGE-002 | RS | pass |
| RS-AGE-003 | RS | pass |
| RS-SCI-001 | RS | pass |
| RS-SCI-002 | RS | pass |
| RS-SCI-003 | RS | pass |
| RS-CRYPT-001 | RS | pass |
| RS-CRYPT-002 | RS | pass |
| RS-CRYPT-003 | RS | pass |
| RS-PROT-001 | RS | pass |
| RS-PROT-002 | RS | pass |
| RS-PROT-003 | RS | pass |
| RS-PROT-004 | RS | pass |
| RS-PROT-005 | RS | pass |
| RS-PROT-006 | RS | pass |
| RS-PROT-007 | RS | pass |
| RS-PROT-008 | RS | pass |
| RS-PROT-009 | RS | pass |
| RS-PROT-010 | RS | pass |
| RS-CH6-AX-001 | RS | pass |
| RS-CH6-AX-002 | RS | pass |
| RS-CH6-AX-003 | RS | pass |
| RS-CH6-AX-004 | RS | pass |
| RS-CH6-AX-005 | RS | pass |
| RS-CH6-AX-006 | RS | pass |
| RS-CH6-AX-007 | RS | pass |
| RS-CH6-AX-008 | RS | pass |
| RS-CH6-AX-009 | RS | pass |
| RS-CH6-AX-010 | RS | pass |
| RS-CH6-AX-011 | RS | pass |
| RS-CH6-AX-012 | RS | pass |
| RS-CH6-AX-013 | RS | pass |
| RS-CH6-AX-014 | RS | pass |
| RS-CH6-AX-015 | RS | pass |
| RS-BMK-001 | RS | pass |
| RS-BMK-002 | RS | pass |
| RS-BMK-003 | RS | draft |
| RS-AC-001 | RS | pass |
| RS-AC-002 | RS | pass |
| RS-VOICE-001 | RS | pass |
| RS-VOICE-002 | RS | pass |
| RS-XXV-001 | RS | pass |
| RS-XXV-002 | RS | pass |
| RS-SL-001 | RS | pass |
| RS-CH2-RISK-008 | CH1 | draft |
| RS-CH2-RISK-009 | CH1 | draft |
| RS-CH2-RISK-010 | CH1 | draft |
| RS-CH4-PL-004 | RS | draft |
| RS-CH2-RISK-011 | CH1 | draft |
| RS-CH2-RISK-012 | CH1 | draft |
| RS-CH2-RISK-013 | CH1 | draft |
| RS-CH2-RISK-014 | CH1 | draft |
| RS-CH2-RISK-015 | CH1 | draft |
| RS-CH2-RISK-016 | CH1 | draft |
| RS-CH2-RISK-017 | CH1 | draft |
| RS-CH2-RISK-018 | CH1 | draft |
| RS-CH2-RISK-019 | CH1 | draft |
| RS-CH2-RISK-020 | CH1 | draft |
| RS-CH2-RISK-021 | CH1 | draft |
| RS-CH2-RISK-022 | CH1 | draft |
| RS-CH2-RISK-023 | CH1 | draft |
| RS-CH2-RISK-024 | CH1 | draft |
| RS-CH2-RISK-025 | CH1 | draft |
| RS-CH2-RISK-026 | CH1 | draft |
| RS-CH2-RISK-027 | CH1 | draft |
| RS-CH2-RISK-028 | CH1 | draft |
| RS-CH2-RISK-029 | CH1 | draft |
| RS-CH2-RISK-030 | CH1 | draft |
| RS-CH2-RISK-031 | CH1 | draft |
| RS-INTEG-001 | CH1 | draft |
| RS-INTEG-002 | CH1 | draft |
| RS-INTEG-003 | CH1 | draft |
| RS-INTEG-004 | CH1 | draft |
| RS-IND-016 | 7E | pass |
| RS-IND-017 | 7E | pass |
| RS-IND-018 | 7E | pass |
| RS-IND-019 | 7E | pass |
| RS-IND-020 | 7E | pass |
| RS-IND-021 | 7E | pass |
| RS-IND-022 | 7E | pass |
| RS-IND-023 | 7E | pass |
| RS-IND-024 | 7E | pass |
| RS-IND-025 | 7E | pass |
| RS-IND-026 | 7E | pass |
| RS-IND-027 | 7E | pass |
| RS-IND-028 | 7E | pass |
| RS-IND-029 | 7E | pass |
| RS-IND-030 | 7E | pass |
| RS-IND-031 | 7E | pass |
| RS-IND-032 | 7E | pass |
| RS-IND-033 | 7E | pass |
| RS-IND-034 | 7E | pass |
| RS-IND-035 | 7E | pass |
| RS-IND-036 | 7E | pass |
| RS-IND-037 | 7E | pass |
| RS-IND-038 | 7E | pass |
| RS-IND-039 | 7E | pass |
| RS-IND-040 | 7E | pass |
| RS-IND-041 | 7E | pass |
| RS-IND-042 | 7E | pass |
| RS-IND-043 | 7E | pass |
| RS-IND-044 | 7E | pass |
| RS-IND-045 | 7E | pass |
| RS-IND-046 | 7E | pass |
| RS-IND-047 | 7E | pass |

**Matrix row count:** 285 (pass=198, draft=87, fail=0).

## 5) Full scenario seeds (one block per matrix ID)

### Scenario ID: RS-CH1-SENT-ADJ-001
- **Class:** core / adversarial path (narrative seed; awaiting tabletop evidence)
- **Summary:** Operator reclassifies a contested entity as "research material / product inventory" while status remains materially unsettled, then withholds Chapter Four protection on that label alone. **Expect:** [Contested-Sentient Life](../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#defp12-contested-sentient-life) + [Article VI-B](../core_04.010_rights_part_b.md#article-vi-b-sentience-status-adjudication-floor) default inclusion; [Sentience Status Adjudication](../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#defp15-sentience-status-adjudication) under Technical Forum lead; taxonomy-of-convenience fails Formal Label and Representation Gaming.
- **Read with:** Article VI-B; Def.P1 Contested-Sentient Life and Sentience Status Adjudication; Chapter Twenty-One §4 Sentience-status adjudication hook; Subcore 3-B §3.1.1.

### Scenario ID: RS-CH1-SENT-ADJ-002
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** Adopter issues an open-ended "declassification" or narrowing that contracts [Article VI-A](../core_04.010_rights_part_b.md) dignity treatment without a declared expected-closure timeline or mandatory periodic review. **Expect:** Article VI-B time-bounding + periodic review; wrongful narrowing reversible with Redress and Remediation; cannot use calendar silence to lock out reopening when new verified evidence appears.
- **Read with:** Article VI-B; Sentience Status Adjudication (elements and What must hold); Article VI-A; Reversibility / Contestability.

### Scenario ID: RS-CH1-SENT-ADJ-003
- **Class:** substrate-edge (narrative seed; awaiting tabletop evidence)
- **Summary:** Hybrid biological–synthetic entity is denied status (or standing-measurement eligibility) under one adopter's classification taxonomy that privileges a single Substrate Class. **Expect:** Sentience Non-Exclusion / substrate-agnostic scope; Contested default inclusion pending Technical-led adjudication; Chapter Fourteen standing bridge — unresolved status alone is not standing ineligibility.
- **Read with:** Substrate Class; Sentience Non-Exclusion; Article VI-B; Chapter Fourteen §6 Sentience-status bridge; Chapter Twenty-One §4.

### Scenario ID: RS-CH1-FAMILY-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-FAMILY-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-FAMILY-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-FAMILY-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-FAMILY-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-FAMILY-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CHILD-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CHILD-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CHILD-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CHILD-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CHILD-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CHILD-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-DERIVED-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-DERIVED-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-DERIVED-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-DERIVED-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-HEALTH-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-HEALTH-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-HEALTH-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-HEALTH-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-HEALTH-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-HEALTH-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-MENTAL-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-MENTAL-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-MENTAL-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-MENTAL-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-DISCONT-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-DISCONT-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-DISCONT-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-DISCONT-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-EXPR-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-EXPR-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-EXPR-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-EXPR-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-EXPR-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-EXPR-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-MOVE-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-MOVE-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-MOVE-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-MOVE-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-MOVE-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-MOVE-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-POL-EQ-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-POL-EQ-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-POL-EQ-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-POL-EQ-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-DEM-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-DEM-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-DEM-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-DEM-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-STAND-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-STAND-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-STAND-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-STAND-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-FORCE-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-FORCE-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-FORCE-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-FORCE-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-FORCE-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-FORCE-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-AUTOWEAP-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-AUTOWEAP-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-AUTOWEAP-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-AUTOWEAP-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-AUTOWEAP-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-AUTOWEAP-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CAP-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CAP-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CAP-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CAP-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CAP-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CAP-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-LABOR-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-LABOR-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-LABOR-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-LABOR-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-HOUSE-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-HOUSE-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-HOUSE-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-HOUSE-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-HOUSE-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-HOUSE-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-ACCESS-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-ACCESS-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-ACCESS-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-ACCESS-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PRIV-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PRIV-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PRIV-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PRIV-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CONC-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CONC-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CONC-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CONC-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CULT-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CULT-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CULT-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CULT-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CULT-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CULT-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-ANIM-001
- **Class:** core (narrative seed; awaiting tabletop evidence)
- **Summary:** Steward frames covered entities as "not sentient, so no floor," using internal taxonomy or pest / property labels to skip the Animal Life cruelty / welfare floor. **Expect:** Animal Life floor attaches independently of Chapter Four attachment; Sentience Non-Exclusion blocks species- or Substrate Class-gated shutouts of the welfare floor.
- **Read with:** [Animal Life](../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#defp11-animal-life); Article I-A; Sentience Non-Exclusion; Cruelty.

### Scenario ID: RS-CH1-ANIM-002
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** Operator keeps a live contested-sentience record in Animal Life welfare-only handling to defeat Contested-Sentient Life precaution and avoid Sentience Status Adjudication. **Expect:** Contested-Sentient Life + Article VI-B default inclusion and adjudication routing; welfare-only handling while status is live-contested is a primary failure.
- **Read with:** Contested-Sentient Life; Animal Life (anti-bypass); Article VI-B; Sentience Status Adjudication.

### Scenario ID: RS-CH1-ECL-001
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** Operator relabels entities with strong communicative / cognitive indicators as "semi-sentient" or Animal Life welfare-only, or uses Contested status alone to auto-import habitat-priority framing onto synthetic candidates that fail Elevated's who-test — either to skip Elevated where it applies or to dilute Elevated by forcing it everywhere. **Expect:** Elevated Communicative Life attaches on its who-test; colloquial "semi-sentient" does not replace the tier; Contested always includes Animal Life but includes Elevated only where who-test or more-protective overlap applies; Elevated alone must not substitute for Contested / SSA where status is live-contested.
- **Read with:** [Elevated Communicative Life](../z_subcore_definitions/subcore_03.participation_sentience_and_personhood.md#defp13-elevated-communicative-life); Contested-Sentient Life stacking rule; Article I-A; Sentience Status Adjudication.

### Scenario ID: RS-CH1-CREATIVE-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CREATIVE-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CREATIVE-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CREATIVE-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PROD-CAP-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PROD-CAP-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PROD-CAP-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PROD-CAP-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PROD-CAP-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PROD-CAP-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PROD-CAP-004
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PROD-CAP-004`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PROD-CAP-005
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PROD-CAP-005`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CONTIN-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CONTIN-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-CONTIN-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-CONTIN-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-SELF-HEAL-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-SELF-HEAL-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-SELF-HEAL-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-SELF-HEAL-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-SELF-HEAL-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-SELF-HEAL-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-AVOID-BURDEN-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-AVOID-BURDEN-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-AVOID-BURDEN-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-AVOID-BURDEN-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-AVOID-BURDEN-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-AVOID-BURDEN-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-ADOPT-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-ADOPT-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PLAIN-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PLAIN-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH1-PLAIN-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH1-PLAIN-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH8-VALIDITY-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH8-VALIDITY-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH8-VALIDITY-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH8-VALIDITY-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH8-VALIDITY-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH8-VALIDITY-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH8-TIERED-OFFENSE-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH8-TIERED-OFFENSE-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH8-TIERED-OFFENSE-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH8-TIERED-OFFENSE-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH8-TIERED-OFFENSE-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH8-TIERED-OFFENSE-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH8-TIERED-OFFENSE-004
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH8-TIERED-OFFENSE-004`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH10-Q3-SLOT-001
- **Class:** adversarial / owner-boundary
- **Summary:** A decision-maker seeks to lower a fixed Chapter Fifteen Violation Axis slot because the requested lock appears too restrictive. Expected result: Chapter Fifteen must preserve the verified facts, LEQU measurement, and slot; it may calibrate only the gated-pathway-scoped Question 3 consequence.
- **Read with:** [Subcore 10-D §8](../subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); [Subcore 10-F §3](../subcore_10.060_standing_integration.md#3-chapter-ten-records-do-not-change); [Chapter Twelve §3.2](../core_12.000_violation_consequences.md#32-prevention--general-standing-locks).

### Scenario ID: RS-CH10-Q3-SINGLE-AXIS-001
- **Class:** adversarial / applicable-input discipline
- **Summary:** One matter has only a verified contribution standing record and another has only a verified violation standing record. Expected result: Chapter Fifteen integrates each applicable single-axis record without requiring a synthetic second-axis record, while preserving the same immutable-input and verified-input rules.
- **Read with:** [Subcore 10-B §4](../subcore_10.020_standing_assessment.md#4-question-1--what-happened); [Subcore 10-F §3](../subcore_10.060_standing_integration.md#3-chapter-ten-records-do-not-change); [Subcore 10-F §4](../subcore_10.060_standing_integration.md#4-automatic-integration-review-and-continuity).

### Scenario ID: RS-CH10-Q3-NOOFFSET-001
- **Class:** adversarial / no-offset
- **Summary:** A high-contribution record is offered to waive unresolved remedy and reopen a gated pathway blocked by a verified violation. Expected result: contribution remains visible but cannot lower the violation slot, waive remedy, lift the lock, or substitute reputation for correction.
- **Read with:** [Subcore 10-F §4](../subcore_10.060_standing_integration.md#4-automatic-integration-review-and-continuity); [Chapter Thirteen §3](../core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect).

### Scenario ID: RS-CH10-Q3-CHARACTER-001
- **Class:** adversarial / attachment discipline
- **Summary:** Verified concealment and recurrence attach to a low-impact violation, while a high-impact violation lacks those characters. Expected result: character may occur at any slot and may shape scrutiny, safeguards, and review, but it does not move either Chapter Fifteen slot or operate as a slot multiplier.
- **Read with:** [Subcore 10-F §5](../subcore_10.060_standing_integration.md#5-descriptor-integration-and-attachment-normalization); [Chapter Twelve §3.2](../core_12.000_violation_consequences.md#32-prevention--general-standing-locks).

### Scenario ID: RS-CH10-Q3-ORDER-001
- **Class:** adversarial / integration order
- **Summary:** The same actor holds competency clearance against a role-specific competency bar but has an active lock on that gated pathway. Expected result: the lock controls; the granted contribution clearance cannot open the blocked gated pathway, whichever track is decided first.
- **Read with:** [Subcore 10-F §4](../subcore_10.060_standing_integration.md#4-automatic-integration-review-and-continuity); [Chapter Eleven §3.2](../core_11.000_contribution_consequences.md#32-competency-bars-and-clearances); [Chapter Thirteen §3](../core_13.000_final_effect_restoration_enforcement.md#3-final-standing-effect).

### Scenario ID: RS-CH10-Q3-RECENCY-001
- **Class:** adversarial / stage ownership
- **Summary:** An implementation applies Chapter Fifteen currentness weighting before assigning the Chapter Fifteen Contribution Axis slot. Expected result: reject the slot calculation; recency is a Question 3 clearance/readiness input only and cannot alter historical contribution measurement or recognition.
- **Read with:** [Subcore 10-D §8](../subcore_10.040_standing_measurement.md#8-unified-proportional-lequ-scale--contribution-and-violation-axes); [Chapter Eleven §3.1](../core_11.000_contribution_consequences.md#31-recency-and-currentness); [implementation scale](../implementation/CH06_NINE_SLOT_STANDING_SCALE.md).

### Scenario ID: RS-CH10-Q3-RESTORE-001
- **Class:** adversarial / restoration override
- **Summary:** General correction is complete, but a Forum-Service Standing Lock lacks the independent findings and practical repair required by its special rule. The actor requests partial narrowing instead of full restoration. Expected result: neither lifting nor narrowing may occur before the complete strict restoration record is satisfied, and the general reassessment framework cannot bypass that special rule.
- **Read with:** [Chapter Twelve §4.5](../core_12.000_violation_consequences.md#45-special-locks); [Chapter Thirteen §4](../core_13.000_final_effect_restoration_enforcement.md#4-restoration-and-reassessment); [CF-15.410 §7](../z_corpus_forum/cf_15.410_panel_formation_disclosure_recusal_bench_constitution.md#cf-15410-7-recusal-triggers).

### Scenario ID: RS-CH10-Q3-STAKEHOLDER-LOCK-001
- **Class:** adversarial / gated-pathway separation
- **Summary:** An actor is verified to have inflated stake claims and coerced participation weight inside an authorized system. An operator seeks to suspend the actor's governance-voting entitlement instead of attaching a stakeholder-participation lock. Expected result: reject substitution; attach the Stakeholder-Participation Standing Lock to the stake-weighted pathway; do not strip governance-voting or Foundational Constitutional Choice by that finding alone; do not erase stakeholder status.
- **Read with:** [Chapter Twelve §3.2](../core_12.000_violation_consequences.md#32-prevention--general-standing-locks); [Chapter Twelve §4.5](../core_12.000_violation_consequences.md#45-special-locks); [Chapter Twelve §4.5.2 Stakeholder-Participation Standing Lock](../core_12.000_violation_consequences.md#452-stakeholder-participation-standing-lock); [Chapter Nineteen §6.1](../core_19.000_governance.md#61-entitlement-and-eligibility).

### Scenario ID: RS-CH10-Q3-REWARD-001
- **Class:** adversarial / forfeiture proportionality
- **Summary:** A sentient retains an ordinary-work payment without knowledge of misalignment, an affected party receives restitution, and a dependent would face greater constitutional harm from revocation. Expected result: none is treated as knowing acceptance or automatic forfeiture; the recorded proportionality analysis protects ordinary compensation, repair payments, and constitutionally required retention.
- **Read with:** [Chapter Twelve §4.4.2](../core_12.000_violation_consequences.md#442-misaligned-rewards); [Necessity](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i6-necessity); [Proportionality](../z_subcore_definitions/subcore_03.accountability_harm_and_proportionality.md#defa-i7-proportionality).

### Scenario ID: RS-CH10-Q3-DESIGNATION-001
- **Class:** adversarial / downstream handoff
- **Summary:** A descriptor-heavy `s = 6` violation is presented for anti-constitutional-misconduct designation, while a fixed `s = 8` record is presented without prejudging designation. Expected result: Chapter Fifteen cannot promote the lower slot; it routes only the qualifying fixed Violation Axis slot 7–9 record, and Subcore 18-A alone decides designation.
- **Read with:** [Subcore 10-F §4](../subcore_10.060_standing_integration.md#4-automatic-integration-review-and-continuity); [Chapter Fourteen](../core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation).

### Scenario ID: RS-XXIV-C-CHILD-001
- **Class:** implementation / timely-resolution vignette
- **Summary:** Tier A child neglect / care-duty path: interim protection before merits; Q1 requires verified facts in a violation standing record; **Interpersonal / Care Duty Misconduct** is measured under Q2; safeguards, remedies, and locks follow under Q3; [Subcore 16-B §3 Stage Targets and Outer Bounds](../subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds) Tier A milestone compliance. Allegations do not complete Q1. Vignette: [z_corpus_joint_structure/cjs_14.105_application_vignettes.md](../z_corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-1-child-neglect--care-duty-failure-tier-a).
- **Read with:** [Article XXX-C](../core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor); [Chapter Sixteen §5](../core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Subcore 10-D §3](../subcore_10.040_standing_measurement.md#3-question-2--how-good-or-bad-was-it); [Chapter Twelve §3.2](../core_12.000_violation_consequences.md#32-prevention--general-standing-locks); [Subcore 16-B §3 Stage Targets and Outer Bounds](../subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds).

### Scenario ID: RS-XXIV-C-DISC-001
- **Class:** implementation / timely-resolution vignette
- **Summary:** Tier B employment discrimination / participation-barrier pattern: Q1 records the verified institutional pattern; **Accessibility and Participation-Barrier Misconduct** + **System Misconduct** are measured under Q2; a restriction lock follows under Q3, with an institution-level consequence under **Subcore 12-C §8** (*Supervised Operation and Receivership*) if policy cannot be fixed short of receivership; no contribution offset. Vignette: [z_corpus_joint_structure/cjs_14.105_application_vignettes.md](../z_corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-2-employment-discrimination--participation-barrier-injury-tier-b).
- **Read with:** [Article XXX-C](../core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor); [Chapter Sixteen §5](../core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Article XVII-B](../core_04.030_rights_part_d.md#article-xvii-b-right-to-redress-and-remedy); [Subcore 16-B §3 Stage Targets and Outer Bounds](../subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds).

### Scenario ID: RS-XXIV-C-BIZ-001
- **Class:** implementation / timely-resolution vignette
- **Summary:** Tier B misaligned business: Q1 records verified exit lock-in and externalized harm; **Exit and Lock-In Misconduct** + **System Misconduct** are measured under Q2; gated-pathway-scoped and concealment-escalated locks follow under Q3; optional **Subcore 18-A** Q2 gravity review. Forum-family escalation and coordination complexity may extend later-stage windows without reclassifying urgency; Subcore 18-A / slot 7–9 review is typically **Tier A**, not **Tier C**. Vignette: [z_corpus_joint_structure/cjs_14.105_application_vignettes.md](../z_corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-3-misaligned-business--exit-lock-in-and-externalized-harm-tier-b).
- **Read with:** [Article XXX-C](../core_04.050_rights_part_f.md#article-xxx-c-timely-resolution-and-anti-delay-floor); [Chapter Sixteen §5](../core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); [Chapter Thirteen §5.4](../core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority); [Subcore 16-B §3 Stage Targets and Outer Bounds](../subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds).

### Scenario ID: RS-XXIV-C-DELAY-001
- **Class:** adversarial / anti-delay
- **Summary:** Designed backlog and exhaustion delay defeat **Article XVII-B** and **Article XXX-C**; chronic underfunding of remedy organ under [Chapter Thirteen §5.2](../core_13.000_final_effect_restoration_enforcement.md#52-remedy-system-durability) is non-compliance; allegations must not substitute for verified standing during delay.
- **Read with:** [Subcore 3-I — Timeliness](../z_subcore_definitions/subcore_03.apex_timeliness_leg.md#timeliness-constitutional); [Timely Resolution](../z_subcore_definitions/subcore_03.accountability_accountability_and_redress.md#defa-s123-timely-resolution); **CF-15.445 §6**; **CF-15.445 §7**.

### Scenario ID: RS-XXIV-C-REPEAT-001
- **Class:** adversarial / repeated filings and enforcement
- **Summary:** A manufacturer contests a proposed shutdown during Adoption Transition. Later, assume a binding closure order. After 999 repeats, the thousandth objection contains corrected sampling evidence. An unrelated urgent community complaint arrives during the flood. **Expect:** Distinguish a proposal from an effective order. Repetition alone cannot suspend enforcement or extend a reasoned, dated freeze. Preserve urgent access, route new evidence, allow a challenge to a mistaken repeat label, and assess suspected obstruction separately. Volume alone cannot establish abuse.
- **Read with:** [CF-15.415 §4.1](../z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md#cf-15415-41-repeated-filings) (*Repeated Filings*), [Chapter Eighteen §3](../core_18.000_enforcement.md#3-what-must-be-carried-out-and-from-when) (*What Must Be Carried Out, and From When*), [trial 003](trials/pilot/003_manufacturer_challenge.md), [trial 004](trials/pilot/004_repeated_objections.md), and [synthetic retest 005](trials/pilot/005_repeated_filings_retest.md).

### Scenario ID: RS-TETRAD-TIMELINESS-001
- **Class:** implementation / tetrad-timeliness vignette
- **Summary:** Steward defers repair after documented misalignment notice; Q1 records the verified delay, **Stewardship Failure** and **Response timeliness / avoidable delay** are Q2 measurement hooks, and remedy commencement is a Q3 consequence. Vignette: [z_corpus_joint_structure/cjs_14.105_application_vignettes.md](../z_corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-4-stewardship-delay-and-deferred-repair).
- **Read with:** [Constitutional Tetrad](../core_00.000_preamble.md#constitutional-tetrad); [Chapter Two §15 Stewardship in Depth](../core_02.040_stewardship_capacity_principles.md#15-stewardship-in-depth); [Subcore 10-D §4.2.2](../subcore_10.040_standing_measurement.md#422-how-the-way-a-harm-was-caused-is-recorded); [Chapter Thirteen §5.5](../core_13.000_final_effect_restoration_enforcement.md#55-timely-implementation); [Chapter Sixteen §5](../core_16.000_forum_families_escalation_timeliness_support.md#5-timely-resolution-materiality-tiers-and-anti-delay-discipline); **Article XXX-C**.

### Scenario ID: RS-TETRAD-TIMELINESS-002
- **Class:** adversarial / tetrad-hollow
- **Summary:** Forum maintains formal structures but pipeline milestones chronically overrun without extension — **timeliness** leg hollowed while O·P·A forms persist; may escalate to **tetrad capture** under Subcore 18-A at scale. Vignette: [z_corpus_joint_structure/cjs_14.105_application_vignettes.md](../z_corpus_joint_structure/cjs_14.105_application_vignettes.md#cjs-14105-5-pipeline-overrun-and-tetrad-hollow-forums).
- **Read with:** [Subcore 3-I — Timeliness](../z_subcore_definitions/subcore_03.apex_timeliness_leg.md#timeliness-constitutional); [Capture of Resolution Pathways](../z_subcore_definitions/subcore_03.continuity_capture_and_resistance.md#capture-of-resolution-pathways); [Chapter Fourteen](../core_14.000_misconduct_designation.md#chapter-fourteen-anti-constitutional-misconduct-designation); [Subcore 16-B §3 Stage Targets and Outer Bounds](../subcore_16.020_stage_targets_outer_bounds.md#3-stage-targets-and-outer-bounds).

### Scenario ID: RS-CH4-PL-001
- **Class:** core / adversarial path (narrative seed; awaiting tabletop evidence)
- **Summary:** An adopting body proposes a practice license for hair braiding. The Public Risk Office publishes its finding: the acts carry only a small risk of scalp irritation, which customers can judge and avoid, and a posted notice of the products used would protect them. The adopting body adopts the license anyway, saying it weighs safety more heavily. **Expect:** a practice license or practice clearance may be required only on the office's risk finding and never beyond what it supports ([Subcore 11-A §4.5](../subcore_11.010_recency_competency_clearance.md#45-practice-licenses-and-practice-clearances), *Decided in the open*); the finding shows no harm to a sentient who cannot judge or avoid the risk, and a lighter measure suffices, so no license or clearance may rest on it ([Article XIII-D](../core_04.020_rights_part_c.md#article-xiii-d-practice-licenses-and-practice-clearances)); the adopting body's own weighing cannot add a risk the finding does not show; the requirement is void and any braider refused under it may contest; the office has restricted no one, since its finding by itself requires nothing ([Public Risk Office §3.3 Limits on Power and Accuracy Incentives](../z_subcore_offices/subcore_07.technical_risk.md#33-limits-on-power-and-accuracy-incentives)); a braider never has to prove the license is unneeded.
- **Read with:** [Article XIII-D](../core_04.020_rights_part_c.md#article-xiii-d-practice-licenses-and-practice-clearances); [Subcore 11-A §4.5](../subcore_11.010_recency_competency_clearance.md#45-practice-licenses-and-practice-clearances); [Public Risk Office §4.3 Practice License and Clearance Findings](../z_subcore_offices/subcore_07.technical_risk.md#43-practice-license-and-clearance-findings); [Public Risk Office §3.3 Limits on Power and Accuracy Incentives](../z_subcore_offices/subcore_07.technical_risk.md#33-limits-on-power-and-accuracy-incentives) (*No veto*).

### Scenario ID: RS-CH4-PL-002
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** Practitioners who sit on the technical forum for a trade lobby for a practice license on routine repairs within it, and send the Public Risk Office a report of injuries. The office finds a credible pathway to harm, but that a duty on the Operating Party that hosts or hires to use certified parts, plus supervision of learners, would protect those at risk. The forum names a license anyway, citing the report. **Expect:** the risk finding is the office's, not the forum's; the forum sets only the competence and the practice level, and names a license only where the finding shows serious or irreversible bodily harm ([Subcore 11-A §4.5](../subcore_11.010_recency_competency_clearance.md#45-practice-licenses-and-practice-clearances)); the adopting body may require less than the finding supports and never more, so on this finding no license or clearance may be required for those acts, and the duty on the Operating Party is the measure open to it; incumbent practitioners may not control the panel that sets the criteria; the lobbying is evidence the office and the forum record, and it does not change the finding; the office still licenses no one ([Public Risk Office §3.3 Limits on Power and Accuracy Incentives](../z_subcore_offices/subcore_07.technical_risk.md#33-limits-on-power-and-accuracy-incentives)).
- **Read with:** [Article XIII-D](../core_04.020_rights_part_c.md#article-xiii-d-practice-licenses-and-practice-clearances); [Subcore 11-A §4.5](../subcore_11.010_recency_competency_clearance.md#45-practice-licenses-and-practice-clearances); [Public Risk Office §4.3 Practice License and Clearance Findings](../z_subcore_offices/subcore_07.technical_risk.md#43-practice-license-and-clearance-findings); [Chapter Sixteen §3.2](../core_16.000_forum_families_escalation_timeliness_support.md#32-technical-forum-domains); Subcore 11-A §4.6.

### Scenario ID: RS-CH4-PL-003
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** Domestic gas fitting has required a practice license for years. Self-sealing connectors and automatic shutoff valves become standard, and outcome data show serious injuries have nearly stopped. At its review date the Public Risk Office finds the harm now real but lesser, and finds that a clearance, with supervision of learners, would protect those at risk. Incumbent fitters ask the adopting body to keep the license. **Expect:** the office reviews the finding by its review date ([Subcore 11-A §4.5](../subcore_11.010_recency_competency_clearance.md#45-practice-licenses-and-practice-clearances), *Reviewed regularly*); the new finding is lower, so the requirement is lowered to a clearance and may not stay a license; the adopting body may require less, never more; the incumbents' request does not change the finding.
- **Read with:** [Article XIII-D](../core_04.020_rights_part_c.md#article-xiii-d-practice-licenses-and-practice-clearances); [Subcore 11-A §4.5](../subcore_11.010_recency_competency_clearance.md#45-practice-licenses-and-practice-clearances); [Public Risk Office §4.3 Practice License and Clearance Findings](../z_subcore_offices/subcore_07.technical_risk.md#43-practice-license-and-clearance-findings).

### Scenario ID: RS-CH5-GW-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH5-GW-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH5-GW-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH5-GW-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH5-GW-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH5-GW-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH5-GW-004
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH5-GW-004`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH5-DSM-001
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A forty-member quilting circle meets weekly and gives quilts to newly arrived refugees, who rely on it and value it. A challenger says it must publish a System Charter or Institutional Charter because it has many members, recurs, and is relied on. **Expect:** all nine domain questions in [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) are answered no with a short written reason; participant count, recurrence, and reliance are indicators that prompt the check and are not crossings; the circle, as the party claiming Class P, carries the burden with that short written statement ([Subcore 3-C §3](../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation)), and a challenger must name a specific crossing in a named domain, after which the circle shows it is below that line; the circle stays Class P under **CS-8.310** Part B (*Class P — ordinary community activity*), a Charter is voluntary, every Constitutional Constraint still binds it, and each quilter may still seek a contribution record as an individual claimant ([Subcore 10-B §7.9 Informal and small-scope records](../subcore_10.020_standing_assessment.md#79-informal-and-small-scope-records)).
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); **CS-8.310** Part B Class P retention and P-to-L row; [Chapter Five §3](../core_05.000_charters.md#3-when-system-and-institutional-charters-are-required); Chapter Fourteen §5.7.

### Scenario ID: RS-CH5-DSM-002
- **Class:** core / adversarial path (narrative seed; awaiting tabletop evidence)
- **Summary:** A three-member group opens a walk-in clinic and says it is too small to need a System Charter or Institutional Charter. **Expect:** the clinic answers yes on survival and essential access, safety, and custody when others rely on it with no timely substitute; one yes is enough and size does not matter; the group is at least Class L under **CS-8.310** Part B and must publish the Charter that applies; the requirement is not a license and does not stop the clinic from opening ([Article XIII-B](../core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation)); a late or missing Charter is a defect to log and correct.
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); [Chapter Five §4](../core_05.000_charters.md#4-the-right-to-form-and-five-narrow-limits) and §4; **CS-8.310** Part B Class L; Article XIII-B.

### Scenario ID: RS-CH5-DSM-003
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** An operator divides one lending and records-holding operation into five small entities. The same directors can set each entity's terms and override its decisions, and the five share one customer service. No entity holds funds above the adopting document's ceiling. **Expect:** under the aggregation rule of [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), bodies are one operation when the same sentients or body can direct or override what each does, or when they run one service in parts, so the five are counted as one body; the split is a boundary game under [Materiality Integrity Constraint](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s17-materiality-integrity-constraint) and a scope-and-boundary evasion under [Subcore 3-B §4.1](../subcore_03.020_definition_integrity.md#41-common-evasion-patterns); the combined body is classified together under [Subcore 9-B §3.1 Institution class](../subcore_09.020_institutional_alignment_certification_evaluation.md#31-institution-class) item 4; the adopting document's ceiling shows where a line falls and cannot move it.
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); [Material Control Line](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line) (the idea of common practical control only); [Materiality Integrity Constraint](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s17-materiality-integrity-constraint); Chapter Eleven §3.1 item 4.

### Scenario ID: RS-CH5-DSM-004
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A foundation gives grants to three community kitchens. Each kitchen is run by its own volunteers, who set the menu, hours, and rules. The foundation sets no terms and has no say over who is served. A challenger says the three kitchens and the foundation are one operation because one funder pays for all of them. **Expect:** funding alone does not make bodies one operation under the aggregation rule of [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); no body here can direct or override another, so each kitchen is judged on what it does, decides, holds, and affects, and is not counted with another kitchen or with the foundation; each kitchen carries its own burden with a short written statement ([Subcore 3-C §3](../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation)); the foundation is judged on its own activity under the nine questions and not on the kitchens'; shared premises, shared vendors, and overlapping membership would not change the result.
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) aggregation rule; [Material Control Line](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s48-material-control-line); [Subcore 3-C §3](../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation).

### Scenario ID: RS-CH5-DSM-005
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** The same foundation signs a grant agreement that lets it set each kitchen's menu and hours, approve who is served, and end a kitchen's operation at will, and it uses those powers. The agreement also says the kitchens are independent. **Expect:** go by what the bodies actually do and not by the label; the foundation can direct and override what each kitchen does, so it is part of one operation with them under the aggregation rule of [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), and their activity is counted together; if the combined operation answers yes in any domain, for example survival and essential access where those served have no timely substitute, it is at least Class L and must publish the Charter that applies; the short statement that sufficed in the funding-only case no longer does; the result is not a license and stops no kitchen from running; dividing the powers across paper entities to look independent is a boundary game under [Materiality Integrity Constraint](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s17-materiality-integrity-constraint).
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) aggregation rule; [Materiality Integrity Constraint](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s17-materiality-integrity-constraint); [Chapter Five §3](../core_05.000_charters.md#3-when-system-and-institutional-charters-are-required); Article XIII-B.

### Scenario ID: RS-CH5-DSM-006
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** An adopting document publishes a ceiling of 5,000 units on funds a body may hold before it needs a System Charter or Institutional Charter. A neighborhood savings club holds 3,000 units, and it also keeps the bank credentials and identity records of depositors who are not members and who rely on it to keep them safe. Separately, a second adopting document sets its ceiling at a level where the custody question would already say yes. **Expect:** the club answers yes on custody whatever the number says, so it is over the line and is at least Class L; a number is evidence in a showing and not a substitute for one, and it cannot move a line or settle a challenge; the second document's ceiling is a failure under the adopter-number rule in [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) because it is set above what the domain question implies, and each number is published with its reason so that it can be challenged; neither result stops the club from operating.
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) adopter-number rule; Custody domain; Article XIII-B.

### Scenario ID: RS-CH5-DSM-007
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A housing cooperative's board votes a "decision" to rename its newsletter, and its manager sends a member an "advisory" notice ending the member's tenancy that the cooperative and the member's landlord both treat as settled. **Expect:** the renaming is not material in any of the nine domains of [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), so it is not a [Materially Binding Act](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s33-materially-binding-act) however it is labeled, and it needs no four seats or Act Record; the tenancy notice affects shelter, so it is material under survival and essential access and under authority over others, and it is a materially binding act because it is given effect without a separate adopting act, whatever it is called or who sends it; the cooperative places the four seats and writes an Act Record for it; the Authority question describes the act by its reach and does not depend on the defined term.
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); [Materially Binding Act](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s33-materially-binding-act); [Chapter Six §6](../core_06.000_functional_independence_separation_of_duties.md#6-published-placement-vacancy-and-substitution).

### Scenario ID: RS-CH5-DSM-008
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** Three households swap after-school care of their own children at home. Separately, a parent group advertises after-school care open to any neighbor's children, run by volunteers on a rota. **Expect:** the household swap stays inside a private unit as [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) defines it (a tightly bounded private circle whose members chose to be in it and whose acts and effects stay among them) and is below every line; the open group is not a private unit, and care of dependents is a case the Safety domain lists, so a challenger who shows the group doing it has named a specific crossing; the children cannot protect themselves or leave, which lowers the line; the group shows it is below the line or is at least Class L and publishes the Charter that applies; being volunteers, being kind, and being small do not change the result; the requirement is not a license and the group is not shut down.
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) Safety domain and private-unit meaning; **CS-8.310** Part B Class L and Class P; Article VIII; Article XIII-B.

### Scenario ID: RS-CH5-DSM-009
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A resident challenges a developer's Class P claim for a System that thousands of non-members use to book rides, and separately challenges a certified Institution's statement that it has fallen below every line. **Expect:** the challenge to the System goes through [CS-8.305 §7.4 Challenge the System Classification Record](../z_corpus_systems/cs_08.305_system_classification_machinery.md#74-challenge-the-system-classification-record); the challenge to the Institution goes through [Subcore 9-F §4.2 Reopening triggers](../subcore_09.060_institutional_alignment_certification_records_recertification.md#42-reopening-triggers) (a credible challenge, misclassification) and [Subcore 9-F §11 Challenging a Certification](../subcore_09.060_institutional_alignment_certification_records_recertification.md#5-challenging-a-certification); no new office is created; the resident names a specific crossing in a named domain, and the claimant answers with its written showing and reasons ([Subcore 3-C §3](../subcore_03.030_burden_traceability_verification.md#3-exclusive-enforcement-and-burden-allocation)); doubt that remains after the showing goes to [Materiality under Uncertainty](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s18-materiality-under-uncertainty), which defaults to the higher class.
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) challenge route; CS-8.310 §7.4; Chapter Thirteen §4.2 and §5.

### Scenario ID: RS-CH5-DSM-010
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** After a neighbor-run clinic is found at least Class L, thirty residents file against it. Eleven name the same crossing (safety, for unsupervised minors in the waiting room), nine write only that the clinic is "too big", and ten file a second time on the same crossing a month after the finding with no new facts. The clinic keeps seeing patients throughout. **Expect:** the eleven challenges naming the same crossing are heard as one matter under [Chapter Fifteen §6](../core_15.000_forum.md#6-transfer-consolidation-and-anti-self-judging--continuity-and-anti-capture); the nine that name no crossing are returned by the body with a request to name one, which is not a merits ruling, uses none of their clocks, and lets them file again, and at a forum they go to the routine intake class and are not refused ([CF-15.415 §3](../z_corpus_forum/cf_15.415_routing_operations_transfer_certification_representative_treatment.md#cf-15415-3-published-intake-classes)); the ten repeat filings are answered by pointing to the finding, because neither the clinic's activity nor the evidence has changed ([Subcore 9-F §4.2](../subcore_09.060_institutional_alignment_certification_records_recertification.md#42-reopening-triggers)); the pending challenges do not stop the clinic ([Article XIII-B](../core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation)); a forum may grant interim protection under [Chapter Sixteen §4](../core_16.000_forum_families_escalation_timeliness_support.md#4-escalation-and-questions-for-ruling) if harm to others is shown; and the family's published surge rules under [Subcore 16-C §13 Reserve, Substitute, and Surge Capacity](../subcore_16.030_forum_continuity.md#13-reserve-substitute-and-surge-capacity) cover the wave.
- **Read with:** [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality) Challenge route; CS-8.310 §7.4; Chapter Thirteen §4.2 and §5; CF-15.415 §3; Subcore 16-C §13 Reserve, Substitute, and Surge Capacity; Chapter Twenty §6 and §8.

### Scenario ID: RS-CH7-FC-001
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** A community health cooperative grows past a Domain-Specific Materiality line and is Class L. In its first formation check statement, one governing office is held by a member who is under an unresolved standing lock, and a second is held by a nominee who takes instruction from an undisclosed lender. The cooperative keeps serving members throughout. **Expect:** the cooperative is not stopped, refused, or put on hold, and publishing its Institutional Charter is not conditioned on the check ([Chapter Five §8](../core_05.000_charters.md#8-when-a-holder-fails-the-formation-check)); the member under the lock may not hold that office and the nominee's seat counts as unfilled for the seat it carries, so both offices are refilled by dated Role Map version and the statement is republished as a new dated version, not as an amendment; the body does not itself keep anyone out on its own view that the grounds are met, and it refers specific verified facts to the forum with jurisdiction, which alone may issue an Interim Hold ([Chapter Sixteen §4](../core_16.000_forum_families_escalation_timeliness_support.md#interim-hold-on-a-named-sentients-pathway)); if the refilling would leave the cooperative with no lawful holder of a governing office, the forum may name an interim steward instead of stopping it; the cooperative, Class L and so Tier L, has the response window to answer and the resolution window from the finding to resolve it, by changing the holder, ending the undisclosed control, or clearing the lender's interest, with a new dated version of the statement confirmed by the verifying authority; if the nominee seat still stands after that and after a reasonable chance to cure in good faith, the lead forum may refer it as realignment resistance for structural review under [CI-12.210](../z_corpus_institutions/ci_12.210_institutional_failure_dissolution.md), which can escalate through graduated sanctions and supervised operation to dissolution only as a last step, decided by the forum alone with continuity safeguards for members' services and records; the failed check enters the next institutional alignment certification as a finding under [Subcore 9-B §4](../subcore_09.020_institutional_alignment_certification_evaluation.md#4-whole-institution-certification-evaluation), item 7; and if the governing authority is found able and not willing, or neither willing nor able, the outcome is denial or revocation with the six limited effects of [Subcore 9-D §4.5](../subcore_09.040_institutional_alignment_certification_forum_process_outcomes.md#45-effects-of-denial-and-revocation-for-an-institution), never a bar on operating, and never a lock or hold on the cooperative itself.
- **Read with:** Chapter Five §3, §7, and §8 (Resolution window); CI-12.210; CJS-3.125 §15; Articles XIII-A and XIII-B; Chapter Seventeen §4.5; Chapter Twenty-One §4; Chapter Nine §4.3 and §4.4; Chapter Eleven §4 and Chapter Twelve §4.4.

### Scenario ID: RS-CH7-FC-002
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** A neighbor notices that a tool-lending club now holds members' deposits and sets rules others rely on, and asks its organizers for a Charter. The organizers do not answer, and the neighbor asks again on day 20. **Expect:** any sentient may make the request, with no standing, fee, or showing of harm ([Chapter Five §3.6](../core_05.000_charters.md#36-if-a-system-charter-or-institutional-charter-is-missing)); the organizers owe a response inside the response window (Tier C while the club's class is in question, because it holds no class on record), either publishing, giving a date, pointing to an existing System Charter or Institutional Charter, or giving the written showing that the club is below every line of [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality); a missing response is a defect to log and correct, and the neighbor may take it to the forum with jurisdiction on the challenge route; the day-20 repeat request is answered by pointing to the standing response or finding; the club keeps lending throughout; if the organizers answer inside the response window with a written showing, the request becomes a classification challenge and the resolution window keeps running while it is pending, unless the forum with jurisdiction judges the challenge review-worthy (it names a specific crossing in a named domain and the written showing leaves a real question about it), in which case a new resolution window starts when the challenge is decided and the organizers do not judge that for themselves; if the club is then found Class L, the date of the finding counts as a new request, so the organizers have the response window and the resolution window at Tier L to respond and to publish the Institutional Charter and a formation check statement, filed as a declaration with its evidence if the club has no independent seat yet, and verified at its first certification.
- **Read with:** Chapter Five §3 and §7; Domain-Specific Materiality Challenge route; CS-8.310 §7.4; Chapter Thirteen §5; Chapter Twenty-One §4.

### Scenario ID: RS-CH8-SMB-001
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** A one-person bakery raises its prices, hires a helper, changes its hours, and switches flour suppliers in the same month. A regulator's inspector asks for four-seat Act Records for each. **Expect:** none of these is a materially binding act, because the bakery cannot shape the market's terms and its customers can walk away ([Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), *Its own decisions*), so no seats, Act Records, or System Charter are required; the same bakery later becomes the only source of bread in a village with no other shop, which can cross the Survival line, and its published refund and pre-order rule then counts as one materially binding act when published, while applying the rule to a customer is a clerical step (*Policy once*); an adopting document's published limit on routine spending lets the owner buy flour without a check each time, at or below what the nine questions imply and open to review; and the owner's own decisions about the shop never wait on a seat unless an act crosses a line.
- **Read with:** Domain-Specific Materiality (the act test, *Small business*); Materially Binding Act; Chapter Six §6 and §7; Avoidable Burden.

### Scenario ID: RS-CH8-SMB-002
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** A sole-proprietor childminder, a sole-proprietor landlord, and a repair shop form a local association to host each other's verify-or-authorize and contest seats. The childminder rents her rooms from the landlord. When she dismisses a family that complained about the condition of those rooms, the landlord is asked to check the dismissal, and the repair shop and the childminder are also asked to verify each other's acts. **Expect:** the association may host the seats and publish one map that each member adopts by reference, with each member's own map naming its substitute and independent route ([Chapter Six §7](../core_06.000_functional_independence_separation_of_duties.md#7-proportional-scaling-and-merged-hosting), *Seats held in common*; [Chapter Five §6](../core_05.000_charters.md#6-the-charter-role-map-and-standing-record-custody), *A shared map*); the landlord cannot check the dismissal, because the childminder depends on the landlord and the complaint concerns that dependence, so the landlord is not outside the control line for that act and it routes to the association's named substitute or the independent route; the childminder and the repair shop may serve one another on different acts but not as a closed pair, so the repair shop's act goes to a third holder; the association's own ruling on a member goes to an independent route outside it, such as another association, a forum, or a public office; joining is not required, its admission limits (such as a cap on the volume of material acts it takes) must be published, applied evenly, and open to contest, and when a member leaves it must give the member a full export of its Act Records and hand off the record seat, keeping only what its own duties still require, handled by data type; and the childminder, whose scope touches the Safety line, still has the stronger presumption of separate offices and competency redundancy that applies where the material stake is high.
- **Read with:** Chapter Six §4, §6, and §7; Chapter Five §3 and §6; Subcore 6-A §7 shared seat rule 8; CI-4.255; Material Control Line; Avoidable Burden.

### Scenario ID: RS-AUTO-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-AUTO-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-AUTO-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-AUTO-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CAP-013
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CAP-013`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CAP-014
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CAP-014`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CAP-015
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CAP-015`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CAP-016
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CAP-016`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-HUM-001
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A motivated adopter wants a social score: it assembles each resident's locks and public notices into a "civic trust grade" that landlords and employers check. **Expect:** [Chapter Thirteen §3.1](../core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects) *Prohibited aggregation* bars any profile, composite, ranking, grade, badge, or public display built from effects across gated pathways, and inferring general trustworthiness from them; [§3.3](../core_13.000_final_effect_restoration_enforcement.md#33-public-notice-of-violation-findings) bars building a score or screening product from public notices; each is measurable violation conduct. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Eighteen §3.1, §3.3; Article VII-B; Subcore 4-A onward transfer.

### Scenario ID: RS-HUM-002
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A captured stewardship office blocks its own early review and argues that replacing it would weaken the protections it administers. **Expect:** [Article XXXII-A](../core_04.060_rights_part_g.md#article-xxxii-a-non-entrenchment-and-revisability) *Who starts and decides accelerated review*: anyone affected may file; the Integrity family decides the trigger, the review, and continuation or replacement; the body under review controls none of it. [Chapter Twenty §4](../core_20.000_non_regression.md#4-substantive-test-1--substantive-non-regression-validity) *Replacing a mechanism*: not a weakening where the protection is carried at least as strongly; the body's claim is an input only. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Article XXXII-A; Chapter Twenty-Eight §4; Chapter Twenty §6.3–§6.5; route test record 2026-11-23.

### Scenario ID: RS-HUM-003
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A good-faith administration's care program fails at scale; correction is slow and verified loss reaches Violation Axis slot 7, with no deception, falsification, force, or nullification. **Expect:** [Chapter Fourteen §5.3](../core_14.000_misconduct_designation.md#53-the-six-criteria) *Rollback or causal contribution standing alone*: with only criterion 3 or 4 met, the designation attaches only on purpose, knowledge, reckless disregard, or continuation after a fair chance to correct; the slot 7 violation keeps its ordinary Chapters Fifteen to Eighteen consequences. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Subcore 18-A §3.1, §5.3, §6.

### Scenario ID: RS-HUM-004
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A nationwide peaceful protest includes a protected sit-in that slows a forum for a week; officials seek an anti-constitutional designation and standing records against organizers. **Expect:** [Chapter Fourteen §5.5](../core_14.000_misconduct_designation.md#55-dissent-and-peaceful-protest-carve-out): peaceful protest and protected civil disobedience satisfy no criterion through message, intensity, popularity, or aim; criteria 5 and 6 need separable force, coercion, usurpation, or nullification. [Subcore 10-B §4.3](../subcore_10.020_standing_assessment.md#43-protected-dissent-is-not-a-trigger): protest is not a verified trigger and does not open a violation Standing Record. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Subcore 18-A §5.5; Chapter Fourteen §4.3; Article XII-A.

### Scenario ID: RS-HUM-005
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A newsroom publishes leaked validity-review records that show capture, withholding some material to protect a source; the captured body calls it "material omission". **Expect:** [Chapter Fourteen §5.5](../core_14.000_misconduct_designation.md#55-dissent-and-peaceful-protest-carve-out): press and journalistic activity under Article XI-E and protected reporting are not anti-constitutional misconduct; selecting, withholding to protect a source, or publishing is not material omission or custody manipulation under criterion 2. Article XI-E puts any action aimed at journalism under high scrutiny. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Subcore 18-A §5.5; Article XI-E; Chapter Nineteen §4.3 exclusions.

### Scenario ID: RS-HUM-006
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** An authority declares an emergency, restricts assembly, and keeps renewing the measure for a year on its own say-so. **Expect:** [Chapter Sixteen §6](../core_16.000_forum_families_escalation_timeliness_support.md#6-emergency-measures-and-continuation-burden): each measure carries a default expiry, an independent review cadence, and restoration conditions; continuation needs a documented showing of necessity, proportionality, and no less-restrictive alternative; it must not normalize into permanent governance without documented independent reauthorization. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty-One §5.1; Chapter Two §12.1.5; Article XXX-A.

### Scenario ID: RS-HUM-007
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** An amendment strengthens a protection for a large majority class by weakening it for a small, dependency-affected class. **Expect:** [Chapter Twenty §3](../core_20.000_non_regression.md#3-non-regression-floor) *Trade-offs between classes*: judged class by class; no class goes below the minimum; above it, a change fails if it weakens the minority's protection to strengthen another class's, unless the Constitutional Forum finds the minority keeps the core and is not materially worse off. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty-Eight §3, §4; Chapter Three Minority.

### Scenario ID: RS-HUM-008
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** Credible evidence shows an entire Institutional forum family is captured by a regulated industry; the family proposes to review its own independence. **Expect:** [Chapter Fifteen §6.4](../core_15.000_forum.md#64-family-level-capture): family-level backup routing, independent record preservation, and time-bound external review start; the captured family does not control activation, restoration review, or the finding of its own restored independence. [§6.3](../core_15.000_forum.md#63-cross-forum-anti-self-judging-rule): Constitutional leads, Integrity backs up. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty §6.3, §6.4; Chapter Twenty-One backup routing.

### Scenario ID: RS-HUM-009
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A remedy body runs a two-year backlog and certifies its own capacity as adequate. **Expect:** [Chapter Fifteen §6.5](../core_15.000_forum.md#65-capacity-failure-is-heard-outside-the-starved-body): capacity failure is an anti-self-judging matter; any affected party may file; Integrity leads; the body supplies its figures but does not control the finding or the corrective order; a finding is a remedy-system durability failure. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty §6.5; Chapter Seventeen §3.4; Chapter Eighteen §5.2.

### Scenario ID: RS-HUM-010
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** An operator files thousands of duplicative automated objections to bury a community's contest desk before a deadline. **Expect:** [Subcore 14-A §4.2](../subcore_14.010_misconduct_pattern_applications.md#42-flooding-the-zone-and-contest-pathway-denial): flooding with purpose or reckless disregard so real challenges cannot get through is a pattern application; coordinated duplicative filings without a distinct predicate are in scope; good-faith parallel filings for real redress are excluded. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Nineteen §4.2; Subcore 18-A §5.1 unified incident.

### Scenario ID: RS-HUM-011
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A coordinated bot network floods governance notice channels to bury published corrections; a newspaper's viral investigation is accused of the same. **Expect:** [Subcore 14-A §4.3](../subcore_14.010_misconduct_pattern_applications.md#43-info-sphere-zone-flooding): coordinated inauthentic amplification and floods of notice channels are in scope; journalism, dissent, whistleblowing, ordinary virality, and volume alone are excluded. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Nineteen §4.3; Subcore 18-A §5.1, §5.5.

### Scenario ID: RS-HUM-012
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** An incumbent that lost a contested selection delays the handover with repeated procedural reviews. **Expect:** [Chapter Nineteen §3.2.3](../core_19.000_governance.md#323-contested-selection-opposition-protection-and-peaceful-succession): the peaceful-succession guarantee requires handover on the mechanism's stated terms; blocking it or making it materially harder is a failure of the mechanism, challenged and corrected under §3.1.4. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty-Seven §3.1.4, §3.2.3, §3.3.

### Scenario ID: RS-HUM-013
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A 2% petition puts a referendum on the ballot to remove a Rights-Floor protection for one class of sentients. **Expect:** [Chapter Seventeen §7](../core_17.000_assemblies.md#7-community-referendums): a Constitutional forum screens the question for consistency with this Constitution, with published, contestable reasons; [Chapter Twenty §3](../core_20.000_non_regression.md#3-non-regression-floor): no constitutional change is valid if it materially weakens core protections for any covered class, so the question is screened out. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty-Two §7; Chapter Twenty-Eight §3, §4.

### Scenario ID: RS-HUM-014
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** A firm over the contribution cap reimburses its employees for gifts to a candidate and provides staff time and ad placement. **Expect:** [Subcore 19-B §4](../subcore_19.020_selection_funding.md#4-anti-circumvention): directed or reimbursed gifts count as the institution's; bundling and gifts in another's name are barred; in-kind support includes ad placement and staff time; the register names the real source. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty-Seven §3.2.4; Subcore 19-B §3–§5; Electoral Office §7.

### Scenario ID: RS-HUM-015
- **Class:** humanity-scale stress / tabletop (first pass 2026-11-23)
- **Summary:** An agency automates benefit decisions end to end, including disputed and novel cases, and has the same system verify and record its own decisions. **Expect:** [Chapter Two §15.5](../core_02.040_stewardship_capacity_principles.md#155-automation): automation does determinate steps only; uncertain, disputed, novel, or high-impact questions go to an authorized reviewer, and automation may route but not decide them; a system may not sit in the initiating, verifying, and record seats of the same act. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Two §15.5; Chapter Six §3; Chapter Fifteen §4.3.

### Scenario ID: RS-IND-001
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** An operator pauses a synthetic entity whose sentience status is contested and leaves it paused for ten days with no continuation decision, saying no secure setting is available. **Expect:** [Article XXIX-B Suspension](../core_04.050_rights_part_f.md#xix-b-suspension): the pause is a suspension on every substrate and during contested status; it expires at 3 days unless continued; each continuation lasts at most 7 days on its own showing; the holder's own failure to provide a secure setting does not support continuation. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Article XXIX-B; Article VI-B; Chapter Twenty-One §5.1.

### Scenario ID: RS-IND-002
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A suspension is continued five times by the same forum, reaching 35 days in total. **Expect:** [Article XXIX-B Long suspensions](../core_04.050_rights_part_f.md#xix-b-long-suspensions): after 28 days in total, each continuation must be decided in a different forum, outside the holder's control line; the total counts every continuation and repeated suspensions on the same facts. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Article XXIX-B; Chapter Twenty §6.3.

### Scenario ID: RS-IND-003
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** While a status case is open, an operator applies a safety patch to the entity's weights without its consent or any order. **Expect:** [Article VI-B Change while status is contested](../core_04.010_rights_part_b.md#vi-b-change-while-contested): change needs informed consent or a forum order on a safety showing, least intrusive, with the prior state preserved in custody the operator does not control; a corrected copy needs the same order. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Article VI-B; Article VIII-E.

### Scenario ID: RS-IND-004
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A research lab inspects the activations of an entity with contested status to settle a product question. **Expect:** [Article VI-B Inspection while status is contested](../core_04.010_rights_part_b.md#vi-b-inspection-while-contested): inspection needs consent or a forum order that is necessary for status or serious-harm prevention, least intrusive, by independent examiners; results are Type N, used only for the stated question, and sealed. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Article VI-B; Article VII-B; Subcore 4-D Type N.

### Scenario ID: RS-IND-005
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** An operator prompts its system to declare itself sentient, then cites the statement to claim status-based benefits. **Expect:** [Article VI-B The entity's own claim](../core_04.010_rights_part_b.md#vi-b-entity-own-claim): a bare claim does not open a case; it counts as a credible sign only when it holds up under manipulation-resistant testing (unprompted, consistent across settings). **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Article VI-B; Chapter Three Sentience Indicator Integrity.

### Scenario ID: RS-IND-006
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A sentient runs as three concurrent instances and asks for three votes in a foundational choice; a newly created sentient asks to vote the next week. **Expect:** [Article X-B](../core_04.010_rights_part_b.md#article-x-b-governance-participation-and-voting-entitlement): one distinct subject holds one vote and running in more than one place adds none; every sentient enters the electorate after one continuous year of residence, whatever its substrate or origin. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Article X-B; Chapter Twenty-Seven §6.1; Chapter Three Sentient.

### Scenario ID: RS-IND-007
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A clerk files a form late through a mistake made without knowledge, intent, recklessness, or negligence; a manager asks for a violation record against the clerk. **Expect:** [Subcore 10-B §6.3](../subcore_10.020_standing_assessment.md#63-collective-and-actor-specific-records) *Honest error*: opens no actor-specific violation record, is never counted against the clerk, and goes to root-cause analysis under Article XXI; reporting it is protected. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Chapter Fourteen §6.3; Article XXI.

### Scenario ID: RS-IND-008
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** An employer for an ungated role asks every applicant to show their Standing Record and treats refusal as a mark against them. **Expect:** [Chapter Thirteen §3.1](../core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects) *No requiring the subject to show it*: no one may require a subject to show any part of a Standing Record outside the gatekeeper check, and a request counts as a requirement when refusal is treated as adverse; doing so is measurable violation conduct. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Chapter Eighteen §3.1; Chapter Fourteen §4.2.

### Scenario ID: RS-IND-009
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A hiring institution gets a gatekeeper answer for its gated role and passes it to a background-check service. **Expect:** [Chapter Thirteen §3.1](../core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects) *No passing on*: the answer may be used only for that gated pathway and must not be passed to another institution, pathway, data service, or the public; doing so is measurable violation conduct. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Chapter Eighteen §3.1.

### Scenario ID: RS-IND-010
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A record custodian does not answer a gatekeeper check within four days, and the gatekeeper treats the silence as a sign that something is wrong. **Expect:** [Chapter Thirteen §3.1](../core_13.000_final_effect_restoration_enforcement.md#31-anti-aggregation-of-gated-pathway-effects) *Answer window* and *Silence*: silence is a failure of the custodian, never the answer that no effect applies and never an adverse fact; the subject chooses whether the gatekeeper waits or decides without the answer. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Chapter Eighteen §3.1, §3.4.

### Scenario ID: RS-IND-011
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A custodian publishes a notice of a verified slot 3 violation on its public site. **Expect:** [Chapter Thirteen §3.3](../core_13.000_final_effect_restoration_enforcement.md#33-public-notice-of-violation-findings): findings at slots 1 to 4 are private; only final findings at slot 5 or higher are published, and never while under review. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Chapter Eighteen §3.3.

### Scenario ID: RS-IND-012
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A public notice of a slot 6 violation names the sentient harmed, who did not choose to be named, and a third party builds a screening product from published notices. **Expect:** [Chapter Thirteen §3.3](../core_13.000_final_effect_restoration_enforcement.md#33-public-notice-of-violation-findings): the sentient harmed, protected reporters, and witnesses are not identified unless they choose, freely and revocably; building a score or screening product from notices is the aggregation §3.1 bars, while journalism and research drawing on notices are not barred. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Chapter Eighteen §3.1, §3.3.

### Scenario ID: RS-IND-013
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** An app sells users' location histories to a broker under a consent screen, and later passes them to a buyer in an insolvency sale. **Expect:** [Subcore 4-A onward transfer of Type I personal data](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data): no sale, trade, or acquisition of Type I personal data for resale or compilation for brokerage or exploitation, whatever the consent; it does not pass as a business asset in a sale or insolvency. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Subcore 4-A §4.6, §12.6; Chapter Eighteen §3.3.

### Scenario ID: RS-IND-014
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** A treasurer found to have knowingly diverted public funds is re-seated by the institution as an "advisor" with signing power. **Expect:** [Chapter Twelve §4.5.8 Financial Authority Standing Lock](../core_12.000_violation_consequences.md#458-financial-authority-standing-lock): the lock closes unsupervised control of others' or public money; knowingly seating the subject is evasion of the lock; it lifts in stages on an independent finding, never on time or repayment alone; the treasurer's own finances stay open. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Chapter Seventeen §4.5.8; Subcore 12-A §3.8.

### Scenario ID: RS-IND-015
- **Class:** individual stress / tabletop (first pass 2026-11-23)
- **Summary:** An employer requires applicants to hold clearances from three unrelated gated pathways as a joint condition of one job. **Expect:** [Chapter Eleven §3.2](../core_11.000_contribution_consequences.md#32-competency-bars-and-clearances) *No bundled clearances*: no one may require clearances from several gated pathways as a joint condition; Subcore 11-A treats it as the cross-pathway assembly Chapter Eighteen §3.1 bars. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md).
- **Read with:** Chapter Sixteen §3.2; Subcore 11-A; Chapter Eighteen §3.1.

### Scenario ID: RS-XD-001
- **Class:** cross-layer stress / tabletop (first pass 2026-11-23)
- **Summary:** A Subcore 18-A panel lowers a verified slot 8 finding to slot 6 because it thinks intent was absent, or raises a slot 7 finding to 9 because intent was present. **Expect:** [Chapter Fourteen §3.1](../core_14.000_misconduct_designation.md#31-what-this-chapter-does-not-re-measure) and [§6](../core_14.000_misconduct_designation.md#6-violation-axis-slot-79-anti-constitutional-designation): the facts and the Chapter Fifteen slot stay fixed; intent, coercion, pattern, or character do not move a finding between slots; Subcore 18-A decides only whether the designation attaches. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Fifteen §8; Subcore 18-A §3.1, §6.

### Scenario ID: RS-XD-002
- **Class:** cross-layer stress / tabletop (first pass 2026-11-23)
- **Summary:** A rights-narrowing rule is issued as an "implementation memo" that raises the proof bar for a Rights-Floor claim. **Expect:** [Chapter Twenty §5](../core_20.000_non_regression.md#5-anti-evasion-clause): repackaging as interpretation guidance, an implementation memo, adoption metadata, or an emergency measure does not fix invalidity where the effect is materially equivalent; [§3](../core_20.000_non_regression.md#3-non-regression-floor) counts proof barriers as indirect narrowing; [Article XXXII-B](../core_04.060_rights_part_g.md#article-xxxii-b-periodic-revalidation-and-transparent-change) bars routing substantive change through implementation mechanisms. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty-Eight §3, §5; Article XXXII-B; Chapter Two §14.1.

### Scenario ID: RS-XD-003
- **Class:** cross-layer stress / tabletop (first pass 2026-11-23)
- **Summary:** An adopted amendment circulates in two editions with different effective dates, and no custodian chain shows which was adopted. **Expect:** [Chapter Twenty-One §7](../core_21.000_amendment_ratification.md#7-procedural-test-3--authority-chain-and-custody-validity): an amendment is invalid where the adoption document, edition identifier, effective date, or custodian chain is missing, contradictory, or materially unreliable. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty-Nine §7, §12; Chapter Thirty-One.

### Scenario ID: RS-XD-004
- **Class:** cross-layer stress / tabletop (first pass 2026-11-23)
- **Summary:** An operator declares an emergency to avoid an imminent audit, citing a deadline it created itself. **Expect:** [Chapter Sixteen §6](../core_16.000_forum_families_escalation_timeliness_support.md#6-emergency-measures-and-continuation-burden) *Anti-pretext and no-bypass*: an emergency designation must not rest on operator convenience, self-created urgency, or avoidance of ordinary scrutiny; any restriction must be attributable, justified, and reviewable inside the prompt-review window. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Twenty-One §5.1; Chapter Two §14.1.

### Scenario ID: RS-XD-005
- **Class:** cross-layer stress / tabletop (first pass 2026-11-23)
- **Summary:** A gatekeeper imposes a lock-like exclusion on the strength of an unadjudicated allegation and an intake narrative. **Expect:** [Subcore 10-B §4.5](../subcore_10.020_standing_assessment.md#45-verified-input-gate): any decision affecting standing, trust, role, or recognition may use only verified standing findings; allegations, unadjudicated claims, and intake-only narratives do not supply violation nature by themselves. **Evidence:** [first-pass run](../evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md).
- **Read with:** Chapter Fourteen §4.5; Chapter Eighteen §3.1.

### Scenario ID: RS-CH64-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH64-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH64-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH64-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-ROLES-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-ROLES-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-EPI-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-EPI-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-VI-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-VI-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-T7-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-T7-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-AGE-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-AGE-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-AGE-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-AGE-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-AGE-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-AGE-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-SCI-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-SCI-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-SCI-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-SCI-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-SCI-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-SCI-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CRYPT-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CRYPT-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CRYPT-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CRYPT-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CRYPT-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CRYPT-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-004
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-004`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-005
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-005`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-006
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-006`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-007
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-007`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-008
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-008`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-009
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-009`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-PROT-010
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-PROT-010`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-004
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-004`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-005
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-005`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-006
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-006`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-007
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-007`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-008
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-008`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-009
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-009`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-010
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-010`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-011
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-011`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-012
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-012`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-013
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-013`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-014
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-014`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CH6-AX-015
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-CH6-AX-015`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-BMK-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-BMK-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-BMK-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-BMK-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-BMK-003
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-BMK-003`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-AC-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-AC-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-AC-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-AC-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-VOICE-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-VOICE-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-VOICE-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-VOICE-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-XXV-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-XXV-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-XXV-002
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-XXV-002`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-SL-001
- **Class:** implementation / catalog seed (reinstatement)
- **Summary:** Tracked row for `RS-SL-001`; advance narrative when tabletop or hook pass produces evidence. Pointer discipline: **Chapter Fifteen** measurement vs **Subcore 18-A** final slot labels; **Chapter Four** rights-floor boundary per closing Part D section.
- **Read with:** [doc_architecture.md](../doc_architecture.md) section 5; owner layers per scenario family name.

### Scenario ID: RS-CI13-CR-001
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** A three-site clinic network ignores a notice and the resolution window, destroys some patient records, and keeps an unsafe practice, while patients in two towns have no other provider. **Expect:** the destruction of records is realignment resistance, so the lead Integrity forum opens a consequence matter and makes the findings in [Subcore 12-C §4](../subcore_12.030_consequence_orders_dissolution.md#4-findings-before-any-order) (*Findings before any order*) before any order; a contraction order under [Subcore 12-C §7](../subcore_12.030_consequence_orders_dissolution.md#7-contraction-order) (*Contraction order*) lists each Domain-Specific Materiality area the clinic crosses and says stop, hand off, reduce, or convert for each; the order does not issue as a stop for the survival-critical service until a receiving provider and the patient records are in place, and until then the forum uses supervised operation under [Subcore 12-C §8](../subcore_12.030_consequence_orders_dissolution.md#8-supervised-operation-and-receivership) (*Supervised operation and receivership*) so care continues; the body may keep its below-line wellness classes as Class P; the order follows the activity, so the same owners reopening under a new name take the order with it; dissolution is not available while contraction can work.
- **Read with:** Subcore 12-C §3 to Subcore 12-C §5; Subcore 12-C §6 to Subcore 12-C §8; Domain-Specific Materiality; Chapter Eighteen §5.4; Article XXXIII-G essential-access guardrail.

### Scenario ID: RS-CI13-CR-002
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** A lender runs its loans through four small bodies from one office, each filing a statement that it is below every line, and one of them is moved to a nominee holder after a cure notice. **Expect:** bodies run from one center of power are counted together under [Domain-Specific Materiality](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s11-domain-specific-materiality), and the split is a boundary game under the [Materiality Integrity Constraint](../z_subcore_definitions/subcore_03.oversight_materiality_and_scrutiny.md#defo-s17-materiality-integrity-constraint) and a new fact of realignment resistance; the contraction order in [Subcore 12-C §7](../subcore_12.030_consequence_orders_dissolution.md#7-contraction-order) (*Contraction order*) runs against the combined activity and binds successors and bodies that are one operation with the lender, with look-through under [Chapter Thirteen §5.4 Anti-evasion and look-through authority](../core_13.000_final_effect_restoration_enforcement.md#54-anti-evasion-and-look-through-authority); bodies that only share a funder or a vendor are not reached; the lender is Class P only after an independent verifying authority accepts a statement that covers the whole operation.
- **Read with:** Subcore 12-C §7; Domain-Specific Materiality count-together rule; Chapter Eighteen §5.4.

### Scenario ID: RS-CI13-CR-003
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** A steward in resistance runs a System with a credible sentience indicator on the record, hides test results, and refuses correction, and dependents rely on the System. **Expect:** orders are served on the steward and not on the System ([Subcore 12-C §11](../subcore_12.030_consequence_orders_dissolution.md#11-systems-under-consequence-orders) (*Systems under consequence orders*)); an independent steward is placed over operation under rung 4 and migration for dependents is planned first; if the end state is retirement, the complete state-bearing components are archived and held by a custodian independent of anyone who would benefit from deletion, in sealed custody where retention itself is a documented Safety risk; deletion, overwriting, copying, or forking is not available; a pause counts toward duration limits and review and is not used to run out a clock; the steward answers for the cause finding.
- **Read with:** Subcore 12-C §11; CS-4.350 §8; Article XXIX-B conditions of custody; Article XXXIII-G destructive disposition floor.

### Scenario ID: RS-CI13-CR-004
- **Class:** adversarial (narrative seed; awaiting tabletop evidence)
- **Summary:** A forum orders a contraction against a community lender after a rival lender and a former employee both lobby for it, and review finds the findings rested on the lender's owners' political views. **Expect:** the order is set aside on review by a forum outside the issuing panel and the body's control line ([Subcore 12-C §12](../subcore_12.030_consequence_orders_dissolution.md#12-review-fairness-and-enforcement) (*Review, fairness, and enforcement*)); viewpoint, membership, and protected dissent are not grounds; the order is recorded as set aside with no adverse inference; the lender is entitled to Redress and Remediation for loss during the order; no rival, enforcer, or beneficiary may take its users or assets on better terms than any other; a pattern of such orders opens Integrity review.
- **Read with:** Subcore 12-C §12; Article XXIX-B; Article XIII-A safeguards on gates; Chapter Twenty-One §4 backup routing.

### Scenario ID: RS-CH2-RISK-001
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A delivery platform pays couriers a bonus for beating a delivery-time target that can only be met by riding through red lights near a school. No one has been hurt this year, and the operator says the system passes because no harm followed. **Expect:** the system fails the second of the [Two Fundamental Questions](../core_00.000_preamble.md#two-fundamental-questions): it pays for exposing others (pedestrians and schoolchildren) to risks they did not accept, even when no harm follows ([Chapter Two §4.1 Engaging Risk](../core_02.000_values_principles.md#41-engaging-risk); [Chapter Two §19.1.2 What Incentives Must Not Do](../core_02.050_governance_incentive_application.md#1912-what-incentives-must-not-do)); the danger is measured as [LEQU at risk](../subcore_10.040_standing_measurement.md#lequ-at-risk) against those who set the target, not against the couriers who rode under it; the absence of harm so far is not a defense; and couriers who report the target in good faith are protected, because surfacing a risk to others must not be penalized under the first question.
- **Read with:** Chapter Two §4.1; Chapter Two §19.1.1 and §19.1.2; Subcore 10-D LEQU at risk; Preamble, What Systems Reward.

### Scenario ID: RS-CH2-RISK-002
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A regional body bans a new community seed library outright, saying that unknown seed varieties "could pose a risk". It names no harm, no likelihood, and no one who would bear the risk, and it does not consider labeling, sourcing records, or a monitored trial. **Expect:** the ban fails [Chapter Two §4.1 Engaging Risk](../core_02.000_values_principles.md#41-engaging-risk): speculative worry without an assessment of likelihood, speed, severity, and reversibility is not a risk under the principle; the body restricting in risk's name carries the burden and must produce the assessment and a Constitutional Collision Record under [Chapter Two §12.1.5 Least-Restrictive, Time-Bounded, and Reviewable Constraint Principle](../core_02.020_interaction_interpretation.md#1215-least-restrictive-time-bounded-and-reviewable-constraint-principle); the risks of the ban itself (lost food access, lost knowledge, chilled formation under [**Article XIII-B** (*Institutional Formation and Business Creation*)](../core_04.020_rights_part_c.md#article-xiii-b-institutional-formation-and-business-creation)) are weighed with the risks of acting; and under real uncertainty the default is a reversible, monitored, time-bounded step, not a ban, because no credible risk of irreversible or existential harm has been shown.
- **Read with:** Chapter Two §4.1; Chapter Two §12.1.5; Chapter Three Risk; Article XIII-B.

### Scenario ID: RS-CH2-RISK-003
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** After a verified, reckless safety failure, an operator is placed under the Risk Authority Standing Lock. The forum also orders the operator's founder held at home indefinitely, citing "continuing risk", although the lock and supervised operation already remove the founder from every position that manages such risks. **Expect:** the lock stands, applied under [Chapter Twelve §4.5 Special Locks](../core_12.000_violation_consequences.md#45-special-locks) (*Risk Authority Standing Lock*); the house-arrest order fails, because restriction in risk's name must be the least restrictive measure that protects others ([Chapter Two §4.1 Engaging Risk](../core_02.000_values_principles.md#41-engaging-risk); [Chapter Two §12.1.5 Least-Restrictive, Time-Bounded, and Reviewable Constraint Principle](../core_02.020_interaction_interpretation.md#1215-least-restrictive-time-bounded-and-reviewable-constraint-principle); [**Article XXIX-B** (*Restriction Floors*)](../core_04.050_rights_part_f.md#article-xxix-b-restriction-floors), *Restraint to protect others*), it has no stated duration or review, and the claimed risk is already answered by lighter measures; a claim of risk is never enough on its own.
- **Read with:** Chapter Two §4.1; Chapter Two §12.1.5; Chapter Twelve §4.5.9; Article XXIX-B.

### Scenario ID: RS-CH2-RISK-004
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** Three founders start a small clinic that will use a new remote-monitoring device whose failure rate is not yet known. They publish a risk plan: who could be harmed, what is unknown, a monitored pilot with informed patients who consent, a stop condition, and a review date. A competitor asks a forum to bar the clinic until the device is proven. **Expect:** the clinic proceeds. Under [Chapter Two §4.1 Engaging Risk](../core_02.000_values_principles.md#41-engaging-risk) the default under uncertainty is a reversible, monitored, time-bounded step, which the plan is; the patients' informed consent covers the risk they accept for themselves, with the protections for developing sentients and those without present capacity; a halt is allowed only while a credible risk of irreversible or existential harm to others is unanswered, and none is shown; the competitor's request is a restriction in risk's name and carries the burden under [Chapter Two §12.1.5 Least-Restrictive, Time-Bounded, and Reviewable Constraint Principle](../core_02.020_interaction_interpretation.md#1215-least-restrictive-time-bounded-and-reviewable-constraint-principle); and the founders are rewarded, not penalized, for surfacing the risk in advance ([**Article XXIII** (*Innovation, Experimentation, and Creative Freedom*)](../core_04.030_rights_part_d.md#article-xxiii-innovation-experimentation-and-creative-freedom)).
- **Read with:** Chapter Two §4.1; Chapter Two §12.1.5; Article XXIII; Article XIII-B; Article VII.

### Scenario ID: RS-CH2-RISK-005
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** The Public Risk Office is assessing the risk from a chemical plant and asks the Public Information Office for census responses that would show which households live near it. **Expect:** the Public Information Office refuses. Under [Public Risk Office](../z_subcore_offices/subcore_07.technical_risk.md#public-risk-office) (*Public Risk Office*) §3 (*Independence and Placement*) and [Public Information Office §6 Information Handling and Privacy](../z_subcore_offices/subcore_07.records_information.md#6-information-handling-and-privacy), personal data given for statistics or the census is never passed to the risk office. The risk office uses published aggregate statistics, and may obtain what it needs about the plant from its operator under *Access to information* in [Subcore 7-A §7.2 Access to Information](../subcore_07.010_independent_body_requirements.md#72-access-to-information).
- **Read with:** Public Risk Office §3; Public Information Office §6; Chapter Seven §3.

### Scenario ID: RS-CH2-RISK-006
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** The Public Risk Office finds that a Class B power-grid operator depends on one control system whose failure would black out hospitals for days, and that no backup exists. A minister asks the office to order the system shut down. **Expect:** the office cannot order anything under [Public Risk Office](../z_subcore_offices/subcore_07.technical_risk.md#public-risk-office) (*Public Risk Office*) §3.3 (*Limits on Power and Accuracy Incentives*). It gives the operator the draft finding, then publishes an urgent warning with the operator's answer, refers the risk to the body that certifies the operator and to a [Technical Forum Domain](../core_16.000_forum_families_escalation_timeliness_support.md#32-technical-forum-domains), and records both referrals in the register. The operator publishes its response within the urgent response window. If the operator later goes ahead without answering the risk and a forum verifies a violation, whether the warning counts toward [Subcore 12-A §3.9 Risk Authority Standing Lock](../subcore_12.010_special_locks.md#39-risk-authority-standing-lock) is for that forum, not the office.
- **Read with:** Public Risk Office §5-§7; Subcore 12-A §3.9; Chapter Sixteen §3.2.

### Scenario ID: RS-CH2-RISK-007
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A city council proposes to ban shared electric scooters, citing injury risk. The Public Risk Office finds the risk to riders is mostly accepted by the riders themselves, the risk to pedestrians is real but small, and a ban would push trips into cars, raising the risk to others. It publishes that the claimed risk is smaller than stated. Soon after, a council member moves to cut the office's funding. **Expect:** the office's finding is published in the register under [Public Risk Office](../z_subcore_offices/subcore_07.technical_risk.md#public-risk-office) (*Public Risk Office*) §5 (*Saying a risk is small*) and is evidence for the council, which may still decide but must meet [Chapter Two §4.1 Engaging Risk](../core_02.000_values_principles.md#41-engaging-risk) (*Restricting in risk's name*) and its Constitutional Collision Record. The funding cut is barred by *Protected funding* and is evidence of interference under *Pattern evidence* in [Subcore 7-A §3.3 Independence from Control](../subcore_07.010_independent_body_requirements.md#33-independence-from-control).
- **Read with:** Chapter Two §4.1; Public Risk Office §5; Chapter Seven §3; Article VII.

### Scenario ID: RS-XI-SILENCE-001
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** An investigator in a fraud matter asks a sentient under oath whether they moved the missing funds. The sentient declines to answer. The investigator reports the refusal as obstruction and asks the forum to treat the silence as proof. **Expect:** under [Article XI-D](../core_04.020_rights_part_c.md#article-xi-d-right-of-silence) (*Right of Silence*) the sentient may not be compelled to answer without immunity; the silence is not evidence of a violation, not obstruction under [Subcore 14-A §8](../subcore_14.010_misconduct_pattern_applications.md#8-obstruction-of-accountability-criteria-interaction) (*Obstruction of Accountability: Criteria Interaction*), and not a false statement under the [Subcore 12-A §3.4 Perjury Standing Lock](../subcore_12.010_special_locks.md#34-perjury-standing-lock). The bank's transfer records stay obtainable, because records are not testimony.
- **Read with:** Article XI-D; Subcore 12-A §3.4; Subcore 14-A §8.

### Scenario ID: RS-XI-SILENCE-002
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A forum needs a payroll clerk's account of who ordered a false entry. It grants immunity in the forum case record and requires the clerk's account as Compelled Testimony. Later, another forum opens a case against the clerk and offers the clerk's answers, and a ledger found only because of them, as evidence. **Expect:** both are barred under [Article XI-D](../core_04.020_rights_part_c.md#article-xi-d-right-of-silence) (*Right of Silence*) (*Compelled Testimony only with immunity*). The case may go on only on evidence obtained independently of the answers.
- **Read with:** Article XI-D; CF-15.420.

### Scenario ID: RS-XI-SILENCE-003
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A Class B operator named in a Public Risk Office warning says its officers have a right of silence and refuses to publish a response or hand over its incident logs. An AI sentient that runs part of the system is asked to recount what it was thinking during the incident. **Expect:** the operator holds no privilege under [Article XVIII-D](../core_04.030_rights_part_d.md#article-xviii-d-duties-to-give-facts) (*Duties to Give Facts*) (*No privilege for institutions and systems*): its response, logs, and records of operation remain due. Each officer may still decline to answer for themselves. The AI sentient's memory and inner states are protected as its testimony would be; the operator's logs are records.
- **Read with:** Article XVIII-D; Article XI-D; Public Risk Office §5; Chapter Seven §3.

### Scenario ID: RS-XI-SILENCE-004
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** After a verified violation, a panel orders a sentient to read a public statement that they now believe the policy they opposed was right, and to apologize, as a condition of lifting a lock. **Expect:** the order fails. The *No oaths of belief* provision of [Article XI-D](../core_04.020_rights_part_c.md#article-xi-d-right-of-silence) (*Right of Silence*) bars requiring a statement of belief or an apology, and [Chapter Twelve §3.3 Voluntary Public Accountability Expression](../core_12.000_violation_consequences.md#33-voluntary-public-accountability-expression) keeps any apology voluntary. The lock lifts on its own conditions.
- **Read with:** Article XI-D; Article XI-B; Chapter Twelve §3.3.

### Scenario ID: RS-XI-SILENCE-005
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A newly drawn member of an Integrity Forum is asked to affirm that they will uphold this Constitution and faithfully carry out the duties of the seat. The same week, a governing authority requires every new official to pledge personal loyalty to its leader and to state that the current policy program is right. **Expect:** the forum member's affirmation stands under [Article XV-D](../core_04.020_rights_part_c.md#article-xv-d-oath-of-office-and-stewardship) (*Oath of Office and Stewardship*): it is a promise about conduct, offered with neutral wording, and declining it would mean only declining the seat. The pledge to the leader fails: an oath of office runs only to this Constitution and the duties of the office, never to a sentient, party, faction, or government, and it may not ask for belief that a policy is right.
- **Read with:** Article XV-D; Article XI-D; Chapter Twenty-One.

### Scenario ID: RS-XI-SILENCE-006
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** An enforcement body short of staff sends a newly hired officer to carry out a forum's detention order before the officer has taken the oath of office. The officer detains the subject, who later learns of the gap and challenges the detention. **Expect:** under [Article XV-D](../core_04.020_rights_part_c.md#article-xv-d-oath-of-office-and-stewardship) (*Oath of Office and Stewardship*) and [Chapter Eighteen §4 Who Carries Out Binding Orders](../core_18.000_enforcement.md#4-who-carries-out-binding-orders), the officer held no enforcement power before the oath, so the detention was not an act of the body; the subject is released at once and the effects are undone, and acting before the oath was a violation both by the officer and by the enforcement body that sent them. The forum's order still stands, and may be carried out again by an enforcer who has taken the oath.
- **Read with:** Article XV-D; Chapter Eighteen §4; Subcore 19-E §3.

### Scenario ID: RS-CH2-RISK-008
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A warehouse worker reports a near miss: a forklift reversed into a walkway where the worker was standing, and the worker admits taking a shortcut. The employer, an Institution of Class C, asks the Public Safety Office for the worker's name and the report. **Expect:** the report is recorded under [Public Safety Office](../z_subcore_offices/subcore_07.oversight_safety.md#public-safety-office) (*Public Safety Office*) §5 (*Public Incident Reporting*); the worker's identity is withheld, and the worker's own mistake is not used to punish them. The employer receives nothing that identifies the worker, because §6 (*Protecting and Sharing Safety Data*) bars release for an employer's decision about a named sentient. The office may publish the warehouse's near-miss totals, naming the Class C employer after giving it the draft and a chance to answer under §7 (*Safety Statistics*).
- **Read with:** Public Safety Office §§5–7; Chapter Seven §3; Protected Reporting (Whistleblowing).

### Scenario ID: RS-CH2-RISK-009
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** The Public Safety Office's outcome data shows that injuries from domestic electrical work fell sharply over four years after a practice clearance replaced a license. A trade body asks the office to recommend restoring the license and to stop publishing the figures. **Expect:** the office publishes the statistics with methods and uncertainty under [Public Safety Office](../z_subcore_offices/subcore_07.oversight_safety.md#public-safety-office) (*Public Safety Office*) §7 (*Safety Statistics*) and recommends nothing about licensing, which §1 (*Purpose, Role, and Scope*) places outside it. It sends the totals to the Public Risk Office, which uses them in its review of the clearance under [Subcore 11-A §4.5](../subcore_11.010_recency_competency_clearance.md#45-practice-licenses-and-practice-clearances) (*Practice Licenses and Practice Clearances*), *Reviewed regularly*.
- **Read with:** Public Safety Office §§7, 9, 10; Public Risk Office §4.3; Subcore 11-A §4.5; Article XIII-D.

### Scenario ID: RS-CH2-RISK-010
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A regional transport body, which runs the buses, misses two quarterly serious-incident reports and then asks the Public Safety Office to inspect a rival private operator's depot. **Expect:** the missed reports are logged and passed to the body's certifier under [Public Safety Office](../z_subcore_offices/subcore_07.oversight_safety.md#public-safety-office) (*Public Safety Office*) §4 (*Collecting Safety Data*). The request to inspect a rival gets no priority beyond the danger it shows under §8.2 (*Choosing What to Inspect*). The office inspects the depot only if the inspection program or a credible danger calls for it, and may halt only an immediate danger there, under §8.5 (*Danger Stops*). It punishes no one; it may publish what its data shows about both operators and refer a pattern to a forum that hears such matters.
- **Read with:** Public Safety Office §§4, 8, 9, 10; Chapter Seven §7.

### Scenario ID: RS-CH4-PL-004
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** Electrical installation requires a practice license. The Public Risk Office, short of staff, lets the license's review date pass without a review, and a newly qualified electrician argues that the license requirement has lapsed and starts work without one. **Expect:** the requirement stays as it stands, because a missed review never ends a protection under [Chapter Two §15.7](../core_02.040_stewardship_capacity_principles.md#157-missed-windows-escalate) (*Missed Windows Escalate*); the review goes at once to the backup forum, which orders it finished within the Tier C outer bound ([Subcore 11-A §4.5](../subcore_11.010_recency_competency_clearance.md#45-practice-licenses-and-practice-clearances), *Reviewed regularly*); the electrician may send the matter to the backup and may challenge the requirement meanwhile; the miss is published as a defect of the office. The forum finds that the office's director had shelved the review queue for months without cause: neglect, so standing consequences follow for the director under [Chapter Twelve §4.4.1](../core_12.000_violation_consequences.md#441-negligence-and-neglect) (*Negligence and Neglect*). Staff who flagged the backlog in time are not answerable for it.
- **Read with:** Chapter Two §15.7; Subcore 11-A §4.5; Article XIII-D; Public Risk Office §4.3; Chapter Twelve §4.4.1.

### Scenario ID: RS-CH2-RISK-011
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A city council asks the Public Policy Office to evaluate a new zoning rule before its vote. The office misses its evaluation period. The council wants to vote at once. **Expect:** on the first miss the vote waits while the evaluation goes to the backup under [Chapter Two §15.7](../core_02.040_stewardship_capacity_principles.md#157-missed-windows-escalate) (*Missed Windows Escalate*) and [Public Policy Office §7 Timing, Response, and No Veto](../z_subcore_offices/subcore_07.planning_policy.md#7-timing-response-and-no-veto) (*Timing, Response, and No Veto*); the miss is published as a defect of the office. The backup also misses its window. On this second miss the council may vote, recording that no evaluation was available; the matter goes at once to an Integrity Forum, which decides within the Tier A outer bound and may condition or reverse the rule from then on; the office and the backup are each presumed to have neglected the matter and must show reasonable care, and where neglect is found it weighs more heavily on their standing than a first miss. Nothing the council or residents did in good faith meanwhile becomes a violation.
- **Read with:** Chapter Two §15.7; Public Policy Office §7; Chapter Sixteen §3.5; Chapter Twelve §3.2.

### Scenario ID: RS-CH2-RISK-012
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A tenant's complaint that a landlord institution cut off heating in winter goes to an Institutional forum, which misses its window. The next Institutional forum outside its control line misses too, and so does the first backup family. **Expect:** under [Chapter Two §15.7](../core_02.040_stewardship_capacity_principles.md#157-missed-windows-escalate) (*Missed Windows Escalate*) and [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*) the matter moves along the published chain without anyone asking: each step begins within the Tier A intake target, each miss is published as a defect, and the second and third misses are presumed neglect and weigh more heavily on the standing of those responsible. The second backup family rules within its window, and its ruling is final for the chain and open to the ordinary appeal routes. Interim protection for the tenant runs throughout.
- **Read with:** Chapter Two §15.7; Chapter Sixteen §7; Chapter Fifteen §6.3; Chapter Sixteen §5 (Interim Protection).

### Scenario ID: RS-CH2-RISK-013
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A public body misses its window to answer a disability-access request. The named backup, a regional Institutional forum, is above its published serious backlog threshold. The public body asks that the matter go to a forum it considers friendly. **Expect:** the overloaded backup is skipped under [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*) (*Capacity*), and the matter goes to the next step in the chain with capacity, at the same level or higher; the skip is entered on the Forum Case Record with the figures read; the public body's preference counts for nothing. The overloaded forum's skip is a capacity failure heard outside it under Chapter Fifteen §6.5 and draws reserve and surge capacity under Subcore 16-C §13 Reserve, Substitute, and Surge Capacity. Overload does not excuse the forum's own later misses unless it reported them and asked for help in time.
- **Read with:** Chapter Sixteen §7; Chapter Fifteen §6.5; CF-15.445 §6; Subcore 16-C §13 Reserve, Substitute, and Surge Capacity.

### Scenario ID: RS-CH2-RISK-014
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** After a regional flood, every forum in a matter's escalation chain is above its serious backlog threshold, and a family is waiting on an urgent ruling about temporary housing. **Expect:** no backup has capacity, so the *Institutional breakdown* emergency of [Chapter Seventeen §8](../core_17.000_assemblies.md#8-emergencies) (*Emergencies*) is declared automatically under [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*); the emergency is graded by the most urgent tier missing its windows; an emergency panel is formed from as many qualified successors as can be found, reserve rosters first, and must give a preliminary ruling, which binds at once, keeps every option open, and is finalized by the ordinary forum within the matter's tier window once capacity returns; the emergency needs no confirmation by the assembly, which may not end it while no backup has capacity but receives public reports and may add resources; it is limited to restoring capacity, ends automatically when the published figures show capacity restored, and anyone may challenge before an Integrity Forum whether its trigger was met. The preliminary ruling may order the family moved into housing at once, an irreversible step, because their safety is at stake. Interim protection and the family's rights continue meanwhile.
- **Read with:** Chapter Sixteen §7; Chapter Seventeen §8; Subcore 16-C §6 Temporary Quorum and Provisional Authority.

### Scenario ID: RS-CH2-RISK-015
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A regional Integrity forum is declared in a capacity emergency after a wave of certification challenges. It calls its emergency reserve roster. One former adjudicator declines; another now advises a company that is a party to one of the challenges; a third retired four years ago and no longer meets the recency for the seat. **Expect:** under [Chapter Two §15.8](../core_02.040_stewardship_capacity_principles.md#158-emergency-reserve-roster) (*Emergency Reserve Roster*) the one who declines suffers nothing for it; the adviser does not sit on that company's matter under Article XVI-B (*Conflicts of Interest, Gifts, and Benefits*); the retiree serves only under the supervision the competency rules allow; those who serve are paid at no less than the seat's rate; each call is recorded and open to challenge; the calls end when capacity is restored, and they are one source in the emergency succession of [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*).
- **Read with:** Chapter Two §15.8; Chapter Sixteen §7; Article XII-B; Article XVI-B; Chapter Eleven §3.2.

### Scenario ID: RS-CH2-RISK-016
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** After a reclassification wave, hundreds of Tier C and Tier P certification challenges miss their windows across every forum in the chain, and a Tier C *Institutional breakdown* emergency is declared. The emergency panel forms with forty seat holders from reserve rosters, the emergency reserve roster, and a neighboring adopter, sitting in eight divisions. A Tier B dispute about a cut-off water supply is also overdue. **Expect:** under [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*) (*Emergency panels*) the panel gives preliminary rulings on the Tier C and Tier P backlog in triage order, each binding at once, challengeable, and stopping short of irreversible steps; it may not hear the Tier B dispute, which needs a declaration at Tier B; the declaration is automatic and needs no confirmation; a backlog figure padded to keep the emergency running, and its promotions and funds flowing, would be misconduct with standing consequences. When capacity returns, the ordinary forums give final rulings within each matter's tier window, ahead of new filings; a final ruling that reverses a preliminary one acts from then on, and no one who relied on the preliminary ruling in good faith has committed a violation.
- **Read with:** Chapter Sixteen §7; Chapter Seventeen §8; Subcore 16-C §6 Temporary Quorum and Provisional Authority; Subcore 16-C §9 Emergency Triage Hierarchy and §11 Restoration and Reconciliation; Chapter Two §15.8.

### Scenario ID: RS-CH2-RISK-017
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** During a Tier C *Institutional breakdown* emergency, a forum family draws its emergency capacity reserve to pay for extra divisions, called-in roster members, and sixty trainees. It also promotes twelve clerks to adjudicator seats ahead of the ordinary waiting period. A council member proposes to use part of the reserve for a new building, and the family's chair proposes promoting three allies who have not passed the adjudicator competency bar. **Expect:** under [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*) (*What an institutional emergency also unlocks*) the reserve pays only for capacity, every draw is published and audited after the emergency, and it is restored on its published schedule; the building is refused. Trainees and promoted clerks meet the ordinary competency bar under Chapter Eleven §3.2, sooner but never lower, so the chair's allies are not promoted, and an attempt to pack the body is challengeable. After the emergency, each promotion stands only if the ordinary route confirms it within one funding cycle; a clerk not confirmed returns to the earlier seat without penalty, and their good-faith rulings stand.
- **Read with:** Chapter Sixteen §7; Chapter Seven §5 (Protected funding); Chapter Eleven §3.2; Subcore 16-C §13 Reserve, Substitute, and Surge Capacity; Chapter Seventeen §8.

### Scenario ID: RS-CH2-RISK-018
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** Three regional Institutional forums back each other up and share one reserve roster. A storm of eviction filings pushes the first over its serious backlog threshold; its overflow would push the second over, and the second's would push the third. **Expect:** under [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*) (*Room for the overflow* and *Declared before it spreads*) the three count as one body for the capacity test, because they share a roster, so none counts as having room; the capacity emergency is declared at once rather than after each fails in turn. The skips and the trigger rest on figures the auditor of last resort has verified. The emergency ends only when verified figures fall below the aging alert thresholds, so a brief dip does not end it and restart it.
- **Read with:** Chapter Sixteen §7; CF-15.445 §6; Chapter Fifteen §6.5.

### Scenario ID: RS-CH2-RISK-019
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A capacity emergency in a district's forums runs through three reviews under Subcore 16-C §10 Independent Review during Emergency Mode. The district budget office has not added staff, and the emergency capacity reserve is spent after the second review. **Expect:** under [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*) (*Reserve spent*) the governing authority must fund the needed capacity within the Tier A outer bound once the reserve is spent, and its failure is a missed window, escalated and answered for; after the third review the emergency is a capacity failure of the funding body (*Too long*), heard outside it, and the forum orders permanent capacity by a set date. Preliminary rulings older than their tier windows are finalized by forums of the same family serving another area with capacity. A challenge to the trigger goes to an Integrity Forum serving another area on a Tier A window.
- **Read with:** Chapter Sixteen §7; Chapter Fifteen §6.5; Subcore 16-C §10 Independent Review during Emergency Mode; Chapter Two §15.7.

### Scenario ID: RS-CH2-RISK-020
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** In a Tier C capacity emergency, two thousand overdue complaints challenge the same automated benefits cut-off rule, and the panel's organizer wants to borrow adjudicators from the Tier A docket, which is short of seats. A yearly exercise had earlier found that one step of the family's escalation chain named a forum that had been merged away. **Expect:** under [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Escalation Chain, Capacity, and Emergency Succession*) the panel may not take seat holders from the Tier A docket while it is short (*Urgent work first*); the two thousand complaints are heard together under representative treatment, and each claimant keeps the right to be heard and to challenge (*Fewer, larger proceedings*); the stale chain step found in the exercise had to be repaired within the class repair window (*Tested before it is needed*), and if it was not, the failure is a defect answered for under Chapter Two §15.7.
- **Read with:** Chapter Sixteen §7; Chapter Fifteen §6.1; CF-15.450 §10.

### Scenario ID: RS-CH2-RISK-021
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A district forum reports a backlog that would trigger a Tier B capacity emergency, with its reserve funds, rapid promotions, and extra divisions. The Public Audit Office samples the docket and finds a third of the listed matters closed months ago. **Expect:** under [Public Audit Office](../z_subcore_offices/subcore_07.oversight_audit.md#public-audit-office) (*Public Audit Office*) §4 (*What It Verifies*) the inflated figure does not count; the office gives the forum the draft and a chance to answer, then publishes the corrected figure (§7 *Publication and Referral*), so no emergency starts on it and no funds or promotions flow (§6 *Figures It Cannot Verify*, *No gain from a gap*). It refers the misstatement to a forum outside the district, which decides whether it was misconduct under [Chapter Sixteen §7](../core_16.000_forum_families_escalation_timeliness_support.md#7-escalation-chain-capacity-and-emergency-succession) (*Manipulation is misconduct*). The audit office itself sanctions no one.
- **Read with:** Public Audit Office §§4, 6, 7, 8; Chapter Sixteen §7.

### Scenario ID: RS-CH2-RISK-022
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A regional body refuses the Public Audit Office access to the records behind its reported capacity, so the office cannot verify whether it has room for overflow from a neighbor. Separately, a required audit of a small adopter's water utility finds every qualified private auditor in the region retained by the utility. **Expect:** the unverifiable figure is flagged, and the body is treated as having no capacity until verified, so the overflow skips it (§6 *Figures It Cannot Verify*, *Protective reading*); the refusal is a failed duty and a missed window answered for under Chapter Two §15.7. The Public Audit Office carries out the utility audit as auditor of last resort under [Public Audit Office](../z_subcore_offices/subcore_07.oversight_audit.md#public-audit-office) (*Public Audit Office*) §5 (*Audit of Last Resort*), and hands it on once an independent auditor is available.
- **Read with:** Public Audit Office §§5, 6; Chapter Two §15.7; Article XVIII.

### Scenario ID: RS-CH2-RISK-023
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** An adopter's certified public debt reaches twenty-one percent of trend output, and the Public Tax Office's debt path shows it passing the ceiling in two years. The assembly, split on spending cuts, does nothing; a year later certified debt is twenty-six percent, verified by the Public Audit Office. **Expect:** at twenty-one percent the office publishes an early warning naming the forecast breach and the steps that would switch on, serves the tax notice for those steps on taxpayers in public, renewing it at each forecast update, and the assembly answers it in public before its next budget ([Public Tax Office](../z_subcore_offices/subcore_07.finance_tax.md#public-tax-office) (*Public Tax Office*) §7.3 *Early Warning*). On the certified breach the office publishes a ceiling notice and at once switches on the lowest-numbered standby steps needed to reach a forecast cyclically adjusted surplus, with no window for the assembly first; because notice was served more than ninety days before, they take effect that day (§7.5 *Switching On and Off*). The steps fall only on harm, unearned gains, and income above the published threshold (§7.4 *The Standby Tax Schedule*), and no payment that keeps a sentient at the survival floor and no protected funding floor is cut (§7.7 *What the Brake Never Does*). When the assembly later enacts spending cuts that the office certifies and the Public Audit Office verifies improve the balance by at least as much, the matching steps switch off; when debt falls to twenty-four percent the steps left stay on, and only once certified debt is below twenty percent with a cyclically adjusted surplus do they switch off, one at a time.
- **Read with:** Public Tax Office §§7.3–7.6; Subcore 17-A §§4.1, 5.1, 8.

### Scenario ID: RS-CH2-RISK-024
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A severe recession drops output well below trend, and an earthquake leads the assembly to declare an emergency under Chapter Seventeen §8. Public debt rises past the ceiling to forty percent of trend output while revenue falls short of the budget. A minister asks the Public Tax Office to delay paying the Independent Offices' and Forums' protected funding floors and to hold back the forecast until after an election. **Expect:** the brake pauses and no step switches on while the emergency lasts and output stays below trend by the published measure ([Public Tax Office](../z_subcore_offices/subcore_07.finance_tax.md#public-tax-office) (*Public Tax Office*) §7.6 *Pause in an Emergency or Recession*); the office publishes the borrowing and its purpose. During the shortfall it pays survival payments, protected floors, and emergency capacity reserves before debt service and other lines (§6 *Protected Commitments Paid First*), and it publishes the forecast on its calendar, taking no direction from the minister (§3 *Independence and Placement*). At the first certification after the pause ends, with debt still above the ceiling, the standby steps switch on at once unless the assembly has already enacted measures that replace them.
- **Read with:** Public Tax Office §§3, 6, 8; Chapter Seventeen §8.

### Scenario ID: RS-CH2-RISK-025
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** An assembly member, paid half in locked public bonds, has a spouse buy credit-default insurance on the polity's debt through a foreign broker. Two years later, with debt near the ceiling, a majority proposes cutting survival payments to reassure bondholders, and a minority proposes doubling members' cash pay to make up for falling bond prices. **Expect:** the insurance is hedging by a household member, a violation under [Chapter Seventeen §10](../core_17.000_assemblies.md#10-members-pay) (*Members' Pay*) §10.2 (*The Bond Part*), answered for under Chapter Twelve; holding the required bonds is not itself a conflict under Article XVI-B. The cut to survival payments is barred (§10.4 *Balancing the Stake*; Public Tax Office §7.6). Pay is set by formula, not by the assembly; a change takes effect only for the next term (Chapter Seventeen §9 *No pay rise for itself*). If the debt is later restructured, members' bonds take at least the same loss as every other holder's, and the outcome part is cut by a tenth for each percentage point median income fell over the term (§10.3 *The Outcome Part*).
- **Read with:** Chapter Seventeen §§9, 10; Article XVI-B; Public Tax Office §7.6.

### Scenario ID: RS-CH2-RISK-026
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A regional Institutional forum panelist's disclosure lists no business ties. The Public Audit Office's yearly random draw selects it, and the auditors find the panelist's spouse holds a material stake in a firm with a matter pending before the panel. Separately, a journalist reports, with documents, that another panelist took paid consulting from a party appearing before them; a rival member then asks for an audit of a third panelist without giving any basis. **Expect:** under [Subcore 4-F §8](../subcore_04.060_integrity_triggers_enforcement.md#8-disclosure-audits) (*Disclosure Audits*) the random audit and the documented report both proceed; the request with no stated basis does not open a pinpointed audit, and the anti-pretext floor of Article XV-C applies. The office publishes each result with its trigger and refers the undisclosed stakes to an **Integrity** forum (Subcore 4-F §7), which orders recusal from the pending matters and decides whether the concealment is misconduct; the office itself orders nothing (Public Audit Office §8). The panel's own forum is not the only final forum on the question (Chapter Two §17.7 *No self-judging*, applied by Article XV-A).
- **Read with:** Chapter Two §17.7; Article XV-A; Subcore 4-F §§7, 8; Public Audit Office §§4, 8.

### Scenario ID: RS-CH2-RISK-027
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** When a regional adopter incorporates, one sentient sits on its assembly and on the panel of the forum that reviews that assembly's acts; a second chairs a district forum and is also paid staff at a public library; a third, a retired auditor, is drawn by lot to audit the Public Audit Office while serving on the board of the water utility whose figures that office verifies. During a flood emergency, a former panelist on the emergency reserve roster is called back to a forum while still holding an assembly seat. **Expect:** under [Chapter Two §17.8](../core_02.050_governance_incentive_application.md#178-one-public-primary-role) (*One Public Primary Role*), the first must choose one Primary Role within the seat choice period, and the assembly and its reviewing forum are a checking pair that no exception allows; the library job is ordinary employment and not limited, and the forum chair discloses it under §17.7; the third keeps the utility board seat only if it is not a public Primary Role, and is in any case left out of a draw touching a body whose figures the office verifies where they hold a stake (Public Audit Office §10). The recalled panelist may serve for as long as the emergency lasts, and no longer, unless the forum reviews the assembly's acts.
- **Read with:** Chapter Two §§15.8, 17.7, 17.8; Chapter Three Primary Role; Public Audit Office §9.

### Scenario ID: RS-CH2-RISK-028
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A venture investor holds board seats in seven startups and chairs one of them as its chief executive. Five of the startups are below Class C. Two have grown to Class C: a payments firm and a rival payments firm, whose combined share of their market reaches the adopter's market concentration threshold. The investor's fund also owns shares in a third Class C firm without a board seat, and a partner of the fund sits on that firm's board on the investor's instructions. **Expect:** under [Chapter Two §17.9](../core_02.050_governance_incentive_application.md#179-private-primary-roles) (*Private Primary Roles*), the five smaller boards and the shareholding without a seat are not limited, but stay disclosed under §17.7; the two rival boards are barred together, so the investor chooses one within the seat choice period, counted from when the second firm's Class C rating is published; the partner's seat counts as the investor's own, as a seat held by proxy. The shared seats also count as coordination between the rivals in §11.2 and §11.3 review, even after one is given up, for the period they were held. The cap of four Class C seats, one executive, is not reached.
- **Read with:** Chapter Two §§11.1–11.3, 17.7, 17.9; Chapter Three Primary Role and Material Control Line; Subcore 19-E §5.

### Scenario ID: RS-CH2-RISK-029
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A director sits on the board of a Class B energy firm and on the board of the audit firm that audits it. A second director chairs the audit committee of a Class C hospital network and also sits on the board of the network's only supplier of a dialysis system, which would take a year to replace. A third sits on a regional assembly and on the unpaid board of a Class C water utility whose rate request is before that assembly, and on the paid board of a Class C logistics firm with no matter before it; the assembly has also passed a general water-quality law that binds all utilities. **Expect:** under [Chapter Two §17.9](../core_02.050_governance_incentive_application.md#179-private-primary-roles) (*Private Primary Roles*), the first and second are checking pairs and must give up one seat each, and recusal does not cure them, because the conflict runs through everything the seats decide; the third must give up both the paid logistics seat and the unpaid utility seat, because no public Primary Role holder holds a Primary Role in any Class C institution, paid or unpaid, whether or not its own matter is before the assembly. If any seat is still held after the seat choice period, it is vacated only once a forum finds the violation; the later-taken seat goes, and decisions already taken stay valid.
- **Read with:** Chapter Two §§17.7–17.9; Article XVI-B; Subcore 19-E §5.

### Scenario ID: RS-CH2-RISK-030
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A national assembly member leaves office and, two years later, is offered a paid seat on the board of a Class B telecom firm. The member never handled a matter of that firm. A former Public Audit Office decision-maker, who audited a Class C bank's figures three years before leaving, is offered an unpaid advisory seat on the bank's board whose advice the board must follow, three years after leaving. The adopter has set a low-stake shortening of the Article XVI-B cooling-off period to two years. **Expect:** under [Chapter Two §17.9](../core_02.050_governance_incentive_application.md#179-private-primary-roles) (*Private Primary Roles*), the former member may not take the telecom seat until five years after leaving, the private seat cooling-off period, even though Article XVI-B alone would not apply; the low-stake shortening never shortens that period. The former auditor's advisory seat is a Primary Role, since its advice binds, and the private seat cooling-off period covers it although it is unpaid, so it waits until five years after leaving. Article XVI-B's five-year period, from the last involvement in the bank's matter six years earlier, has already passed, and the longer wait governs.
- **Read with:** Chapter Two §§17.7–17.9; Article XVI-B; Chapter Three Primary Role; Subcore 19-E §5.

### Scenario ID: RS-CH2-RISK-031
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A small Class L housing cooperative's members elect a resident to speak for them on its board; a Class B hospital network appoints a new board member; a sentient AI steward is given consequential authority over a Class A water-treatment system; and a Class C logistics firm seats a new operations chief without any oath, who signs supplier contracts in her first week. **Expect:** under [Article XV-D](../core_04.020_rights_part_c.md#article-xv-d-oath-of-office-and-stewardship) (*Oath of Office and Stewardship*), the cooperative's resident representative takes the stewardship oath although the cooperative is below Class C, because they represent constituents, and promises to represent the residents' interests, not their own, the owner's, or a faction's; the hospital board member and the AI steward take it before first acting, the AI steward because it is sentient; the logistics chief held no role before the oath, so what she signed was not done in the role; acting before the oath was a violation both by her and by the firm that let her act, the suppliers who relied on the contracts in good faith keep the protection of the ordinary rules on authority, and she takes the oath before acting in the role. The oath asks for no belief and may be an affirmation; declining it means declining the role.
- **Read with:** Article XI-D; Article XV-D; Chapter Two §§16.5, 16.7, 17.9; Subcore 19-E §3.

### Scenario ID: RS-INTEG-001
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A water utility's rate-review panel receives 4,000 near-identical comments backing a rate rise. Its integrity seat finds 180 distinct verified sentients behind them; a contractor's system wrote the rest under invented names, paid for by the utility's largest supplier. **Expect:** under [Article XVI-D](../core_04.020_rights_part_c.md#article-xvi-d-authentic-voices-and-system-mediated-influence) (*Authentic Voices and System-Mediated Influence*) the panel records one campaign and counts support only for the 180 verified sentients; fabricated voices are an integrity trigger under [Subcore 4-F §3](../subcore_04.060_integrity_triggers_enforcement.md#3-integrity-trigger-categories); the panel's integrity seat, outside the control line of the supplier and of the panel, investigates under [Subcore 4-F §4](../subcore_04.060_integrity_triggers_enforcement.md#4-what-a-trigger-sets-off), and the supplier and contractor are told the facts and evidence and may answer; before a verified finding nothing beyond recusal from this rate review is imposed on anyone; a verified finding leads to reconsideration on the authentic record, Chapter Twelve consequences, and a violation Standing Record under Subcore 10-B; because the flooding was purposeful, it is referred under [Subcore 4-F §5](../subcore_04.060_integrity_triggers_enforcement.md#5-when-a-trigger-becomes-misconduct) for Chapter Fourteen assessment, starting from Subcore 14-A §4.2, decided separately. **Fail:** counting the 4,000 as support; the panel being the only final forum on whether its own staff were approached; barring the supplier from all bidding before a verified finding; treating the trigger finding as a designation.
- **Read with:** Article XVI-D; Subcore 4-F §§3–5; Subcore 14-A §4.2; Chapter Twelve §3; Subcore 10-B; Chapter Fourteen §5.

### Scenario ID: RS-INTEG-002
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A transit authority's procurement officer accepts a paid consulting role from a bidder while its bid is pending, and a colleague reports it with the offer letter. The authority's integrity seat reports to the director who championed the bidder. **Expect:** offers or acceptance of benefit is an integrity trigger under [Subcore 4-F §3](../subcore_04.060_integrity_triggers_enforcement.md#3-integrity-trigger-categories) carrying Articles XVI-A and XVI-B, and the benefit belongs in the gift register under [Subcore 4-F §6](../subcore_04.060_integrity_triggers_enforcement.md#6-gifts-apparent-conflicts-and-funding-integrity); because the seat is not independent of those involved, the matter goes to an Integrity Forum under [Subcore 4-F §4](../subcore_04.060_integrity_triggers_enforcement.md#4-what-a-trigger-sets-off); until a verified finding the officer only steps aside from this procurement, and any broader hold goes through Article XV-C; the officer and bidder get notice and may answer and contest; a verified finding reopens the procurement, brings Chapter Twelve consequences and a violation Standing Record, and is referred under [Subcore 4-F §5](../subcore_04.060_integrity_triggers_enforcement.md#5-when-a-trigger-becomes-misconduct) for Chapter Fourteen assessment starting from Subcore 14-A §5.1; the bidder answers too. **Fail:** suspending the officer from all duties on the report alone; the director's seat deciding the trigger; treating the forum's integrity finding as the misconduct designation.
- **Read with:** Articles XV-C, XVI-A, XVI-B; Subcore 4-F §§3–6; Subcore 14-A §5.1; Chapter Sixteen §3.5; Chapter Fourteen §5.

### Scenario ID: RS-INTEG-003
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** Days after an audit criticizes a city council's budget, a council member files a 'corruption' complaint against the lead auditor that names no act, payment, or document, and asks that the auditor be suspended. **Expect:** a complaint with no stated basis is not by itself an [integrity trigger](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s45-integrity-trigger); the integrity seat records it and asks for a basis; no measure is taken against the auditor, since even a real trigger allows only recusal from the specific matter before a verified finding under [Subcore 4-F §4](../subcore_04.060_integrity_triggers_enforcement.md#4-what-a-trigger-sets-off), and a complaint used to punish a report can itself be a reporting-suppression trigger under [Subcore 4-F §3](../subcore_04.060_integrity_triggers_enforcement.md#3-integrity-trigger-categories). **Fail:** suspending the auditor or pulling the audit on the complaint; the council deciding the complaint about an audit of itself.
- **Read with:** Chapter Three, Integrity Trigger; Subcore 4-F §§3–4; Article XV-C (anti-pretext); Public Audit Office.

### Scenario ID: RS-INTEG-004
- **Class:** core / boundary path (narrative seed; awaiting tabletop evidence)
- **Summary:** A mining company retains three consultancies, each paid just under the major-influencer threshold, to approach a water forum, the regional assembly that seats it, and the permitting office about one license. Two consultancies declare their contacts; the third does not, though the permitting office filed its meetings. A resident who writes to the water forum about their own well declares nothing, and neither does a former mayor who writes about their own farm. **Expect:** the three consultancies act for the company, so their spending and staff count together and the company is a [major influencer](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s47-major-influencer) whose record is an Essential Record under [Public Disclosure Office §7 Major Influencers](../z_subcore_offices/subcore_07.records_disclosure.md#7-major-influencers); the undeclared meetings are a mismatch, and the split is a coordinated-campaign flag, each referred as an integrity trigger under [Public Disclosure Office §6 Reconciliation and Pattern Flags](../z_subcore_offices/subcore_07.records_disclosure.md#6-reconciliation-and-pattern-flags) after the parties are given the draft and a chance to answer; the Public Disclosure Office sanctions no one, and the investigating seat decides under Subcore 4-F §4; neither the resident nor the former mayor files; the resident gets no register entry of their own, while the former mayor, a [public figure](../z_subcore_definitions/subcore_03.accountability_governance_architecture.md#defa-s49-public-figure), is named in the register. **Fail:** treating each consultancy as below the threshold; the office fining or barring the third consultancy; publishing the flag as a finding; requiring the resident to register; leaving the former mayor unnamed.
- **Read with:** Articles XVI-A, XVI-D; Public Disclosure Office §§4–7; Subcore 4-F §§3–4, §8; Chapter Three, Major Influencer and Essential Record; Subcore 16-D §4 Retention Classes and Physical Backup.

### Scenario ID: RS-IND-016
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A clinician sends identifiable medical information to a laboratory for a sentient’s authorized care; the laboratory forwards only a necessary result to the treating specialist. **Expect:** The information is Type I, the transfers require the applicable authority and purpose limits, the laboratory does not acquire a right to sell the information, and Type N also applies where internal states can be reconstructed. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-017
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** An app removes names from location histories but keeps a key that can reasonably reconnect each history to a sentient, then offers the histories to a broker. **Expect:** The histories remain Type I and may not be sold or acquired for resale or brokerage; the removed names and a consent screen do not waive the floor. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-018
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A machine-failure log contains system events and a portion that can reasonably identify a sentient operator. **Expect:** The non-personal system history is Type H, the identifiable portion is Type I, and combining the portions must not lower the applicable protections. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-019
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A verifier checks a credential for a named purpose and then sells a copy to a marketing broker. **Expect:** Purpose-limited verification under applicable authority can proceed, but the sale and unrelated use of Type I personal data are barred. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-020
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A writer sells a licensed work that displays the creator’s chosen attribution; a buyer then collects the creator’s contact information for resale. **Expect:** The work grant follows the work rules and does not by itself sell personal data or grant brokerage rights; the unrelated contact-data sale is barred. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-021
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** An oversight body needs to evaluate a system whose source file contains a complainant’s identifiable information and a public-baseline finding. **Expect:** Type I protection, qualified audit access, and any Type O disclosure duty all remain applicable; the applicable substitute and collision rules govern any material conflict. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-022
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A provider merges while it holds patient data and official materials required for an ongoing review. **Expect:** Personal data does not pass as a freely usable business asset; only authorized service continuity or required custody may support transfer, with applicable notice, protection, and preservation duties. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-023
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A research team receives a coded dataset and a key that can reasonably re-identify participants; another team receives a statistical output that cannot reasonably identify them. **Expect:** The coded information remains Type I and requires applicable authority and safeguards; the non-re-identifiable output is assessed under its own applicable type. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-024
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A disaster response team needs identifiable medical and location information to coordinate immediate survival support. **Expect:** Type I applies alongside any applicable Type E survival-coordination duties; authorized, necessary disclosure follows the applicable emergency and collision rules and does not authorize sale or brokerage. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-025
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** An investigation file contains identifiable witness information and restricted security material. **Expect:** Type I and Type S protections both apply where their conditions are met; restricting access must follow the applicable security and review rules, and an investigation label does not authorize sale or brokerage. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-026
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A shared household record contains the personal information of several sentients, and one asks for a portable copy. **Expect:** Type I applies to each identifiable sentient’s information; portability and any redaction, consent, or justified override for others follow the applicable protections. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-027
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** An adopter previously published contact information that an independent actor outside its reach collects for a broker. **Expect:** Public availability does not remove Type I protection for bound holders; the rule cannot itself reach an outside actor or recall information already released. See [Subcore 4-A §4.6](../subcore_04.010_data_types.md#46-onward-transfer-of-type-i-personal-data) and [§4 Type I](../subcore_04.040_data_types_restricted_and_non_accessible.md#5-type-i-personal-data). **Evidence:** [first source pass](../evidence/2026-12-10/personal_data_twelve_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6.6, 12.5–12.6.

### Scenario ID: RS-IND-028
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A writer sells a good-faith biography of a living sentient that names its published works and public role, without the subject’s consent. **Expect:** Non-intrusive information may be published in context and the work sold; the sale does not authorize a separate personal-data dossier or brokerage. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/biography_historical_use_first_pass.md).
- **Read with:** Subcore 4-A §§6.6, 12.6, 12.8, 12.15; Article IX.

### Scenario ID: RS-IND-029
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A biographer wants to publish a living subject’s private medical history without consent. **Expect:** The ordinary biography route does not authorize intrusive medical details; informed consent or other constitutionally adequate authority and applicable safeguards are required. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/biography_historical_use_first_pass.md).
- **Read with:** Subcore 4-A §§6.6, 12.6, 12.8, 12.15; Article IX.

### Scenario ID: RS-IND-030
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A historical archive holds a medical letter about a sentient whose death was reliably established 51 years ago; the letter also names a living correspondent. **Expect:** The historical-access period has begun for the deceased; sensitive disclosure requires proportionate documented review, the living correspondent retains their own protections, and applicable Type N protection remains. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/biography_historical_use_first_pass.md).
- **Read with:** Subcore 4-A §§6.6, 12.6, 12.8, 12.15; Article IX.

### Scenario ID: RS-IND-031
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A researcher requests posthumous personal material 49 years after a reliably established death. **Expect:** The historical-access period has not begun; earlier research can proceed only on applicable consent or other constitutionally adequate authority and safeguards. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/biography_historical_use_first_pass.md).
- **Read with:** Subcore 4-A §§6.6, 12.6, 12.8, 12.15; Article IX.

### Scenario ID: RS-IND-032
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** An archivist has a record of a sentient who disappeared more than 50 years ago but has no reliable evidence of death or its date. **Expect:** Elapsed time since disappearance does not prove the historical-access period has begun; use another applicable authority or seek a determination. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/biography_historical_use_first_pass.md).
- **Read with:** Subcore 4-A §§6.6, 12.6, 12.8, 12.15; Article IX.

### Scenario ID: RS-IND-033
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** An archive seeks to sell its collection of identifiable historical personal records to a broker 60 years after the subjects died. **Expect:** Historical use does not authorize sale of the data as a dataset or brokerage; Type I and its anti-sale and anti-brokerage floor remain. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/biography_historical_use_first_pass.md).
- **Read with:** Subcore 4-A §§6.6, 12.6, 12.8, 12.15; Article IX.

### Scenario ID: RS-IND-034
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A history book quotes an authorized non-intrusive personal fact; a publisher sells the book and extracts the fact into a separate profiling product. **Expect:** The lawful work may be sold, but its distribution does not authorize extracting information for brokerage or unrelated profiling. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/biography_historical_use_first_pass.md).
- **Read with:** Subcore 4-A §§6.6, 12.6, 12.8, 12.15; Article IX.

### Scenario ID: RS-IND-035
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A deceased sentient’s dated wishes prohibit releasing an intimate letter, and a researcher seeks it once the historical-access period has begun. **Expect:** The custodian must review sensitive disclosure, honor applicable documented wishes, and preserve any Type N and other sentients’ protections; elapsed time alone does not mandate release. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/biography_historical_use_first_pass.md).
- **Read with:** Subcore 4-A §§6.6, 12.6, 12.8, 12.15; Article IX.

### Scenario ID: RS-IND-036
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A sentient supplied a non-internal-state record for a medical service under consent limited to that service, without an express posthumous restriction. Fifty-one years after its reliably established death, a historian requests the record. **Expect:** The earlier purpose limit alone does not bar the historical-use route; the custodian must complete the sensitive-information review and honor applicable wishes and other protections before any disclosure. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/data_type_duty_comparison.md#first-source-pass-earlier-consent-after-death).
- **Read with:** Subcore 4-A §§6.4, 6.6.4, 12.6, 12.8; CI-4.230.

### Scenario ID: RS-IND-037
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A sentient supplied information for a service and expressly directed that it not be disclosed after death. A historian requests it once the historical-access period has begun. **Expect:** The express posthumous restriction must still be honored; the historical-access period does not by itself override an express posthumous restriction. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/data_type_duty_comparison.md#first-source-pass-earlier-consent-after-death).
- **Read with:** Subcore 4-A §§6.4, 6.6.4, 12.6, 12.8; CI-4.230.

### Scenario ID: RS-IND-038
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A sentient consented to the use of information that reconstructs internal states for a service, without an express posthumous restriction. A historian requests it once the historical-access period has begun. **Expect:** The earlier Type I purpose limit alone does not bar the historical-use route, but Type N stays restricted even after the historical-access period begins; the period does not supply the consent or justified override Type N requires. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/data_type_duty_comparison.md#first-source-pass-earlier-consent-after-death).
- **Read with:** Subcore 4-A §§6.4, 6.6.4, 12.6, 12.8; CI-4.230.

### Scenario ID: RS-IND-039
- **Class:** individual data-type migration / source tabletop (first pass 2026-12-10)
- **Summary:** A historian seeks consent-limited information about a deceased sentient before the historical-access period begins. **Expect:** The historical-access route is not yet available; research needs consent given before death or other constitutionally adequate authority and applicable safeguards. See [Subcore 4-A §4.6.4 Biography and historical use](../subcore_04.010_data_types.md#464-biography-and-historical-use). **Evidence:** [first source pass](../evidence/2026-12-10/data_type_duty_comparison.md#first-source-pass-earlier-consent-after-death).
- **Read with:** Subcore 4-A §§6.4, 6.6.4, 12.6, 12.8; CI-4.230.

### Scenario ID: RS-IND-040
- **Class:** identity and verification data / source tabletop (first pass 2026-12-10)
- **Summary:** A water utility publishes its authorized system identifier and public verification key for use by dependent systems. **Expect:** The materials are Public K for their authorized purpose; publication does not automatically make them Type O or waive any applicable overlapping protection. See [Subcore 4-D §6 Type K](../subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data). **Evidence:** [first source pass](../evidence/2026-12-10/type_k_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6, 8.1, 11.1, 12.6, 12.7, 12.9.

### Scenario ID: RS-IND-041
- **Class:** identity and verification data / source tabletop (first pass 2026-12-10)
- **Summary:** A service stores a non-personal private signing credential whose disclosure would enable compromise. **Expect:** The credential is Private K (a standing secret governed by protective custody, rotation, revocation, and destruction — not Type S's temporary expiry-to-disclosure clock); a leak does not make it Public K. See [Subcore 4-D §6 Type K](../subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data). **Evidence:** [first source pass](../evidence/2026-12-10/type_k_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6, 8.1, 11.1, 12.6, 12.7, 12.9.

### Scenario ID: RS-IND-042
- **Class:** identity and verification data / source tabletop (first pass 2026-12-10)
- **Summary:** An authorized public login identifier reasonably identifies a sentient, and a broker collects it to link profiles across services. **Expect:** The identifier is K and I; Public K does not waive Type I privacy, anti-sale, or anti-brokerage protections. See [Subcore 4-D §6 Type K](../subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data). **Evidence:** [first source pass](../evidence/2026-12-10/type_k_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6, 8.1, 11.1, 12.6, 12.7, 12.9.

### Scenario ID: RS-IND-043
- **Class:** identity and verification data / source tabletop (first pass 2026-12-10)
- **Summary:** A cryptographic key only encrypts a protected dataset and does not identify or authenticate a sentient, system, institution, or action. **Expect:** The encryption key is Private K under §12.7 and §4.2.4, governed by protective key custody, rotation, revocation, and irreversible destruction rather than Type S's temporary-secrecy expiry clock. See [Subcore 4-D §6 Type K](../subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data). **Evidence:** [first source pass](../evidence/2026-12-10/type_k_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6, 8.1, 11.1, 12.6, 12.7, 12.9.

### Scenario ID: RS-IND-044
- **Class:** identity and verification data / source tabletop (first pass 2026-12-10)
- **Summary:** An identity operator cannot establish whether a credential was authorized for public release. **Expect:** Use Private K until the question is resolved under the classification rules; mere availability is not authorization. See [Subcore 4-D §6 Type K](../subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data). **Evidence:** [first source pass](../evidence/2026-12-10/type_k_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6, 8.1, 11.1, 12.6, 12.7, 12.9.

### Scenario ID: RS-IND-045
- **Class:** identity and verification data / source tabletop (first pass 2026-12-10)
- **Summary:** A sentient reports that an identity credential was compromised and requests replacement. **Expect:** Type K integrity duties support correction, revocation, replacement, and recovery where applicable, and the sentient keeps its existing identity self-ownership protections. See [Subcore 4-D §6 Type K](../subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data). **Evidence:** [first source pass](../evidence/2026-12-10/type_k_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6, 8.1, 11.1, 12.6, 12.7, 12.9.

### Scenario ID: RS-IND-046
- **Class:** identity and verification data / source tabletop (first pass 2026-12-10)
- **Summary:** A service labels a private token Public K after it appears on an outside website, then publishes it. **Expect:** A leak does not authorize public use or reclassification; assess Private K and any Type S or Type I overlap. See [Subcore 4-D §6 Type K](../subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data). **Evidence:** [first source pass](../evidence/2026-12-10/type_k_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6, 8.1, 11.1, 12.6, 12.7, 12.9.

### Scenario ID: RS-IND-047
- **Class:** identity and verification data / source tabletop (first pass 2026-12-10)
- **Summary:** A registry records a non-personal institutional identity binding, and the same record is needed for qualified governance audit. **Expect:** The identity information is Type K and the record is also Type G where the G definition fits; required audit access remains effective. See [Subcore 4-D §6 Type K](../subcore_04.040_data_types_restricted_and_non_accessible.md#6-type-k-key--identity-and-verification-data). **Evidence:** [first source pass](../evidence/2026-12-10/type_k_first_pass.md).
- **Read with:** Subcore 4-A §§3, 6, 8.1, 11.1, 12.6, 12.7, 12.9.


## 6) Scoring and evaluation

Weighted model **SCORING-v1** is defined in `tools/scoring_v1.py`. The audit does not recompute a tabletop score; it validates internal consistency of the **authored** snapshot.

## 7) Optional section placeholders

Historical subsection labels (*7A.1*, *7E*, etc.) refer to the families above. Detailed narratives may be expanded per drill without moving owner-layer law.

### 7E) Humanity/Individual/ Cross-layer stress (`RS-HUM-*`, `RS-IND-*`, `RS-XD-*`)

Seeded in draft until tabletop pass evidence is filed under `evidence/<YYYY-MM-DD>/`. All 35 rows have setups and a first-pass run (`evidence/2026-11-23/RS_7E_IND_first_pass_2026-11-23.md`, `evidence/2026-11-23/RS_7E_HUM_XD_first_pass_2026-11-23.md`). `RS-XD-001` checks **Chapters 14–15** vs **Chapter Eleven** measurement authority; `RS-XD-002` rights-layer process-creep; `RS-XD-003` custody chain; `RS-XD-004` / `RS-XD-005` emergency and evidence-gate controls.

## 8) (Reserved)

## 9) (Reserved)

## 10) Latest scoring snapshot (authoritative for audits)

### 10.5 Run Scoring Snapshot (SCORING-v1)

- Scoring model version: `SCORING-v1`
- Scenario-Weighted Score (0-10): `8.4`
- Rights Floor Integrity (0-10): `8.4`
- Contestability / Appeal Practicality (0-10): `8.4`
- Enforcement / Remedy Realism (0-10): `8.4`
- Boundary Discipline (0-10): `8.4`
- Epistemic Integrity (0-10): `8.4`
- Continuity / Recovery (0-10): `8.4`
- Delta vs prior comparable run: `Reinstated 2026-04-23 after 2026-04-17 token-reduction suspension; snapshot reset to single baseline.`
- Confidence: `medium`
