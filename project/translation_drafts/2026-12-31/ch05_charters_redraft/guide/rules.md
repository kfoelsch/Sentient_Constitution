# How to translate these passages

Translate the English source files into the target language yourself. Do not use any web service or translation tool.

You are translating a constitution. It must say exactly what the English says, in natural, plain wording that a fluent adult reader finds easy. Do not follow English word order when the language would say it differently.

1. **Meaning first.** Keep every duty word's strength: must, may, should, may not, only, never, unless. Never drop or add a condition, exception or negation.
2. **Idioms:** give the meaning, not the words. "On paper" means "in name only". "The act stands" means "the act remains valid". "A front" means "a cover for someone else".
3. **Key terms:** read `terms_<lang>.md` in this folder and use those words every time, inflected as the grammar needs. Never use the words in the "Never use" column. "Sentient" covers AI, so never write "person", "human" or "living thing" for it.
   For titles of sections, chapters and defined terms, use the wording in `titles_<lang>.md` in this folder exactly, in headings and in link labels. "Refusing a holder" means refusing to let them take or hold the post. "Reporting" in a list with satire and quotation means news reporting. "Offense" in "offense alone is not harm" means hurt feelings.
4. **Same lines:** the output has exactly the same number of lines as the source, in the same order, with the same blank lines, indentation, `-`, `>`, `#` marks and heading numbers.
5. **Leave these exactly as they are:** `@L1`-style link tokens, `@H`, `@E`, `@S1`, HTML tags, codes such as `CI-6.205 §6`, `S9-B §4`, `XIII-A`, `[O] · [M] · [A] · [C]`, and in a mermaid chart everything except the text in quotes. Links look like `[label](@L3)`: translate the label, keep the token. Move a link within its sentence if the grammar needs it, but keep it on the same line.
6. **Translate everything else**, including headings, link labels, titles in italics and chart text. Keep `**bold**` and `*italic*` around the matching words. Use ordinary digits 0-9.
7. **No notes** or comments in the output files.

Two traps found in later testing:

- **Holder:** the office-holder word is only for a seat, office, or role. A "holder" of a practice license or clearance is a license-holder.
- **"Holding is not enough" in §7.4** means holding a belief, not holding an office. "Others deserve harm, or deserve discriminatory treatment" is one idea: both are things the statement says others deserve.

## How these drafts were made

1. Each link target was replaced by a token before translating and put back by a script afterward.
2. A script compared line counts, tokens, codes, bold marks, and key terms with the English.
3. A separate pass compared each section with the English and fixed errors. The `review_<lang>.md` files list the fixes. Thai was drafted a second time instead, and that draft was reread by the same tool.
4. In the 13 languages drafted last, Claude Opus 5.6 also compared the passages where any checker had found a serious error across all 13.

No fluent person has reviewed any of it.
