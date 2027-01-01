# Translation quality scorecard

**Baseline: 2026-12-31.** This page records which tool made each translation, how good it is, and what to do next. Update it whenever a batch is drafted, a tool changes, or a reader reviews something. For how much is translated, see the [status report](TRANSLATION_STATUS.md).

## In short

- **No language has one tool.** All 19 were done together, batch by batch. Quality follows the batch more than the language.
- **The Google Translate text is out of the drafts.** Six languages had it in the charters chapter: Russian, Telugu, Thai, Turkish, Urdu, and Vietnamese. On 2026-12-31 all 59 affected sections were [redrafted](2026-12-31/ch05_charters_redraft/README.md). The published pages still show the old text, because publishing is paused.
- **The charters chapter is fully redrafted in all 19 languages.** On 2026-12-31 Claude redrafted all 68 sections with one key-term list. The grades below still describe the other December drafts, which are older and use mixed terms.
- **The Preamble is fully drafted in all 19 languages.** On 2027-01-01 Claude [drafted all 12 sections](2026-12-31/ch00_preamble_redraft/README.md) with the same key-term list.
- **Chapter Two, Part A is drafted in all 19 languages.** On 2027-01-01 Claude [drafted all 43 sections](2026-12-31/ch02_part_a_purpose_and_flourishing/README.md). Parts B to F are next.
- **Chapter One is fully drafted in all 19 languages.** On 2027-01-01 Claude [drafted all 21 sections](2026-12-31/ch01_constitutional_map_redraft/README.md).
- **The biggest problem in almost every language is key terms.** The word for "sentient" changes from section to section. In Hindi, Telugu, Thai, and Chinese it sometimes becomes "living thing" or "life", which would leave out AI.
- **Nothing has been reviewed by a fluent reader.** Of the 855 published entries in the review manifest, none are reviewed and none match the current English.

## Scorecard by language

Grades are for the newest drafts (December 2026). **Good** means the meaning held in the samples and it read naturally. **Fair** means understandable, with errors that matter. **Poor** means parts are wrong or unreadable. **Term match** is the rough share of places where the draft used the word its own glossary calls for.

| Language | December drafts | Google Translate passages | Term match | Main problem found | Fluent review |
| --- | --- | --- | ---: | --- | --- |
| Spanish (`es`) | Good | — | 55% | Mostly uses *sintiente*; the glossary says *senciente* | None |
| French (`fr`) | Good | — | 62% | Alternates *être sensible* and *sentient* | None |
| Portuguese (Brazil) (`pt`) | Good | — | 71% | Best term match. Mixes *foro* and *fórum* | None |
| Arabic (`ar`) | Good | — | 49% | Several forms for "sentient"; reads clearly | None |
| Tamil (`ta`) | Good | — | 69% | Uses other words for "sentient" and "Rights Floor" than the glossary | None |
| Indonesian (`id`) | Good | — | 48% | Four different terms for "sentient" | None |
| Persian (`fa`) | Good | — | 37% | Repeated a title twice in one sample; four terms for "sentient" | None |
| Marathi (`mr`) | Good | — | 51% | Three main terms for "sentient" | None |
| Bengali (`bn`) | Good | — | 30% | Uses *forum* as a loanword; the glossary says *mancha* | None |
| Vietnamese (`vi`) | Good | Replaced in drafts | 48% | "Contest seat" became "election seat"; "stay the action" became "remain" | None |
| Turkish (`tr`) | Fair | Replaced in drafts | 39% | "Reporters" (of wrongdoing) became "journalists"; "contest seat" became "competition seat" | None |
| Urdu (`ur`) | Fair | Replaced in drafts | 38% | "The route that lock states" became "locks the states"; four terms for "sentient" | None |
| Japanese (`ja`) | Fair | — | 43% | "Sentient" often becomes plain "subject" (*shutai*), which loses the meaning | None |
| Korean (`ko`) | Fair | — | 39% | "Sentient" sometimes becomes plain "being"; the English word "lock" left in | None |
| Russian (`ru`) | Fair | Replaced in drafts | 41% | "Sentient" often becomes plain "being"; "contest seat" became "venue of the competition" | None |
| Chinese (Simplified) (`zh`) | Fair | — | 30% | "Forum" is usually *luntan* (as in internet forum); the glossary says *pingyisuo*. "Sentient" sometimes becomes "living subject" | None |
| Hindi (`hi`) | Fair | See note | 49% | "Sentient" often becomes *sajiv*, "living thing", which would leave out AI | None |
| Telugu (`te`) | Fair | Replaced in drafts | 46% | "Sentient" often becomes *sajivi*, "living thing" | None |
| Thai (`th`) | Fair | Replaced in drafts | 54% | "Sentient" often becomes "life"; "reporters" became "journalists" | None |

