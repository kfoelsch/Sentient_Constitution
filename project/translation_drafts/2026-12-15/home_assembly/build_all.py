#!/usr/bin/env python3
"""Assemble unreviewed Home candidates without modifying their input drafts."""
import argparse
import json
from pathlib import Path
import re

import build_pilot as b

HERE = Path(__file__).resolve().parent
INDEX = json.loads((HERE / "assembly_index.json").read_text())
SOURCE = (b.ROOT / b.SOURCE).read_text()
PREFIX, SECTIONS = b.section_source(SOURCE)
COMMENT = re.compile(r"<!--.*?-->", re.S)
TABLE = re.compile(r"(?m)^\|[^\n]*(?:\n\|[^\n]*)*")


def read(folder, name):
    return (b.BASE / folder / name).read_text()


def pieces(text):
    return [p.strip() for p in COMMENT.split(text) if p.strip()]


def labels_from(text):
    return {b.target(m[2]): m[1] for m in b.LINK.finditer(text)}


def directory(section, text):
    labels = labels_from(text)
    return b.LINK.sub(lambda m: f"[{labels.get(b.target(m[2]), m[1])}]({m[2]})", section)


def replace_line(section, start, value):
    """Replace one unlinked source line with an explicitly unreviewed candidate."""
    if not value or b.targets(value):
        return section
    pattern = re.compile(r"(?m)^" + re.escape(start) + r"[^\n]*$")
    if len(pattern.findall(section)) != 1:
        return section
    return pattern.sub(lambda _: "<!-- Unreviewed localized candidate. -->\n" + value, section, count=1)


def first_plain(text):
    return next((line.strip() for line in text.splitlines()
                 if line.strip() and not line.strip().startswith("<!--")), "")


def italic(value):
    return value if value.startswith("*") else "*" + value + "*"


def group(locale):
    text = read("home_integration", f"{locale}__sections_2_5_7.md")
    chunks = re.split(r"(?m)(?=^### .*§[2-5] )", text)
    parts = {int(re.search(r"§([2-5]) ", c)[1]):
             re.sub(r"^### .*§([2-5]) ", r"### \1. ", c).strip()
             for c in chunks[1:]}
    parts[5] = parts[5].split("### 7. ", 1)[0].rstrip()
    parts[7] = ("### 7. " + text.split("### 7. ", 1)[1]).rstrip()
    if b.targets(parts[7]) == b.targets(SECTIONS[7])[:-2]:
        parts[7] += "\n\n<!-- EN source navigation fallback. -->\n" + SECTIONS[7].split("<br>")[-1].strip()
    compass = read("home_integration", f"{locale}__compass_tables.md")
    directory_text = read("home_integration", f"{locale}__directory.md")
    parts[6] = directory(SECTIONS[6], directory_text + "\n" + compass)
    candidate_tables = TABLE.findall(compass)
    source_tables = TABLE.findall(parts[6])
    for original, candidate in zip(source_tables, candidate_tables):
        if b.targets(original) == b.targets(candidate):
            parts[6] = parts[6].replace(original, candidate, 1)
    parts[1] = SECTIONS[1]
    return parts


def other(locale):
    folder = "home_other_locales"
    def get(suffix):
        return read(folder, f"{locale}__{suffix}.md")
    parts = dict(SECTIONS)
    opening = pieces(get("canonical_home_and_opening"))
    # The historical §2 and §3 passages are mapped by their staging comments.
    if len(opening) >= 2:
        lines = opening[0].splitlines()
        if lines and lines[0].startswith("*"):
            parts[2] = replace_line(parts[2], "*In plain terms:", lines[0])
        rules = "\n".join(lines[1:]).strip()
        if rules and not b.targets(rules) and len(re.findall(r"(?m)^- ", rules)) == 3:
            start = parts[2].find("- Each constitutional definition")
            end = parts[2].find("\n---", start)
            if start >= 0 and end >= 0:
                parts[2] = (parts[2][:start] + "<!-- Historical unreviewed candidate. -->\n"
                            + rules + "\n" + parts[2][end:])
        parts[3] = replace_line(parts[3], "Independent Definitions are reusable", opening[1])
    rules = pieces(get("invocation_and_cluster_rules"))
    if len(rules) >= 3:
        # These two source paragraphs contain no links.
        parts[4] = replace_line(parts[4], "If a definition —", rules[1])
        parts[4] = replace_line(parts[4], "A definition that belongs", rules[2])
    proof = get("section_5_proof")
    proof = COMMENT.sub("", proof).strip()
    # Preserve the heading and trailing source separators/anchor.
    original = SECTIONS[5]
    start = original.find("*In plain terms:")
    end = original.find("\n---", start)
    if start >= 0 and end >= 0 and b.targets(proof) == b.targets(original[start:end]):
        parts[5] = (original[:start] + "<!-- Unreviewed localized candidate. -->\n"
                    + proof + "\n" + original[end:])
    parts[6] = directory(SECTIONS[6], get("directory"))
    compass = pieces(get("section_6_compass_prose"))
    if compass:
        parts[6] = replace_line(parts[6], "*In plain terms:", italic(compass[0]))
    plain = pieces(get("section_7_binding_plain" if locale == "es" else "section_7_plain_new"))
    # One line per plain-language excerpt, with the Spanish input containing §7.2 only.
    starts = list(re.finditer(r"(?m)^#### 7\.[12] ", parts[7]))
    for i, heading in enumerate(starts):
        p = 0 if locale == "es" and i == 1 else i
        if p >= len(plain) or (locale == "es" and i == 0):
            continue
        start = heading.start()
        end = starts[i + 1].start() if i + 1 < len(starts) else len(parts[7])
        chunk = parts[7][start:end]
        chunk = replace_line(chunk, "*In plain terms:", italic(plain[p]))
        # Recompute by heading after the first replacement changes offsets.
        parts[7] = parts[7][:start] + chunk + parts[7][end:]
        starts = list(re.finditer(r"(?m)^#### 7\.[12] ", parts[7]))
    # These excerpts have explicit field labels in their staging comments.
    details = pieces(get("section_7_example_details"))
    def replace_indented(pattern, value):
        nonlocal parts
        if not value or b.targets(value):
            return
        regex = re.compile(r"(?m)^( +)" + re.escape(pattern) + r"[^\n]*$")
        if len(regex.findall(parts[7])) == 1:
            parts[7] = regex.sub(lambda m: m[1] + "<!-- Unreviewed localized candidate. -->\n"
                                 + m[1] + value, parts[7], count=1)
    if len(details) >= 4:
        bullets = [line for line in details[0].splitlines() if line.startswith("- ")]
        for prefix, line in zip(("- **an emergency or a transition:",
                                 "- **a legal or administrative label:",
                                 "- **a practical justification:"), bullets):
            replace_indented(prefix, line)
        replace_indented("**Primary assessment:** Compare", details[1])
        anti_lines = details[3].splitlines()
        if anti_lines and anti_lines[0].startswith("**"):
            # Keep the source paragraph's list structure and its link targets.
            if not b.targets(details[3]):
                parts[7] = parts[7].replace(
                    next((line for line in parts[7].splitlines()
                          if line.startswith("**Anti-bypass.** Compartments:")), ""),
                    "<!-- Unreviewed localized candidate. -->\n" + anti_lines[0], 1)
                anti_bullets = [line for line in anti_lines if line.startswith("- ")]
                for prefix, line in zip(("- a published sequence without meaningful",
                                         "- a weighting model that cannot",
                                         "- a binding rights-affecting outcome"), anti_bullets):
                    if prefix in parts[7]:
                        parts[7] = re.sub(r"(?m)^" + re.escape(prefix) + r"[^\n]*$",
                                          lambda _: line, parts[7], count=1)
    condition = pieces(get("section_7_no_bypass_condition"))
    if condition:
        paragraphs = condition[0].split("\n\n")
        if len(paragraphs) >= 2:
            replace_indented("**calling the act something special:",
                             paragraphs[-1])
    return parts


