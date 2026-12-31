#!/usr/bin/env python3
"""Check translation drafts against the chosen key terms, by language and term.

A draft section is checked for a term when its English source uses that term and
the draft still matches the current English. The result is a prompt for a reader,
not a grade: inflected or reordered wording can miss a match.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys
import unicodedata

from corpus_paths import numbered_subcore_paths
from translation_remap import section_bodies
from translation_status_report import DRAFTS, FULL, LANGUAGE_NAMES, LOCALES, ROOT, safe_child

TERMS = DRAFTS / "key_terms.json"
REPORT = DRAFTS / "KEY_TERMS.md"
ORIGINS = {"kept", "changed", "new"}
FOLD = str.maketrans({"ё": "е", "ı": "i", "ي": "ی", "ى": "ی", "ك": "ک", "أ": "ا", "إ": "ا", "آ": "ا",
                      "ۀ": "ه", "ة": "ه", "’": "'", "\u200c": " ", "\u00a0": " ", "‑": "-"})
MARKS = re.compile(r"[\u064b-\u0652\u0640]")  # Arabic vowel marks and tatweel
SPACED = re.compile("[a-z\u00e0-\u024f\u1e00-\u1eff\u0400-\u04ff]")  # scripts where a match must start a word


def fold(text):
    text = unicodedata.normalize("NFC", text).replace("İ", "i").casefold()
    return MARKS.sub("", unicodedata.normalize("NFC", text.translate(FOLD)))


def pattern(term):
    """Match a term's words in order, each with any ending; `re:` gives a raw pattern."""
    if term.startswith("re:"):
        return re.compile(term[3:])
    term = fold(term)
    words = r"[^\s]*\s+(?:ال)?".join(re.escape(word) for word in term.split())
    return re.compile((r"(?<!\w)" if SPACED.match(term) else "") + words)


def visible(text):
    """Drop link targets, HTML tags and code, which stay in English by design."""
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = re.sub(r"<[^>]*>|`[^`]*`", " ", text)
    return re.sub(r"[*_]", "", text)


def load_terms(root):
    data = json.loads((root / TERMS).read_text(encoding="utf-8"))
    problems = []
    for term in data["terms"]:
        name = term["term"]
        try:
            re.compile(term["english"])
            re.compile(term["avoid_ok_if_english_has"])
        except re.error as exc:
            problems.append(f"{name}: bad English pattern ({exc})")
        if sorted(term["languages"]) != LOCALES:
            problems.append(f"{name}: languages do not match the 19 reader languages")
        for locale, row in term["languages"].items():
            if not row["use"] or not row["match"] or row["origin"] not in ORIGINS:
                problems.append(f"{name} / {locale}: incomplete entry")
                continue
            if "…" not in row["use"] and not any(pattern(m).search(fold(row["use"])) for m in row["match"]):
                problems.append(f"{name} / {locale}: the chosen word does not match its own pattern")
            for avoid in row["avoid"]:
                if pattern(avoid).search(fold(row["use"])):
                    problems.append(f"{name} / {locale}: the chosen word contains avoided word {avoid!r}")
    return data, problems


def current_drafts(root):
    """Yield (source file, title, locale, English body, draft text) for matching complete drafts."""
    bodies = {}
    for path in [*root.glob("core_*.md"), *numbered_subcore_paths(root)]:
        name = path.relative_to(root).as_posix()
        for section, body in section_bodies(name, path.read_text(encoding="utf-8")):
            bodies[(name, section.anchor.lstrip("#"), section.digest)] = (section.title, body)
    for path in sorted((root / DRAFTS).rglob("coverage.json")):
        if path.parent == root / DRAFTS / "definitions":
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        for section in data.get("sections", {}).values():
            name = section.get("source_file") or data.get("source_file")
            key = (name, str(section.get("source_anchor", "")).lstrip("#"), section.get("source_section_sha256"))
            if key not in bodies:
                continue
            for locale, record in section.get("locales", {}).items():
                if locale not in LOCALES or not isinstance(record, dict) or record.get("status") not in FULL:
                    continue
                draft = record.get("draft")
                target = safe_child(root if str(draft).startswith("project/") else path.parent, draft)
                if target and target.is_file():
                    yield (name, *bodies[key][:1], locale, bodies[key][1], target.read_text(encoding="utf-8"))