Hindi §3 and Bengali §1 of the published charters chapter were also filled in with a script that calls Google Translate. Those passages were not graded separately.

## Which tool made what

| Batch | Tool | How sure | Quality seen in samples |
| --- | --- | --- | --- |
| September 13–14: Preamble, Chapters 1–4, parts of 5, 6, 9, 10 | Cursor (model not recorded) | Recorded in the commits | Good. The Preamble reads well in all 17 languages sampled |
| September 17: large backfill of Chapters 5–13 | Not recorded | Unknown | Poor in most. "Cutting corners" was translated word for word in 13 of the 17 languages that have the sampled file |
| October 4–12: Chapters 1 and 6, and updates | Not recorded. Claude Sonnet 5.5 committed the files, but the notes say earlier translation work was swept in | Unknown | Not sampled |
| October 6: Rights Part E and separation of duties | Claude Sonnet 5.5 | Recorded in the commit | Not sampled |
| October 15–22: refresh of Chapters 1–6 | Not recorded | Unknown | Not sampled |
| October 22: charters chapter in `ru`, `te`, `th`, `tr`, `ur`, `vi` | Google Translate, free web endpoint | The [script](2026-10-22/translate_missing_ch07.py) is in the project | Poor |
| November 11: Chapters 8–12 | Not recorded | Unknown | Good to fair. English "Contribution Axis" or "Violation Axis" is left in often in `bn`, `mr`, `ru`, `ta`, `zh`, and less in `ja` and `ur` |
| November 26: Chapters 0–1 drafts | GPT-6 Codex | Recorded in the files | Not sampled |
| December 15–27: current drafts of most chapters | Codex, probably | Inferred from the Codex working folders. The model version is not recorded | See the scorecard above |
| December 31: all 68 sections of the charters chapter in the other 13 languages | Claude Sonnet | Recorded in the files. The exact model version was not reported | Good, by Claude's own reading |
| December 31: all 68 sections of the charters chapter in `ru`, `te`, `th`, `tr`, `ur`, `vi` | Claude Sonnet; Claude Haiku for 59 of the `vi` sections | Recorded in the files. The exact model version was not reported | Good, by Claude's own reading |
| January 1: the whole Preamble in all 19 languages | Claude Sonnet | Recorded in the files. The exact model version was not reported | Good, by Claude's own reading |
| January 1: all of Chapter One in all 19 languages | Claude Sonnet | Recorded in the files. The exact model version was not reported | Good, by Claude's own reading |
| January 1: Chapter Two, Part A in all 19 languages | Claude Sonnet | Recorded in the files. The exact model version was not reported | Good, by Claude's own reading |

### Share of the published text by batch

Percent of each language's published text, by the batch that first wrote each line. Rows may not add to 100 because small batches are left out.

