# Archived doc_architecture move history: moves 2296–2296

Archived on 2026-12-25 by `tools/archive_logs.py` (MOVE-LOG-ARCHIVE-01). Links are relative to this folder.

---

**Two thousand two hundred and ninety-sixth move (Define Environmental Stress Share and stop the bare noun "share", custodian, asked in session, 2026-12-24).** The custodian asked for a Chapter Three definition of environmental stress share, a clearer sentence about small and large sources in Subcore 8-A, and a script rule against bare "share":

- **Definition:** [Def.C-S4.4 Environmental Stress Share](../definitions/ecology_and_sustainability.md#defc-s44-environmental-stress-share) is new. Entries in a topic group run alphabetically, so Intergenerational Responsibility is now Def.C-S4.5 and Sustainability is Def.C-S4.6, and links to both were updated. It states the rules of moves 2291, 2293, and 2294 in one place and adds none. Article I-D, Subcore 2-A §3.3, Subcore 8-A §4.1, Subcore 18-A §4.7, CS-8.305, and the ecology materiality row now use the term.
- **Sentence:** [Subcore 8-A §4.1 Risk Line](../subcore_08.010_system_classification.md#41-risk-line) now says that the figure is added to the System's other yearly LEQU at risk, that a System whose total stays below the Class L band can remain Class P, and that one whose total reaches a higher band is at least that system class.
- **Script rule:** `avoid-bare-share` in `tools/lexical_vocabulary_audit.py` rejects the noun after a determiner, a possessive, or a generic word unless the sentence says what it is a share of. The verb, "share of", "share in", and qualified compounds stay. The remaining bare uses across the project were qualified without changing any rule.
