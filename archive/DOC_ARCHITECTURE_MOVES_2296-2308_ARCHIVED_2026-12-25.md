# Archived doc_architecture move history: moves 2296–2308

Archived on 2026-12-25 by `tools/archive_logs.py` (MOVE-LOG-ARCHIVE-01). Links are relative to this folder.

---

**Two thousand two hundred and ninety-sixth move (Define Environmental Stress Share and stop the bare noun "share", custodian, asked in session, 2026-12-24).** The custodian asked for a Chapter Three definition of environmental stress share, a clearer sentence about small and large sources in Subcore 8-A, and a script rule against bare "share":

- **Definition:** [Def.C-S4.4 Environmental Stress Share](../definitions/ecology_and_sustainability.md#defc-s44-environmental-stress-share) is new. Entries in a topic group run alphabetically, so Intergenerational Responsibility is now Def.C-S4.5 and Sustainability is Def.C-S4.6, and links to both were updated. It states the rules of moves 2291, 2293, and 2294 in one place and adds none. Article I-D, Subcore 2-A §3.3, Subcore 8-A §4.1, Subcore 18-A §4.7, CS-8.305, and the ecology materiality row now use the term.
- **Sentence:** [Subcore 8-A §4.1 Risk Line](../subcore_08.010_system_classification.md#41-risk-line) now says that the figure is added to the System's other yearly LEQU at risk, that a System whose total stays below the Class L band can remain Class P, and that one whose total reaches a higher band is at least that system class.
- **Script rule:** `avoid-bare-share` in `tools/lexical_vocabulary_audit.py` rejects the noun after a determiner, a possessive, or a generic word unless the sentence says what it is a share of. The verb, "share of", "share in", and qualified compounds stay. The remaining bare uses across the project were qualified without changing any rule.

**Two thousand three hundred and third move (Widen Dep-C to broad dependency, custodian, chosen on a decision card, 2026-12-24).** [Subcore 8-A §5.3 Class C](../subcore_08.010_system_classification.md#53-class-c-wide-impact-non-critical-systems) has a route for reliance that is broad, durable, and hard to replace, but no dependency type described that reliance unless the system also coordinated others. The custodian chose to widen Dep-C:

- **Definition:** Dep-C is now *Broad dependency*, in place of *Coordination dependency*. It covers systems that shape coordination, as before, and broad and durable reliance on any other system, where dependents can keep their core function without it.
- **Effect:** a component that others rely on this way does not qualify for lighter duties under CS-8.305, which allows them only at Dep-L or Dep-P.
- **Labels:** four places glossed Class C as *coordination dependency*, which is a dependency type and not a system class. They now say *wide-impact, non-critical*, the title of Class C since move 2297. CF-16.405 §8 glossed Class A and Class B the same way, and now uses their titles too.

**Two thousand three hundred and fourth move (Split the Subcore 8-A §7.1 duties table into one plain section per system class, custodian, asked in session, 2026-12-24, wording only).** The custodian said that the tables in Subcore 8-A §7 were not readable. [Subcore 8-A §7.1](../subcore_08.010_system_classification.md#71-duties-by-system-class) is now *Duties by System Class*, in place of *Scaled-Duties Intensity*:

- **Summary table:** the same duties and system classes, with a few words in each cell. The sections govern.
- **One section per system class:** §7.1.1 to §7.1.5 state every duty of the old table in plain sentences, under the same four headings: overall standard, openness, checks and stepping in, and failure and recovery.
- **Said once:** sources that apply to every system class are listed once after the summary.
- **Matching text:** links to the old title were updated, and CS-8.305 now speaks of the duties of a system class and not of a table column.

No duty changed.

**Two thousand three hundred and seventh move (Test the class duties in SAC and IAC, custodian, chosen on a decision card, 2026-12-24).** Certification tested some of the duties in [Subcore 8-A §7](../subcore_08.010_system_classification.md#7-duties-for-each-system-class) and said nothing of others, such as process monitoring. The custodian chose to add tests to both certifications and to leave the duties where they are:

- **System Alignment Certification:** a new [Subcore 8-B §4.5](../subcore_08.020_system_alignment_certification_evaluation.md#45-duties-for-the-systems-class) always runs. It tests each duty in operation, points to the tests that already exist, and makes a duty that exists only on paper a certification defect. Its findings go on the System Certification Record (Subcore 8-E §3.2).
- **Institutional Alignment Certification:** [item 8 of Subcore 9-A §4](../subcore_09.010_institution_class_evaluation_items.md#4-the-eight-evaluation-items) now also tests the monitoring of the Institution's own processes under Subcore 2-A and, where it is a Critical System Steward, its duties under CS-20.305. The Institutional Certification Record already carries the findings of all eight items.
- **Matching text:** the process chart, the sub-phase table, the CS-8.315 run sheet, and the pointers in Subcores 8-A and 2-A name the new evaluation.

**Two thousand three hundred and eighth move (Repair Chapter Four draft links, custodian, asked in session, 2026-12-24, translation cleanup only).** Restored the explicit Subcore 8-B §6 link in the [Article VI-D drafts](../project/translation_drafts/2026-12-17/ch04_rights_floor/core_04_010_rights_part_b/article-vi-d-accessibility/ar.md), corrected the Truth O link target in six [Article XVII-C drafts](../project/translation_drafts/2026-12-17/ch04_rights_floor/core_04_030_rights_part_d/article-xvii-c-prohibition-of-false-trust-and-misleading-reliance/ar.md), and repaired the Japanese [Article XI-A](../project/translation_drafts/2026-12-17/ch04_rights_floor/core_04_020_rights_part_c/article-xi-a-freedom-of-conscience-religion-and-comparable-worldview/ja.md) link delimiter. Updated the tracker hashes. No rule changed. Committed.
