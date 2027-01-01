# Archived doc_architecture move history: moves 3196–3228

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

**Three thousand two hundred and fifteenth move (Create the Public Contracting Chamber, custodian, asked in session, 2026-12-31; changes meaning).** The custodian asked which forum should hear challenges to public contract awards, and chose Integrity with technical members. [Chapter Sixteen §3.5](../core_16.000_forum_families_escalation_timeliness_support.md#35-integrity-forums) now defines a standing Public Contracting Chamber within the Integrity Forums:

- **Reach:** it hears challenges to specifications, bid scores, awards, and awards made without open bidding. Challenges to a past-performance rating keep the default venue.
- **Panel and time:** an expert in the work sits where technical matters are disputed, and a challenge that holds a signing is at least Tier B.
- **Safeguards:** only the chamber lifts the hold, with published reasons. Its panelists do not hear a later exclusion case, and another family hears a challenge where an Integrity Forum is the buyer.

[Subcore 15-A §7.1](../subcore_15.010_forum_intake_default_venue.md#71-cases-that-go-to-integrity-forums) routes these cases to the chamber, and its section 7 is now split into Integrity cases (§7.1) and Technical cases (§7.2) with their rules unchanged. [Public Contracting Office §4.6 and §8](../z_subcore_offices/subcore_07.finance_contracting.md#46-award-and-the-pause-before-signing) name it.

**Three thousand two hundred and sixteenth move (Add safety and risk elimination to public contracts, custodian, asked in session, 2026-12-31; changes meaning).** The custodian asked for safety and risk elimination among the contract incentives, and chose all four proposed rules. [Public Contracting Office §6](../z_subcore_offices/subcore_07.finance_contracting.md#6-incentives-safety-and-change-orders) is retitled *Incentives, Safety, and Change Orders* and split into three parts. The new §6.1.2 says:

- **Remove the risk first:** eliminate a danger at its source where practicable, then reduce it in a stated order.
- **No bonus over a serious safety failure:** good cost and schedule results do not save it.
- **Paid for removing danger:** safety bonuses never depend on low injury counts.
- **Safety never costs the score:** confirmed safety stops and unforeseeable safety changes do not count as delay or overrun, and §6.1.3 now says so.

The ledger's safety entry in §5.1 now also shows serious incidents, dangers removed, and how quickly they were fixed.

**Three thousand two hundred and seventeenth move (Make negligence and gaming cost a contractor its safety score, custodian, asked in session, 2026-12-31; changes meaning).** The custodian kept the rule that acting for safety never costs a contractor its score, and asked that negligence and gaming clearly do. [Public Contracting Office §6.2](../z_subcore_offices/subcore_07.finance_contracting.md#62-safety-and-risk-elimination) now says:

- **Negligence:** a danger the contractor's own negligence caused or made worse counts as its delay and its overrun.
- **Gaming:** the same follows for inventing, exaggerating, hiding, or saving up a danger. The contractor also repays any safety bonus gained that way, and the matter goes to an Integrity Forum.
- **Honest mistakes:** a good-faith stop is neither (added in drafting, so that the rule does not discourage stopping work).

The ledger's safety entry in §5.1 shows verified negligence and gaming, and §6.1.3 follows the same line.

**Three thousand two hundred and eighteenth move (Replace the Google Translate drafts in the charters chapter, custodian, asked in session, 2026-12-31; process record only).** 59 sections of Chapter Five are [redrafted](../project/translation_drafts/2026-12-31/ch05_charters_redraft/README.md) in Russian, Telugu, Thai, Turkish, Urdu, and Vietnamese, using the key-term list, and the drafts they replace are removed from the December 25 batch. Claude Sonnet did the drafting, with Claude Haiku for Vietnamese, after a test of both. **Custodian decision:** delegate translation work to lower-cost models wherever their translations are good enough. The rule is in [AGENTS.md](../AGENTS.md) and [MEMLOG.md](../project/MEMLOG.md), and the [quality scorecard](../project/translation_drafts/TRANSLATION_QUALITY.md) records which model passed for each language. The drafts are unreviewed and unpublished. No published translation or constitutional text changed.

**Three thousand two hundred and nineteenth move (Test public outcome rewards and protect public pay, custodian, asked in session, 2026-12-31).** The Public Compensation Office now weighs the full demands of work with worker participation, checks pay equity and staffing, and tests individual or team rewards for influence, public benefit and gaming before use. It stops harmful accruals pending independent review and protects deferred balances through corrections, missing evidence and changes of custody. Chapter Two §19.1.1 aligns public rewards and settlement with these tests. The Risk and Stewardship Offices use the shared forecast rule so honest reporting maximizes the expected score and a single result cannot decide pay.

**Three thousand two hundred and twentieth move (Let buyers fire contractors who do not perform, custodian, asked in session, 2026-12-31; changes meaning).** The custodian asked for the ability to fire contractors who are not performing, with clear boundaries. [Public Contracting Office §7](../z_subcore_offices/subcore_07.finance_contracting.md#7-managing-the-contract) is split into three parts, and its earlier text is now §6.2.1:

- **When (§6.2.2):** four allowed reasons, and three kinds of reason that are never allowed. A buying body that keeps a failing contractor publishes why.
- **How (§6.2.3):** written notice and a chance to correct, a decision by someone other than the contract manager, and an independent check for Large and Huge contracts. The contractor is paid for good work, the work continues, and only a forum can bar it from bidding.

The reasons, steps, and money terms were set in drafting and are open to the custodian's change. A standing contract now ends early under the same rules (§4.1), and the yearly report counts these cases (§8).

**Three thousand two hundred and twenty-first move (Test lower-cost translation models in 13 languages, custodian, asked in session, 2026-12-31; process record only).** Claude Haiku and Claude Sonnet each translated four hard sections of Chapter Five into the 13 languages not tested before, and a separate pass scored them against the current drafts with the names hidden. The [test record](../project/translation_drafts/2026-12-31/model_test/README.md) and the [quality scorecard](../project/translation_drafts/TRANSLATION_QUALITY.md) say which model to use for each language. The [key-term list](../project/translation_drafts/KEY_TERMS.md) now separates the holder of a license from the holder of an office, and the Telugu and Vietnamese drafts of section 4.5 are corrected to match. No published translation or constitutional text changed.

**Three thousand two hundred and twenty-second move (Fix wrong references and an unclear rule in the charters chapter, custodian, asked in session, 2026-12-31; no change in meaning).** Chapter Five section 1 twice sent disputes about an Institutional Charter to Chapter Twenty-One section 3.3, which is about amendments. It now names Chapter Sixteen section 3.3 (*Institutional Forums*). The same section now names section 6 of CI-6.205, not section 7, for the field template and formation procedure. In Chapter Five sections 7.4 and 7.5 and in Article XIII-B of [Rights Part C](../core_04.020_rights_part_c.md), "that others deserve harm, or discriminatory treatment" now reads "that others deserve harm, or deserve discriminatory treatment", because translators read it two ways. That rule in section 7.4 is also split into a list.

**Three thousand two hundred and twenty-third move (List the contracting office's services and the offices it serves separately, custodian, asked in session, 2026-12-31; reorganization, changes no rule).** [Public Contracting Office §10.1](../z_subcore_offices/subcore_07.finance_contracting.md#101-purchasing-and-supply) named the same services again for each office. It now has one list of what the office does and one of the offices it serves. Any institution could already ask for a standing contract under §4.1, and the templates of §6.1 already covered every material contract.

**Three thousand two hundred and twenty-fourth move (Redraft the charters chapter in 13 languages, custodian, asked in session, 2026-12-31; process record only).** All 68 sections of Chapter Five are [redrafted](../project/translation_drafts/2026-12-31/ch05_charters_redraft/README.md) by Claude Sonnet in the 13 languages that still had the December 25 drafts, using the key-term list. A separate pass compared every section with the English and fixed 14 serious and 197 minor errors. The six earlier languages are updated to match the English corrected in move 3222. The [quality scorecard](../project/translation_drafts/TRANSLATION_QUALITY.md) has the results. The drafts are unreviewed and unpublished. In the English, one stray parenthesis in Chapter Five section 4.6 is removed. No published translation or constitutional meaning changed.

**Three thousand two hundred and twenty-fifth move (Say which contracts the Public Contracting Office covers, custodian, asked in session, 2026-12-31; changes meaning).** The custodian asked for an early list of what is in and out of scope for the office's contracts, and chose to include leases, sales, and concessions. [Public Contracting Office §1](../z_subcore_offices/subcore_07.finance_contracting.md#1-purpose-role-and-scope) now lists both:

- **Covered:** all buying by public institutions, sales and leases of public property, concessions, and private purchases paid for mostly with public money. Subcontracts are covered for ownership, payment, and safety only.
- **Not covered:** public employment, benefits and grants, homes and land given by published rule, work between public institutions, and private contracts. The line on homes and land was added in drafting, so that leases to growers and tenants are not put out to bid.

Section 4 says how sales, leases, and concessions are scored and sized. Section 7.1 drops its lists of services and buyers, which repeated sections 1, 4.1, 5, and 6.1, and keeps the two arrangements that differ.

**Three thousand two hundred and twenty-sixth move (Number the parts of section 1 of the Public Contracting Office, custodian, asked in session, 2026-12-31; reorganization, changes no rule).** From the list of covered contracts on, [Public Contracting Office §1](../z_subcore_offices/subcore_07.finance_contracting.md#1-purpose-role-and-scope) now has numbered subsections: §1.1 Contracts Covered, §1.2 Contracts Not Covered, §1.3 What the Office Does Not Do, and §1.4 Guarantees to Every Sentient.

**Three thousand two hundred and twenty-seventh move (Make firing, low ratings, and exclusion of contractors fit together, custodian, asked in session, 2026-12-31; changes meaning).** The custodian found that the exclusion rules did not fit the new power to fire contractors, and did not cover a firm shut out in practice by its ratings. In [Public Contracting Office](../z_subcore_offices/subcore_07.finance_contracting.md#103-exclusion-and-return):

- **Three results (§7.3.1):** a table says who decides each, what it does, and what it does not do. Private lists of unwelcome contractors are not allowed.
- **Exclusion (§7.3.2, §7.3.3):** three grounds, each verified by a forum, and only where a lesser step would not do. A pattern of firings is one ground, and one firing for poor work is not a pattern.
- **Ratings (new §5.5):** a rating counts only through the published weight, never as a cutoff, and old results fade. A firm that loses every bid because of its rating may ask for a review.

The grounds, the ban on cutoffs, and the fading of old results were set in drafting and are open to the custodian's change.

**Three thousand two hundred and twenty-eighth move (List the contents of the contracting office's yearly report, custodian, asked in session, 2026-12-31; reorganization, changes no rule).** The yearly report in [Public Contracting Office §11](../z_subcore_offices/subcore_07.finance_contracting.md#11-records-audit-and-challenge) was one long sentence. It is now a grouped list with the same items, in its own §8.2. Section 8 is split to hold it: §8.1 Public Trail, §8.2 Yearly Report, and §8.3 Challenge and Sharing.