def check(root, terms):
    compiled = [(t, re.compile(t["english"], 0 if t["case_sensitive"] else re.I),
                 re.compile(t["avoid_ok_if_english_has"], re.I) if t["avoid_ok_if_english_has"] else None,
                 {k: ([pattern(m) for m in v["match"]], [(a, pattern(a)) for a in v["avoid"]])
                  for k, v in t["languages"].items()}) for t in terms]
    counts, findings = defaultdict(Counter), []
    for name, title, locale, english, draft in current_drafts(root):
        english, text = visible(english), fold(visible(draft))
        for term, rx, excused, languages in compiled:
            if not rx.search(english):
                continue
            good, avoid = languages[locale]
            tally = counts[(term["term"], locale)]
            tally["sections"] += 1
            used = any(p.search(text) for p in good)
            tally["used"] += used
            hits = [] if excused and excused.search(english) else [a for a, p in avoid if p.search(text)]
            tally["avoided"] += bool(hits)
            if hits or not used:
                findings.append({"term": term["term"], "locale": locale, "source": name, "section": title,
                                 "uses_chosen_word": used, "avoid_words_found": hits})
    return counts, findings


def share(tally):
    return f"{100 * tally['used'] / tally['sections']:.0f}%" if tally["sections"] else "—"


def total(counts, locale=None, term=None):
    return sum((v for (t, l), v in counts.items() if locale in (None, l) and term in (None, t)), Counter())


def render(data, counts):
    terms = data["terms"]
    out = ["# Key terms for the translations", "",
           "Generated from [key_terms.json](key_terms.json) and the current drafts. Edit the JSON file, "
           "then run `make translation-terms-update`. See the "
           "[quality scorecard](TRANSLATION_QUALITY.md) for the wider picture.", "",
           f"**Status:** {data['status']} List updated {data['updated']}.", "",
           "## How to use this list", "",
           "- Give this list to any tool or person before they translate. Use one word for one term, every time.",
           "- **Kept** means the word is the same as in that language's older glossary. **Changed** means it replaces the glossary word. "
           "**New** means the glossary had no word for it.",
           "- **Ask first** marks a less certain choice. A fluent reader should settle those first.",
           "- The older glossaries in `translations/` are unchanged. Where they differ, use this list for new drafts.",
           "- **Share using it** counts draft sections that match today's English, use the English term, and contain the chosen word. "
           "It is a rough count, because word endings and rephrasing can hide a match.",
           "- **Wrong word** counts sections that contain a word on the avoid list.",
           "- The first count was taken on drafts written before this list existed, so low numbers there show the starting point.", "",
           "## Results by language", "",
           "| Language | Share using the chosen words | Sections with a wrong word | Words to ask about first |",
           "| --- | ---: | ---: | ---: |"]
    for locale in LOCALES:
        tally = total(counts, locale)
        ask = sum(t["languages"][locale]["confirm_first"] for t in terms)
        out.append(f"| {LANGUAGE_NAMES[locale]} | {share(tally)} | {tally['avoided']} of {tally['sections']} | {ask} |")
    out += ["", "## Results by term", "", "| Term | Share using the chosen words | Sections with a wrong word |",
            "| --- | ---: | ---: |"]
    for term in terms:
        tally = total(counts, term=term["term"])
        out.append(f"| {term['term']} | {share(tally)} | {tally['avoided']} of {tally['sections']} |")
    out += ["", "Each count is one term in one section in one language.", "", "## The words", ""]
    for term in terms:
        out += [f"### {term['term']}", "", term["meaning"], "",
                "| Language | Use | Avoid | Source of the word | Share using it | Wrong word |",
                "| --- | --- | --- | --- | ---: | ---: |"]
        for locale in LOCALES:
            row, tally = term["languages"][locale], counts[(term["term"], locale)]
            origin = {"kept": "Kept", "new": "New",
                      "changed": f"Changed from {row['old_glossary']}"}[row["origin"]]
            if row["confirm_first"]:
                origin += ". **Ask first**"
            out.append(f"| {LANGUAGE_NAMES[locale]} | {row['use']} | {', '.join(row['avoid']) or '—'} | {origin} | "
                       f"{share(tally)} | {tally['avoided']} |")
        out.append("")
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--locale", choices=LOCALES, help="list the sections to fix in one language")
    parser.add_argument("--term", help="with --locale, only this term")
    parser.add_argument("--write", action="store_true", help=f"refresh {REPORT}")
    args = parser.parse_args(argv)
    data, problems = load_terms(args.root)
    if problems:
        print("\n".join(problems))
        return 1
    counts, findings = check(args.root, data["terms"])
    if args.write:
        (args.root / REPORT).write_text(render(data, counts), encoding="utf-8")
        print(f"Updated {REPORT}")
    elif args.locale:
        for item in findings:
            if item["locale"] == args.locale and args.term in (None, item["term"]):
                why = f"found {', '.join(item['avoid_words_found'])}" if item["avoid_words_found"] else "chosen word not found"
                print(f"{item['term']}: {why} | {item['source']} | {item['section']}")
    else:
        for locale in LOCALES:
            tally = total(counts, locale)
            print(f"{LANGUAGE_NAMES[locale]:<12} {share(tally):>4} use the chosen words; "
                  f"wrong word in {tally['avoided']} of {tally['sections']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