def render(locale):
    if locale == "id":
        return b.build()
    record = INDEX["locales"][locale]
    parts = group(locale) if record["group"] == "B" else other(locale)
    opening = b.opening_candidate(locale, PREFIX, SECTIONS[1])
    out = [f"<!-- {locale}: unreviewed working assembly. Canonical English controls.\n"
           "Historical and AI-assisted candidates require fluent review. English fallback,\n"
           "untranslated headings and mixed-language passages remain. Do not synchronize. -->",
           "<!-- Opening: unreviewed localized candidate. -->" if opening else "<!-- EN source fallback: opening placement and reading widgets. -->",
           b.rebase(opening[0] if opening else PREFIX).strip()]
    for n in range(1, 8):
        part = opening[1] if n == 1 and opening else parts[n]
        if b.targets(part) != b.targets(SECTIONS[n]):
            part = SECTIONS[n]
            note = f"§{n}: EN source fallback; candidate link sequence differs."
        elif n == 1:
            note = "§1: unreviewed localized candidate." if opening else "§1: EN source fallback; no complete staged section."
        elif record["group"] == "B":
            note = f"§{n}: unreviewed candidate; English text and terms may remain."
        elif n == 5:
            note = "§5: unreviewed localized proof-text candidate; English heading retained; terminology and fidelity need review."
        else:
            note = f"§{n}: EN source scaffold with selected unreviewed candidates and labels."
        out += [f"<!-- {note} -->", b.rebase(part).strip()]
    return b.apply_field_candidates("\n\n".join(out) + "\n", locale)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    coverage = {}
    for locale, record in INDEX["locales"].items():
        output = render(locale)
        if b.targets(output) != b.targets(SOURCE):
            raise SystemExit(f"{locale}: canonical link sequence differs")
        path = HERE / f"{locale}__definitions_home_working.md"
        if args.check:
            if not path.exists() or path.read_text() != output:
                raise SystemExit(f"{locale}: missing or stale")
        else:
            path.write_text(output)
        coverage[locale] = {
            "group": record["group"],
            "draft": path.relative_to(b.ROOT).as_posix(),
            "section_notes": [line.removeprefix("<!-- ").removesuffix(" -->")
                              for line in output.splitlines()
                              if re.match(r"<!-- §[1-7]:", line)],
            "candidate_inputs": {n: [i["path"] for i in s["inputs"]]
                                 for n, s in record["sections"].items()},
            "additional_candidates": [p.relative_to(b.ROOT).as_posix() for p in
                                      (HERE / f"{locale}__opening_section_1_candidate.md",
                                       HERE / f"{locale}__section_7_field_candidates.json") if p.exists()],
            "gaps": {n: ("New opening and §1 candidate; terminology and fidelity need review."
                         if n == "1" and b.opening_candidate(locale, PREFIX, SECTIONS[1])
                         else s["gaps"]) for n, s in record["sections"].items()},
        }
    manifest = json.dumps(coverage, ensure_ascii=False, indent=2) + "\n"
    path = HERE / "working_coverage.json"
    if args.check:
        if not path.exists() or path.read_text() != manifest:
            raise SystemExit("Coverage manifest missing or stale")
        print("19 working drafts and coverage manifest match staged inputs")
    else:
        path.write_text(manifest)


if __name__ == "__main__":
    main()