| Language | Sept 13–14 Cursor | Sept 17 unknown | Oct 4–12 unknown | Oct 6 Claude | Oct 15–22 mixed, some Google | Nov 11 unknown |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Spanish | 13 | 30 | 19 | 2 | 9 | 23 |
| French | 14 | 18 | 27 | 2 | 8 | 29 |
| Portuguese (Brazil) | 14 | 15 | 34 | 2 | 10 | 24 |
| Arabic | 14 | 13 | 31 | 3 | 16 | 22 |
| Tamil | 13 | 17 | 32 | 3 | 10 | 23 |
| Indonesian | 13 | 14 | 28 | 2 | 12 | 28 |
| Persian | 13 | 18 | 27 | 2 | 9 | 29 |
| Marathi | 13 | 17 | 34 | 2 | 9 | 23 |
| Bengali | 13 | 17 | 29 | 2 | 9 | 28 |
| Vietnamese | 12 | 16 | 34 | 2 | 10 | 24 |
| Turkish | 13 | 17 | 32 | 2 | 10 | 23 |
| Urdu | 12 | 17 | 34 | 2 | 10 | 23 |
| Japanese | 14 | 17 | 29 | 2 | 8 | 25 |
| Korean | 13 | 17 | 30 | 3 | 7 | 27 |
| Russian | 13 | 17 | 33 | 3 | 9 | 23 |
| Chinese (Simplified) | 13 | 13 | 32 | 2 | 14 | 24 |
| Hindi | 13 | 17 | 28 | 2 | 9 | 29 |
| Telugu | 14 | 13 | 35 | 3 | 10 | 24 |
| Thai | 13 | 15 | 35 | 2 | 10 | 23 |

### Known holes in the published files

- **Left in English:** large parts of three oversight definition files (transparency and audit, truth and publication, materiality and scrutiny) in `bn`, `fa`, `fr`, `ja`, `mr`, `ru`, `te`, `tr`, `ur`, and `vi`. Japanese Rights Part A also has about 107 English lines.
- **Missing:** the governance chapter in Telugu and Thai, and the Preamble's complexity paragraph marker in Japanese and Korean.

## What to do next, in order

1. **Replace the Google Translate text.** Done in the drafts on 2026-12-31. Do not use that script again.
2. **Settle the key terms, then enforce them.** The [key-term list](KEY_TERMS.md) now gives one working word per language for 25 terms, and `make translation-terms` counts how often the drafts use it. Next, fluent readers confirm the words, starting with "sentient" and those marked **Ask first**. Then new drafts must use the list.
3. **Record the tool on every batch.** Each batch's `coverage.json` should name the tool, model version, and date. Without this, tools cannot be compared or swapped.
4. **Run a blind tool test before more drafting.** Translate the same 10 passages with Codex, Gemini, and Claude. Hide which is which, and have a model that did not translate them and, where possible, a fluent reader pick the best. Choose per language.
5. **Wait for settled English.** Of 1,415 complete drafted sections per language, 601 no longer match the English. Draft chapters only after they are signed and stable.
6. **Get fluent readers for the first five.** Spanish, Hindi, Arabic, Indonesian, and Chinese come first in the shipping order. One hour on the Rights Floor sheet is worth more than another automatic check.
7. **Take down or label the September 17 text.** Readers can reach it from the public translations page.

## Which tools to test

