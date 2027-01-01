# How to translate Chapter Two

Translate the English source into the target language yourself. Do not use any web service or translation tool.

This is the chapter of values and principles in a constitution. It must say exactly what the English says, in natural, plain, dignified wording that a fluent adult reader finds easy. Do not follow English word order when the language would say it differently.

## Words

The key terms and shared titles are in the [charters guide](../../ch05_charters_redraft/guide/rules.md), in `terms_<lang>.md` and `titles_<lang>.md`. The [Preamble](../../ch00_preamble_redraft/guide/rules.md) and [Chapter One](../../ch01_constitutional_map_redraft/guide/rules.md) guides add theirs. The titles that Chapter Two adds are in `titles_<lang>.md` in this folder, for all six parts. All are fixed: use them exactly, in headings and in link labels.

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
- **"Help and harm":** good done and harm done. They are recorded on two separate tracks and never combined into one net score. "Net score" means one total after subtracting.
- **"Standing":** the recorded status, with the fixed word. The one exception is "Sentients with standing must be able to challenge the result" in Chapter One: there it means sentients entitled to bring a challenge.
- **"Nature", "size", "slot":** three parts of a classification: what kind, how large, and which position on the scale.
- **"Pass":** one round of evaluation. **"Record span":** the period the record covers. **"Run":** carry out.
- **"Captured forum":** taken over by interests it should be independent of. **"Sole final home for a claim against itself":** the only and last place to decide a claim against itself.
- **"Material", "materially":** important enough to matter, with the fixed word.
- **"Merged hosting":** one body holding several seats. **"Wrong-seat routing":** what happens when a matter reaches the wrong seat. **"Substitute route":** who takes over when a seat cannot act.
- **"Remedy does not die in delay":** delay must not make the remedy useless.
- **"Of its own force":** merely by existing. **"Supremacy within its valid source, adoption, and governance-layer scope":** it ranks first only inside that scope. **"Without silent subordination":** without being placed under another legal order unnoticed.
- **"Pins editions":** fixes exactly which edition applies. **"Custody chain":** the unbroken record of who has kept the text. **"Cite":** a reference to a provision.
- **"Recusal":** a panel member stepping aside because of a conflict of interest.

## Tokens in this chapter

- `@A1` stands for an anchor and `@G1` or `@G4-26` for a block of lines that a script fills in. Keep each exactly as it is, alone on its line if it is so in the source.
- Keep `[label](@L1)` links, `@H`, `@E`, `<details>` and the mermaid code as they are. In mermaid, translate only the text inside quotes and `|arrow labels|`.
- Table rows keep the same number of `|` marks.
- Labels of bare numbers, such as `[XVII](@L21)`, stay. "Article VI" uses the word for Article in the terms file, with the Roman numeral. "Def.P-S1.2" and "S8-B" stay as they are.
- A bracket such as `(20.000)` is a file number and stays.

## Notes on meaning, this part

