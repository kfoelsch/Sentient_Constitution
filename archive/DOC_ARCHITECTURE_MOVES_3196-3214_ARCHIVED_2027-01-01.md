# Archived doc_architecture move history: moves 3196–3214

Archived on 2027-01-01 by `tools/archive_logs.py` (MOVE-LOG-ARCHIVE-01). Links are relative to this folder.

---

**Three thousand one hundred and ninety-sixth move (Charge rent by the workday in Subcore 4-I §4.2, Claude Code, asked in session, 2026-12-30; changes meaning).** `subcore_04.090_civil_calendar.md` §4.2 (*Civil Months*) now charges rent for a home as a daily rate on standard workdays only, `1/192` of the yearly rent for each, so rent falls with an hourly worker's pay in the third civil month of a quarter, which has `12` workdays instead of `18` (custodian's choice of three methods). Rest days, holidays, and Leap Weeks add no rent, and a stay agreed for less than one civil quarter may be charged by the calendar day. Added a pointer in the Public Housing Office file (`z_subcore_offices/subcore_07.living_housing.md`, wiring only) and refreshed the AI indexes. Subcore 4-I stays unsigned until the custodian renews it.

**Three thousand two hundred and tenth move (Add Large and Huge tiers for public contracts, sized in LEQU, custodian, asked in session, 2026-12-31; changes meaning).** [Public Contracting Office §4.2 Materiality Tiers](../z_subcore_offices/subcore_07.finance_contracting.md#42-materiality-tiers) had one threshold, set by the office, and three tiers. It now has four size tiers:

- **Sizing:** a purchase is sized by its cost or its yearly risk to others, whichever is higher, both in LEQU (custodian decision). The lines are 1/125, 1, and 25 LEQU, on the bands of Subcore 10-D §8. Related purchases are added together.
- **New duties:** every material contract needs an independent review before award. Large and Huge contracts add a second review, public comment, and payment in stages (custodian decision: each level of review applies one tier lower than first drafted). Past performance counts for more at each tier.
- **New firms:** §5 lets verified private work or an experienced partner stand in for a public score in the top two tiers, so the heavier weight does not shut them out.
- **Emergencies:** these stay a separate route, now §4.2.3.
- **Matching edits:** Subcore 10-D §3.2 and Subcore 2-A §3.4 limit what LEQU may be used for, and each now allows this use. The Public Audit Office's audits (§7.2) and the yearly report (§8) cover the tiers.

**Three thousand two hundred and eleventh move (Split the contractor ledger section into numbered subsections, custodian, asked in session, 2026-12-31; structure only).** [Public Contracting Office §5 Past-Performance Ledger and New-Entrant Fairness](../z_subcore_offices/subcore_07.finance_contracting.md#5-past-performance-ledger-and-new-entrant-fairness) is now §5.1 Cost and Quality History, §5.2 Real Owners and Renamed Firms, §5.3 New-Entrant Fairness, and §5.4 Right to Respond and Challenge, each with a plain-terms line. §4.2.2 now cites §5.3. No duty changes, and citations to §5 still work.

**Three thousand two hundred and twelfth move (Add a translation quality scorecard, custodian, asked in session, 2026-12-31; process record only).** New [translation quality scorecard](../project/translation_drafts/TRANSLATION_QUALITY.md) records the tool behind each translation batch, a first quality grade for each of the 19 languages, known holes, and next steps, with a log for tracking changes. The [progress ledger](../project/translation_drafts/TRANSLATION_PROGRESS.md) links to it. No translation or constitutional text changed.

**Three thousand two hundred and thirteenth move (Add ten contracting practices from a review of systems elsewhere, custodian, asked in session, 2026-12-31; changes meaning).** The custodian chose all ten additions from a comparison with international standards and national systems. [Public Contracting Office](../z_subcore_offices/subcore_07.finance_contracting.md#public-contracting-office) gains these duties:

- **Before bidding (§4.3, §4.4):** published plans and the buyer's own estimate, compared with past projects for Large and Huge contracts. Open bidding may be skipped for three reasons only.
- **Before signing (§4.5, §4.6):** checks on very low bids, single bidders, and signs of collusion. A pause of 12 workdays on the civil calendar follows the award (custodian decision), and a challenge filed in that time holds the signing.
- **Huge contracts (§4.2.2):** civic monitors, chosen by lot.
- **After signing (§6.2 to §6.4):** a named manager and published measures, payment within 30 days down the chain, and plans for a contractor's failure.
- **Exclusion and buyers (§7.3, §7.4):** a published way back after a forum excludes a firm, and training for buyers matched to contract size.

The defaults of 10%, 30 days, and three measures were set in drafting and are open to the custodian's change. Section 6 is retitled *Contract Management and Performance Incentives*, and its earlier text is now §6.1.

**Three thousand two hundred and fourteenth move (Add a key-term list for the translations, custodian, asked in session, 2026-12-31; process record only).** New [key-term list](../project/translation_drafts/KEY_TERMS.md) gives one working word per language for 25 terms, with words to avoid, generated from [key_terms.json](../project/translation_drafts/key_terms.json). New `tools/translation_terms.py` counts how often drafts that match the current English use the chosen words (`make translation-terms`, `make translation-terms-update`). The words are drafting choices that no fluent reader has confirmed, and 30 are marked to ask about first. The [quality scorecard](../project/translation_drafts/TRANSLATION_QUALITY.md) and [progress ledger](../project/translation_drafts/TRANSLATION_PROGRESS.md) link to the list. `translation_remap.py` gains a helper that also returns each section's text. No translation, glossary, or constitutional text changed.