The best public evidence is the [WMT26 study](https://aclanthology.org/2026.wmt-main.48.pdf), which used human graders on a 0 to 100 scale. It covers eight of our languages. Gemini 3.1 Pro scored above GPT 5.5 in seven of them. Google Translate was well behind both everywhere. The study did not test Claude alone, GPT-6 Codex, or legal text like ours, so it says what to test, not what to adopt.

| Language | WMT26 human scores | First tool to test against Codex |
| --- | --- | --- |
| Spanish | No human-scored result found | Gemini and Claude |
| French | No human-scored result found | Gemini and Claude |
| Portuguese (Brazil) | No human-scored result found | Gemini and Claude |
| Arabic | Gemini 83.7, GPT 80.8 (Egyptian Arabic) | Gemini |
| Tamil | No human-scored result found | Gemini and Claude |
| Indonesian | Gemini 83.5, GPT 80.3 | Gemini |
| Persian | No human-scored result found | Gemini and Claude |
| Marathi | No human-scored result found | Gemini and Claude |
| Bengali | No human-scored result found | Gemini and Claude |
| Vietnamese | GPT 89.5, Gemini 88.5 (from Czech) | Gemini and Claude |
| Turkish | No human-scored result found | Gemini and Claude |
| Urdu | No human-scored result found | Gemini and Claude |
| Japanese | Gemini 90.3, GPT 86.1 | Gemini |
| Korean | Gemini 83.5, GPT 80.9 | Gemini |
| Russian | Gemini 79.4, GPT 76.0 | Gemini |
| Chinese (Simplified) | Gemini 79.3, GPT 73.3 | Gemini |
| Hindi | No human-scored result found | Gemini and Claude |
| Telugu | No human-scored result found | Gemini and Claude |
| Thai | Gemini 86.2, GPT 82.0 | Gemini |

## Which lower-cost model to use

The rule is to use the lowest-cost model whose translations are good enough. Haiku and Sonnet each translated the same three charter sections into six languages. The chosen model then drafted all 59 sections, and a separate Sonnet pass compared every section with the English. A **serious** error is one that would give a reader the wrong rule.

| Language | Use | Serious errors in 59 sections | Minor errors | Why |
| --- | --- | ---: | ---: | --- |
| Russian | Sonnet | 1 | 16 | Haiku misread one rule in the test |
| Telugu | Sonnet | 0 | 9 | Haiku translated "offense" as "guilt" in the test |
| Turkish | Sonnet | 1 | 9 | Haiku garbled two sentences in the test |
| Urdu | Sonnet | 0 | 11 | Haiku got one rule wrong and made grammar errors in the test |
| Thai | Sonnet | 11 with Haiku | 33 with Haiku | Haiku passed the test but failed on the full chapter, so Sonnet redrafted it. A later check of the Sonnet draft found 0 serious and 29 minor errors |
| Vietnamese | Haiku, with a full Sonnet check | 5 | 32 | Reads well once the errors are fixed |

All errors found were fixed. A full check costs about as much as a Sonnet draft, so Haiku saves little when every section must be checked.

The other 13 languages had a shorter, harder test: four charter sections, scored from 0 to 100 with the tool names hidden. A score of 90 or more means ready for a fluent reviewer, and under 60 means the text should be redone.

| Language | Use | Haiku: score / serious errors / after the list fix | Sonnet: score / serious errors | Current draft: score / serious errors | Why |
| --- | --- | ---: | ---: | ---: | --- |
| Arabic | Sonnet | 76 / 3 / 1 | 93 / 0 | 70 / 1 | Haiku dropped the condition "verified" |
| Bengali | Haiku, with a full Sonnet check | 82 / 2 / 0 | 93 / 0 | 58 / 3 | No serious errors once the word list was fixed |
| Chinese | Sonnet | 70 / 3 / 1 | 93 / 0 | 83 / 0 | Haiku put a community's rules under its own rules, not the two Articles |
| French | Haiku, with a full Sonnet check | 93 / 0 / 0 | 94 / 0 | 74 / 1 | Haiku made no serious errors |
| Hindi | Haiku, with a full Sonnet check | 82 / 2 / 0 | 92 / 0 | 58 / 4 | No serious errors once the word list was fixed |
| Indonesian | Sonnet | 65 / 4 / 1 | 93 / 0 | 67 / 3 | Haiku used the same word for "false" and "mistaken" |
| Japanese | Haiku, with a full Sonnet check | 91 / 0 / 0 | 93 / 0 | 62 / 2 | Haiku made no serious errors |
| Korean | Haiku, with a full Sonnet check | 92 / 0 / 0 | 94 / 0 | 55 / 4 | Haiku made no serious errors |
| Marathi | Sonnet | 74 / 4 / 1 | 89 / 1 | 58 / 3 | Haiku garbled a rule about what the section changes |
| Persian | Haiku, with a full Sonnet check | 89 / 0 / 0 | 92 / 0 | 52 / 4 | Haiku made no serious errors |
| Portuguese | Sonnet | 84 / 1 / 1 | 93 / 0 | 80 / 1 | Haiku pointed one rule at the wrong thing |
| Spanish | Haiku, with a full Sonnet check | 91 / 0 / 0 | 93 / 0 | 81 / 2 | Haiku made no serious errors |
| Tamil | Sonnet | 74 / 2 / 1 | 89 / 1 | 81 / 1 | Haiku wrote "license to form" for "right to form" in the second try |

Sonnet had the highest score in all 13 languages and averaged 92. Haiku averaged 82 and the current December drafts 68. Seven of Haiku's languages were marked down for an error that our own word list caused, which is now fixed. The [test record](2026-12-31/model_test/README.md) lists every serious error and the limits of the test.

Sonnet then drafted the whole charters chapter in these 13 languages. A separate Sonnet pass compared all 68 sections with the English:

| Language | Serious errors in 68 sections | Minor errors |
| --- | ---: | ---: |
| Arabic | 0 | 16 |
| Bengali | 2 | 20 |
| Chinese | 0 | 6 |
| French | 0 | 15 |
| Hindi | 2 | 13 |
| Indonesian | 0 | 11 |
| Japanese | 0 | 14 |
| Korean | 0 | 13 |
| Marathi | 3 | 18 |
| Persian | 1 | 30 |
| Portuguese | 2 | 10 |
| Spanish | 2 | 9 |
| Tamil | 2 | 22 |

All 14 serious and 197 minor errors found were fixed. The passes were quick, and one serious error in Bengali was found only when the same passages were compared across languages, so some errors probably remain.

Sonnet also drafted the whole Preamble, 12 sections, in all 19 languages. A separate Sonnet pass compared every line with the English:

| Language | Serious errors | Minor errors |
| --- | ---: | ---: |
| Arabic | 0 | 8 |
| Bengali | 1 | 20 |
| Chinese | 0 | 13 |
| French | 0 | 3 |
| Hindi | 0 | 12 |
| Indonesian | 2 | 15 |
| Japanese | 0 | 7 |
| Korean | 0 | 12 |
| Marathi | 0 | 18 |
| Persian | 0 | 4 |
| Portuguese | 1 | 3 |
| Russian | 0 | 16 |
| Spanish | 0 | 11 |
| Tamil | 4 | 9 |
| Telugu | 0 | 3 |
| Thai | 0 | 11 |
| Turkish | 2 | 14 |
| Urdu | 0 | 12 |
| Vietnamese | 1 | 13 |

All 11 serious and 204 minor errors found were fixed. A comparison across languages then found one more problem that the separate pass had missed. In eight languages, a sentence about rewarding harm could be read as paying compensation for it. Checks inside one language miss some errors, so keep comparing key passages across languages.

Sonnet also drafted all 21 sections of Chapter One in all 19 languages. A separate Sonnet pass compared every line with the English:

| Language | Serious errors | Minor errors |
| --- | ---: | ---: |
| Arabic | 0 | 6 |
| Bengali | 0 | 23 |
| Chinese | 1 | 12 |
| French | 2 | 10 |
| Hindi | 0 | 18 |
| Indonesian | 0 | 8 |
| Japanese | 0 | 10 |
| Korean | 0 | 15 |
| Marathi | 1 | 17 |
| Persian | 2 | 14 |
| Portuguese | 1 | 9 |
| Russian | 1 | 11 |
| Spanish | 1 | 7 |
| Tamil | 3 | 15 |
| Telugu | 1 | 19 |
| Thai | 0 | 15 |
| Turkish | 5 | 11 |
| Urdu | 3 | 23 |
| Vietnamese | 4 | 15 |

All 25 serious and 258 minor errors found were fixed. A comparison across languages then found four more problems, listed in [how these drafts were made](2026-12-31/ch01_constitutional_map_redraft/guide/rules.md#how-these-drafts-were-made). The most serious: in 14 languages, "apply the prohibited combinations" could be read as an instruction to use them. All four are fixed.

Sonnet also drafted all 43 sections of Chapter Two, Part A in all 19 languages. A separate Sonnet pass compared every line with the English:

| Language | Serious errors | Minor errors |
| --- | ---: | ---: |
| Arabic | 4 | 18 |
| Bengali | 0 | 18 |
| Chinese | 1 | 25 |
| French | 1 | 16 |
| Hindi | 1 | 20 |
| Indonesian | 0 | 27 |
| Japanese | 0 | 10 |
| Korean | 0 | 22 |
| Marathi | 0 | 21 |
| Persian | 1 | 16 |
| Portuguese | 1 | 24 |
| Russian | 3 | 24 |
| Spanish | 1 | 18 |
| Tamil | 0 | 13 |
| Telugu | 1 | 32 |
| Thai | 0 | 23 |
| Turkish | 0 | 12 |
| Urdu | 12 | 19 |
| Vietnamese | 1 | 16 |

All 27 serious and 374 minor errors found were fixed. Urdu had the most serious errors: "contestable" read as "objectionable". A comparison across languages then found four more problems, listed in [how these drafts were made](2026-12-31/ch02_part_a_purpose_and_flourishing/guide/rules.md#how-these-drafts-were-made). All four are fixed.

## How this was checked

- **Tool history:** each line of published text was traced to the commit that first added it, ignoring link and number changes.
- **Reading:** three December passages (special locks §4.1.5, enforcement §3.2, charters §8.8) and up to three published passages per language were read against the English.
- **Term match:** nine key terms were counted in the December sections that match the current English. Word endings and good synonyms make this undercount, so use it to see change over time, not to rank languages.
- **Key-term list:** its counts cover 25 terms and use the new working words, so they differ from the term-match column above, which used each language's older glossary.
- **Limits:** the reader was Claude (Opus 5.6), not a fluent human, and it is made by one of the companies whose tools are suggested for testing. The samples are small. Grades are a first estimate and do not count as review.

## Progress log

Add a row for each change. Keep old rows.

| Date | Language | What changed | Tool and version | Grade before | Grade after | Checked by |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-31 | All 19 | Baseline | See above | — | See scorecard | Claude Opus 5.6, samples only |
| 2026-12-31 | All 19 | Chose one working word for each of 25 key terms and added a check. No draft text changed | [Key-term list](KEY_TERMS.md), Claude Opus 5.6 | — | No change | Not yet checked by a fluent reader |
| 2026-12-31 | Russian, Telugu, Thai, Turkish, Urdu, Vietnamese | Replaced the Google Translate text in 59 charter sections | Claude Sonnet; Claude Haiku for Vietnamese | Poor | Good (first estimate) | Claude Sonnet, separate pass on every section except in Thai; Claude Opus 5.6, samples |
| 2026-12-31 | The other 13 | Tested Haiku and Sonnet on four charter sections and chose a model for each language. No draft in these languages changed | [Model test](2026-12-31/model_test/README.md) | — | No change | Claude Sonnet, names hidden; Claude Opus 5.6, serious errors |
| 2026-12-31 | Telugu, Vietnamese | Corrected "holder" in charters §4.5, which said office-holder where the English means license-holder | Claude Opus 5.6 | Good | Good | Claude Opus 5.6 |
| 2026-12-31 | The other 13 | Redrafted all 68 charter sections with one key-term list, replacing the December 25 drafts | Claude Sonnet | Fair to good | Good (first estimate) | Claude Sonnet, separate pass on every section; Claude Opus 5.6, passages with serious errors |
| 2026-12-31 | Russian, Telugu, Thai, Turkish, Urdu, Vietnamese | Drafted the 9 charter sections still missing or in older wording, which completes the chapter in all 19 languages | Claude Sonnet | Fair or missing | Good (first estimate) | Claude Sonnet, separate pass: 0 serious, 4 minor outside Thai |
| 2026-12-31 | Thai | Checked the whole charters chapter, which no separate pass had read | Claude Sonnet | Good | Good | Claude Sonnet: 0 serious, 29 minor, all fixed |
| 2027-01-01 | All 19 | Drafted the whole Preamble, 12 sections, replacing the December 27 drafts of section 2 | Claude Sonnet | 11 of 12 sections missing | Good (first estimate) | Claude Sonnet, separate pass on every line: 11 serious, 204 minor, all fixed; Claude Opus 5.6, key passages across all languages |
| 2027-01-01 | All 19 | Drafted all of Chapter One, 21 sections; gave the document one name in each language; reworded "merged hosting" in the charters drafts | Claude Sonnet | No current drafts | Good (first estimate) | Claude Sonnet, separate pass on every line: 25 serious, 258 minor, all fixed; Claude Opus 5.6, key lines across all languages |
| 2027-01-01 | All 19 | Drafted Chapter Two, Part A, 43 sections; reworded the title "Engaging Risk" in the Chinese and Vietnamese Preamble drafts | Claude Sonnet | No current drafts | Good (first estimate) | Claude Sonnet, separate pass on every line: 27 serious, 374 minor, all fixed; Claude Opus 5.6, key lines across all languages |
