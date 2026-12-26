# Archived doc_architecture move history: moves 2481–2487

Archived on 2026-12-26 by `tools/archive_logs.py` (MOVE-LOG-ARCHIVE-01). Links are relative to this folder.

---

**Two thousand four hundred and eighty-first move (Draft Subcore 11-A recency and competency clearance, custodian, asked in session, 2026-12-25, translation drafts only).** Added headings chapter, 1, 2, 3 of [Subcore 11-A recency and competency clearance](../project/translation_drafts/2026-12-25/ch11a_recency_competency_clearance/README.md) in all 19 locales. The tracker records source and draft hashes and remaining coverage. Published translations and rules remain unchanged. Committed.

**Two thousand four hundred and eighty-second move (Draft Subcore 11-A recency and competency clearance, custodian, asked in session, 2026-12-25, translation drafts only).** Added headings 4, 4.1, 4.2, 4.3, 4.4 of [Subcore 11-A recency and competency clearance](../project/translation_drafts/2026-12-25/ch11a_recency_competency_clearance/README.md) in all 19 locales. The tracker records source and draft hashes and remaining coverage. Published translations and rules remain unchanged. Committed.

**Two thousand four hundred and eighty-fifth move (Plain wording in the Protected Characteristics assessment, custodian, asked in session, 2026-12-25, wording only).** The primary assessment of [Def.P-S3.3 Protected Characteristics](../definitions/community_and_fairness.md#defp-s33-protected-characteristics) now says in plain words what intimate-signal gating looks like instead of calling it a "high-salience" risk. It also names the three tests a justification must meet, which the entry already sets, instead of "constitutionally sufficient justification". Translations unchanged.

**Two thousand four hundred and eighty-sixth move (Plain wording for the first three Protected Characteristics checks, custodian, asked in session, 2026-12-25, wording only).** In the primary assessment of [Def.P-S3.3 Protected Characteristics](../definitions/community_and_fairness.md#defp-s33-protected-characteristics), "disparate impact", "pretextual 'neutral' rules", and "proxy discrimination" are now described in plain words that follow [Def.P-S3.2 Protected Characteristic Proxying and Disparate Impact](../definitions/community_and_fairness.md#defp-s32-protected-characteristic-proxying-and-unequal-impact), which the assessment still links. The ten checks are grouped under two labels, *Unfair rules and signals* and *Unjustified treatment*, and the four work items sit under one *work* item there and in *What must hold* (layout only), so these lists leave the STRUCTURE-DENSITY-01 baseline. Translations unchanged.

**Two thousand four hundred and eighty-seventh move (Ban *salience* and *salient*, custodian, asked in session, 2026-12-25, new audit rule).** The two words join the do-not-use list in [lexical_guardrails.json](../tools/architecture/lexical_guardrails.json), and `make lexical-vocabulary-audit` now rejects them (rule `avoid-salience-family`). Existing uses are reworded with no change in meaning:
- **[Def.P-S3.4](../definitions/community_and_fairness.md#defp-s34-protected-intimate-signal-gating-and-article-vii-e-adult-consensual-commercial-sexual-services-and-sexual-exploitation-status-circumvention):** the assessment says "high risk of discrimination and of harm from misused information" and "take special care".
- **CJS-3.120 §9:** the section is renamed *Participation: Attention Integrity and Allocation Terms*, its last entry is *Attention integrity minimum*, and every cite and anchor follows.

Dated records, archives, and translations keep their wording.
