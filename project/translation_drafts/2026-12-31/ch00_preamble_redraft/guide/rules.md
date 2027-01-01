# How to translate the Preamble

Translate the English source files into the target language yourself. Do not use any web service or translation tool.

This is the opening of a constitution, and the part most readers meet first. It must say exactly what the English says, in natural, plain, dignified wording that a fluent adult reader finds easy. Do not follow English word order when the language would say it differently.

## Words

The key terms and shared titles are in the [charters guide](../../ch05_charters_redraft/guide/rules.md), in `terms_<lang>.md` and `titles_<lang>.md`. The titles the Preamble adds are in `titles_<lang>.md` in this folder. All are fixed: use them exactly, in headings and in link labels.

## The text

1. **Meaning first.** Keep every duty word's strength: must, may, should, cannot, only, never, unless. Never drop or add a condition, exception or negation.
2. **Figures of speech:** give the meaning if the literal image would puzzle a reader. See the notes below.
3. **Key terms:** use the words in the lists every time, inflected as the grammar needs. Never use the words in the "Never use" column. "Sentient" covers AI, so never write "person", "people", "human" or "living thing" for it. For "whether run by humans, by AI, or by both", humans is correct.
4. **Same lines:** the output has exactly the same number of lines as the source, in the same order, with the same blank lines, indentation, `-`, `>`, `|`, `#` marks and heading numbers.
5. **Leave these exactly as they are:** `@L1`-style link tokens, `@H`, `@E`, `@S1`, HTML tags such as `<a id="...">`, `<br>` and `<br/>`, codes such as `§16.5`, file names, and in the mermaid chart everything except the text in quotes and the arrow labels between `|` marks. Links look like `[label](@L3)`: translate the label, keep the token. Move a link within its sentence if the grammar needs it, but keep it on the same line.
6. **Translate everything else**, including headings, link labels, titles in italics, chart text and arrow labels. Keep `**bold**` and `*italic*` around the matching words. Use ordinary digits 0-9. Write "Chapter Two" as chapter 2 in the wording of the terms file.
7. **No notes** or comments in the output files.

## Notes on meaning

- **The Two Fundamental Questions:** "reward" means give an advantage to, not hand out prizes. "Endure" means go on existing, not put up with suffering. "Unjustifiably" applies to the whole list: harms, misleads, excludes, delays, wastes, and shifts costs or risks. "Delays" and "wastes" are things done to others or to resources, not laziness. The two questions must be parallel, short and quotable.
- **"What pays and what costs":** what brings an advantage and what brings a disadvantage. "If harming others pays" means if it is profitable.
- **"Without turning that complexity into a wall" and "do not outsource it into a wall":** do not make complexity a barrier that shuts sentients out. The second also says: do not push the burden of complexity onto the sentients affected.
- **"Complexity that does no constitutional work"** serves no purpose under this Constitution.
- **"Distributed understanding keeps that real":** understanding spread widely among sentients is what makes this true in practice.
- **"Career or standing liability":** something that damages a career or a standing. "Liability" is not legal liability here. "Standing" uses the fixed word for status.
- **"Being worn down":** exhausted by drawn-out pressure until one gives up.
- **"Metric credit":** being credited in the performance numbers. **"Looking the other way":** pretending not to see. **"Has it backwards":** has it the wrong way round.
- **"Not a payout for every challenge regardless of merit":** no reward for an objection just because it was made.
- **"How hard to look":** how thoroughly to examine.
- **"The four duties ... keep the answers honest":** they make sure the answers are truthful.
- **"How much of a sentient's finite existence can we return to them to spend as they choose?"** "Finite" means limited in time. This is the closing line of its section and should read well.
- **"Inside a Rights Floor that does not move":** protections that may not be lowered.
- **"Consequential roles":** roles whose decisions matter. **"In proportion to the stake"** uses the fixed word for material stake.
- **"Long-horizon":** over the long term. **"Latency":** response delay of a system. **"Headcount":** number of staff.
- **"Survival-floor access":** access to the minimum needed to survive.
- **"Contestability":** the possibility of challenging a decision. **"Captured":** taken over by interests it should be independent of.
- **"Recourse":** a way to get a wrong put right.
- **"Who may govern" and "who has a voice"** are two different questions. Keep them clearly apart everywhere in 3.2. "Governs the authorization of governing authority" means it decides how the power to govern is itself granted.
- **"Forum routing takes over":** the case goes to a forum.
- **"Hold real jobs overseeing those systems":** do real work, with real duties, in overseeing them.

## How these drafts were made

1. Each link target was replaced by a token before translating and put back by a script afterward.
2. A script compared line counts, tokens, codes, bold marks, and key terms with the English.
3. A separate pass compared every line with the English and fixed errors. The `review_<lang>.md` files list the fixes: 11 serious and 204 minor.
4. Claude Opus 5.6 then compared the two questions, the first section, the Tetrad and the aims, sections 2.4 and 3.2, and the lines on reward in all 19 languages. In eight languages, "pay for harm" could be read as paying compensation for harm, so it now says "reward harm". Korean section 3.2 said "manage" where the English says "govern". Portuguese said "likewise" for "conversely". These are fixed and are not in the review files.

No fluent person has reviewed any of it.