- **"Flourishing and Continuity aim" / "the Flourishing aim"** (chapter, §2, §3): "Flourishing" and "Continuity" are the names of the Constitution's two aims (goals). "Continuity" means lasting over the long term (stability, sustainability, resilience, ecology), not "carrying on reading" or "uninterrupted sequence".
- **"bounded freedom" / "Freedom (Bounded Agency)"** (chapter, §7): freedom with limits. "Agency" is the capacity to choose and act; never a bureau or organization.
- **"trump card"** (chapter guide, item 6): something that automatically beats every other consideration. Shared-system capacity does not.
- **"It straddles the two aims"** (chapter guide, item 6): "It" is Shared-System Capacity. It belongs to both aims: a means to Flourishing and the substance (actual content) of Continuity.
- **"contestable" / "keeps that capacity contestable"** (chapter guide, §11, §7.3): open to challenge; for markets, open to rivals so no one can lock in control. Not "disputed" or "doubtful".
- **"rewards must not hollow the legs"** (chapter guide table): rewards must not empty the four Tetrad duties of real substance. "Legs" are those duties.
- **"records made by the act, so inspection has something to inspect" / "the act makes its own Act Record"** (chapter guide): doing the action itself produces the record. "Act" means a deed, not a law.
- **"Two axes, not a conflict"** (chapter guide): two separate dimensions (what is pursued; how it stays legitimate). Not two opposing sides; "axes" is not the tool.
- **"floor" / "hard floors" / "Rights Floor"** (§2.1, §3.3, §4): a minimum that may never be gone below. Never a storey or ground surface. "Hard floors, not tradeoffs to optimize away" means they cannot be given up to gain something else.
- **"Colors are reusable visual cues"** (§2 caption): the colors only help the eye and recur across diagrams; they do not rank anything.
- **"proxy metric" / "a metric that has drifted from what actually matters"** (§3): a stand-in number used in place of the real goal, which has stopped tracking it. "Proxy" is not a network server or a person voting for another.
- **"not ... satisfied by chasing a proxy metric, nor available as a cover for cutting corners"** (§3): both are denied. Hitting the number does not fulfil the purpose, and the purpose cannot be used as an excuse to weaken Safety, Truth or rights.
- **"token voice"** (§3): a merely symbolic say with no real effect. Not a digital token or voice token.
- **"A door that is open only on paper"** (§3.1.1): an opportunity that exists formally but cannot really be used.
- **"scoreboard tricks" / "scoreboard effects"** (§3.1): manipulating the displayed numbers or rankings so a system looks good. Nothing to do with sport.
- **"carried through"** (§3.1.3, §7.3): "rules are carried through Chapter Three" means they are set out and applied there.
- **"Present Capability" / "Judge present capability"** (§3.1.5): what the sentient is able to do now. "Present" is "current", not "to show". The heading "Judge" is an instruction to assess.
- **"Proactive Help" / "outreach"** (§3.1.5): help offered without waiting to be asked; "outreach" is the system making contact with the sentient.
- **"The decision stays theirs and returns to them"** (§3.1.5): the sentient's decision. Any substitute decision-making ends, and control goes back to the sentient, as soon as they can decide.
- **"A sentient's Rights Floor does not shrink because their capability has"** (§3.1.5): ...because their capability has shrunk. Minimum rights stay the same.
- **"Wanting something is not a free pass"** (§3.2.3): a wish does not automatically entitle anyone; it is still weighed like other claims.
- **"reputation laundering"** (§3.2.7): cleaning up a wrongdoer's bad reputation. Also "post-hoc promotion" is promotion given after the events, and "patronage" is favors from the powerful, not customer business.
- **"No advantage may be granted ... because they"** (§3.2.7): the ban is on advantages given for the wrongdoing itself (committing, hiding, retaliating). Helping victims and honest reporters is not covered (see §3.2.5).
- **"retaliated against someone for reporting it" / "retaliating over"** (§3.2.7): punishing someone who reported; "reporting" is disclosing wrongdoing, not journalism.
- **"you don't run sentients through humiliation"** (§3.3): you must not subject them to it. "Run through" does not mean stab or review; "you" is anyone exercising authority.
- **"Not prohibited merely for being hard"** (§3.3): a measure is not banned just because it is harsh or unpleasant. "Hard" is not "difficult to do".
- **"to chill participation"** (§3.3): to discourage people through fear from taking part. Not to cool or relax.
- **"Fear caused by a process bounded by necessity and proportionality is not prohibited"** (§3.3): such fear is allowed, but only with the further conditions that follow (no further than the purpose requires, plainly stated, open to challenge).
- **"even when the gamble pays off" / "in risk's name"** (§4.1): putting others at unaccepted risk is wrong even if nothing bad results. "In risk's name" means using risk as the stated justification.
- **"Speculative worry without that assessment is not a risk"** (§4.1.1): an unassessed guess does not count as risk; this does not say that uncertain risks are ignored.
- **"It may restrict nothing else"** (§4.1.1): "It" is the Public Inspection Office; apart from halting one immediate danger, it has no power to restrict.
- **"which by itself requires nothing"** (§4.1.1): the Public Risk Office's risk finding alone imposes no license or clearance; a license "may be required only" on the basis of such a finding, by some other rule.
- **"a halt is allowed only while a credible risk ... has not been answered"** (§4.1.2): "answered" means dealt with or adequately addressed, not "replied to". Once addressed, the halt must end.
- **"accepts for themselves alone ... is theirs to take"** (§4.1.4): a risk affecting only that sentient is their own choice. The exceptions (developing sentient, lacking capacity, others exposed) remove that freedom.
- **"a system fails when ... goes unrewarded or is penalized, and when ... pays"** (§4.1.5): two failures: reporting or reducing risk is not rewarded (or is punished); and exposing others to risk is profitable. "Pays" means "is profitable".
- **"treat evidence like evidence"** (§5.1): handle it honestly and rigorously, not as decoration or a tool for a chosen conclusion.
- **"Told once confident" / "May wait" / "The wait never hides that it was used"** (§5.1): the existence of a security weakness is disclosed as soon as the facts are reliable; only exploit-helping details may be delayed; after fixing, everything is published, including whether anyone exploited it ("used" = exploited).
- **"Complexity-as-Defeat" / "to defeat audit, contest, or correction"** (§5.2.4): using complexity to make checking, challenging or fixing impossible. "Defeat" = frustrate; "contest" = a challenge, not a competition; "layering" = piling up layers (not money laundering).
- **"not a remedy that exists only on paper" / "worn down into giving up" / "Borne by those responsible"** (§6.1): a remedy in name only; a sentient exhausted until they abandon the claim; the cost is paid by the responsible parties.
- **"take it or leave it"** (§7): a choice with no real alternative for someone who depends on the system.
- **"pay off anti-constitutional conduct"** (§7): reward or compensate people for such conduct (like a bribe or payout). Not "repay a debt" or "succeed".
- **"cannot chop ... into separate boxes"** (§7.2): you may not split linked questions and judge each alone so that formalities look fine but collective action is defeated. "Box" is a category.
- **"when the questions they cover travel together"** (§7.2): when those questions arise together in the same case. "Compartments" (same section) names the forbidden splitting into four "framings" (ways of classifying the matter).
- **"No ordinary-consent import" / "Admission scope"** (§7.4): "Admission scope" is the set of cases this subsection applies to (not entry fees or confessing). Its strict discipline is not carried over into ordinary consent, privacy, etc., although the Chapter Three definitions remain usable there.
- **"Speech is not a loophole" / "Expression is not a shield for conduct"** (§7.5): calling something speech does not let harm escape the rules.

## How these drafts were made

1. Each link target was replaced by a token before translating and put back by a script afterward. The script also built the lists made only of links, from the fixed titles.
2. A script compared line counts, tokens, codes, bold marks, and key terms with the English.
3. A separate pass compared every line with the English and fixed errors. The `review_<lang>.md` files list the fixes: 27 serious and 374 minor.
4. Claude Opus 5.6 then compared key lines across all 19 languages and fixed these problems, which are not in the review files:
   - In 13 languages, "contestable markets" did not say plainly that the markets are open to competitors. Japanese said "markets that can be litigated". It now says so.
   - In five languages, the title "Communication Confidence" read as trust in, or confidentiality of, communications. It means being sure enough to report.
   - In Korean, section 7.3 said that a system which punishes disagreement can no longer object. It now says that no one can challenge such a system.
   - In Vietnamese and Chinese, the title "Engaging Risk" read as accepting risk. It is reworded here and in the Preamble drafts.

No fluent person has reviewed any of it.
