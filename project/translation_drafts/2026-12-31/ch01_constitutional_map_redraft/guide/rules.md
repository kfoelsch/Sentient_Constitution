# How to translate Chapter One

Translate the English source files into the target language yourself. Do not use any web service or translation tool.

This is the chapter that guides readers through a constitution. It must say exactly what the English says, in natural, plain, dignified wording that a fluent adult reader finds easy. Do not follow English word order when the language would say it differently.

## Words

The key terms and shared titles are in the [charters guide](../../ch05_charters_redraft/guide/rules.md), in `terms_<lang>.md` and `titles_<lang>.md`. The [Preamble guide](../../ch00_preamble_redraft/guide/rules.md) adds the Preamble's titles. The titles this chapter adds, and the name of the whole document, are in `titles_<lang>.md` in this folder. All are fixed: use them exactly, in headings and in link labels.

## The text

1. **Meaning first.** Keep every duty word's strength: must, may, should, cannot, only, never, unless. Never drop or add a condition, exception or negation.
2. **Figures of speech:** give the meaning if the literal image would puzzle a reader. See the notes below.
3. **Key terms:** use the words in the lists every time, inflected as the grammar needs. Never use the words in the "Never use" column. "Sentient" covers AI, so never write "person", "people", "human" or "living thing" for it. For "whether run by humans, by AI, or by both", humans is correct.
4. **Same lines:** the output has exactly the same number of lines as the source, in the same order, with the same blank lines, indentation, `-`, `>`, `|`, `#` marks and heading numbers.
5. **Leave these exactly as they are:** `@L1`-style link tokens, `@H`, `@E`, `@S1`, HTML tags such as `<a id="...">`, `<br>` and `<br/>`, codes such as `§16.5`, file names, and in the mermaid chart everything except the text in quotes and the arrow labels between `|` marks. Links look like `[label](@L3)`: translate the label, keep the token. Move a link within its sentence if the grammar needs it, but keep it on the same line.
6. **Translate everything else**, including headings, link labels, titles in italics, chart text and arrow labels. Keep `**bold**` and `*italic*` around the matching words. Use ordinary digits 0-9. Write "Chapter Two" as chapter 2 in the wording of the terms file.
7. **No notes** or comments in the output files.

## Notes on meaning

- **"Owns", "owner", "owner register":** the chapter that is the home of a subject and responsible for its rules. Never ownership of property. "What it owns" and "What it produces" are labels repeated many times: always translate them the same way.
- **"Map":** an overview that guides the reader. **"Homes":** the places where the rules live. **"Legs" of the Tetrad:** its four duties.
- **"Pipeline", "chain":** steps that follow one another. **"Clocks", "windows":** time limits. **"Gate", "gated pathway":** something open only when conditions are met. **"Hooks":** points that connect to another rule.
- **"Seat":** a role to fill, with the fixed word. **"Hear challenges":** receive and review objections.
- **"Binding":** legally binding. **"Binds as that chapter does":** has the same force as that chapter. **"Implement, not narrow":** carry out, without making smaller.
- **"Quietly", "silently":** without saying so openly. **"On paper":** in name only. **"Hollow", "hollow out":** leave the form and remove the substance. **"Drift":** gradual, unnoticed change away from the source.
- **"Three tiers" of text:** core, subcore, and adopted corpora. **"Dictionary":** the chapter of definitions. **"Shared grammar":** shared rules for how definitions are built. **"Definition stack":** the ordered set of definitions. **"Redefinition games":** tricks that change what a word means.
- **"Planet-first reading":** reading in an order that starts with the protection of the planet.
- **"Help and harm":** good done and harm done. They are recorded on two separate tracks and never combined into one net score. "Net score" means one total after subtracting.
- **"Standing":** the recorded status, with the fixed word. The one exception is "Sentients with standing must be able to challenge the result" in `9.md`: there it means sentients entitled to bring a challenge.
- **"Nature", "size", "slot":** three parts of a classification: what kind, how large, and which position on the scale.
- **"Pass":** one round of evaluation. **"Record span":** the period the record covers. **"Run":** carry out.
- **"Captured forum":** taken over by interests it should be independent of. **"Sole final home for a claim against itself":** the only and last place to decide a claim against itself.
- **"Material", "materially":** important enough to matter, with the fixed word.
- **"Merged hosting":** one body holding several seats. **"Wrong-seat routing":** what happens when a matter reaches the wrong seat. **"Substitute route":** who takes over when a seat cannot act.
- **"Remedy does not die in delay":** delay must not make the remedy useless.
- **"Mirroring the system classification alphabet":** using the same letters as the classes of systems. Keep the letters A/B/C/L/P.
- **"Surrender-pressure ladder", "non-lethal-first force ladder":** ordered steps of growing pressure to surrender, and ordered steps of force that begin with non-lethal means.
- **"Public draw":** choosing by lot in public. **"Majorities":** voting majorities. **"Executive":** the executive body of government. **"Typed emergencies":** emergencies of defined kinds.
- **"Of its own force":** merely by existing. **"Supremacy within its valid source, adoption, and governance-layer scope":** it ranks first only inside that scope. **"Without silent subordination":** without being placed under another legal order unnoticed.
- **"Pins editions":** fixes exactly which edition applies. **"Custody chain":** the unbroken record of who has kept the text. **"Cite":** a reference to a provision.
- **"Recusal":** a panel member stepping aside because of a conflict of interest.
- **ACMD** stays as letters. In the chart in `8.1.md`, `subgraph Q` and `direction LR` stay as they are, and the text in square brackets and quotes is translated.

## How these drafts were made

1. Each link target was replaced by a token before translating and put back by a script afterward.
2. A script compared line counts, tokens, codes, bold marks, and key terms with the English.
3. A separate pass compared every line with the English and fixed errors. The `review_<lang>.md` files list the fixes: 25 serious and 258 minor.
4. Claude Opus 5.6 then compared key lines and the seat chart in section 7.1 across all 19 languages, and fixed these problems, which are not in the review files:
   - The name of the whole document differed between chapters in 11 languages. It now has one wording in each language, here and in the Preamble and charters drafts.
   - In 14 languages, "apply the prohibited combinations" in section 8.2 could be read as an instruction to use them. It now says to apply the prohibitions.
   - In 15 languages, "merged hosting" was translated word for word and did not show that one office holds more than one seat. It now says so, here and in the charters drafts.
   - In four languages, section 8 did not say clearly that Chapter Fourteen decides the misconduct designation.

No fluent person has reviewed any of it.
