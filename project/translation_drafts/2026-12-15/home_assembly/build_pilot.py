#!/usr/bin/env python3
"""Build an unreviewed Indonesian working draft from existing staged text."""
import argparse
import collections
import json
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent.parent
SOURCE = "core_03.000_definitions_home.md"
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\n]+)\)")
PREFIX = "../../../../"


def target(value):
    if value.startswith("#"):
        return SOURCE + value
    return value.removeprefix(PREFIX)


def rebase(text):
    def replace(match):
        label, dest = match.groups()
        if "://" in dest or dest.startswith("mailto:"):
            return match.group()
        return f"[{label}]({PREFIX}{target(dest)})"
    return LINK.sub(replace, text)


def section_source(text):
    chunks = re.split(r"(?m)(?=^### [1-7]\. )", text)
    return chunks[0], {int(re.match(r"### (\d)", c)[1]): c for c in chunks[1:]}


def staging(text):
    chunks = re.split(r"(?m)(?=^### Tambahan staging — §[1-7] )", text)
    return {int(re.match(r"### Tambahan staging — §(\d)", c)[1]):
            re.sub(r"^### Tambahan staging — §(\d) ", r"### \1. ", c).strip()
            for c in chunks[1:]}


def targets(text):
    return [target(m[2]) for m in LINK.finditer(text)]


def opening_candidate(locale, prefix, section):
    path = Path(__file__).with_name(f"{locale}__opening_section_1_candidate.md")
    if not path.exists():
        return None
    content = re.sub(r"^<!--.*?-->\s*", "", path.read_text(), count=1, flags=re.S)
    opening, body = content.split("### 1. ", 1)
    body = "### 1. " + body
    if targets(opening + body) != targets(prefix + section):
        raise ValueError(f"{locale}: opening or §1 link targets differ")
    return opening.strip(), body.strip()


def apply_field_candidates(text, locale):
    path = Path(__file__).with_name(f"{locale}__section_7_field_candidates.json")
    if not path.exists():
        return text
    fields = json.loads(path.read_text())
    opening, section = text.split("### 7. ", 1)
    result = []
    for line in section.splitlines():
        stripped = line.lstrip()
        indent = line[:len(line) - len(stripped)]
        for prefix, replacement in fields["lines"].items():
            if stripped.startswith(prefix):
                links = [m.group() for m in LINK.finditer(stripped)]
                if any("{" + str(i) + "}" not in replacement for i in range(len(links))):
                    raise ValueError(f"{locale}: field replacement would drop a link: {prefix}")
                stripped = replacement.format(*links)
                break
        for label, translation in fields["labels"].items():
            stripped = stripped.replace(f"[{label}](", f"[{translation}](")
            stripped = stripped.replace(f"**{label}**", f"**{translation}**")
            stripped = stripped.replace(f"**{label}:**", f"**{translation}:**")
        result.append(indent + stripped)
    return opening + "### 7. " + "\n".join(result) + ("\n" if section.endswith("\n") else "")


def build():
    source = (ROOT / SOURCE).read_text()
    prefix, sections = section_source(source)
    continuation = staging((BASE / "home_continuation/id__sections_1_3.md").read_text())
    integration = (BASE / "home_integration/id__sections_2_5_7.md").read_text()
    integrated = staging(integration)
    # The final staged chunk also contains the separately headed §7.
    integrated[5] = integrated[5].split("### 7. ", 1)[0].rstrip()
    integrated[7] = ("### 7. " + integration.split("### 7. ", 1)[1]).rstrip() + "\n\n<!-- EN source navigation fallback. -->\n" + sections[7].split("<br>")[-1].strip()
    candidates = {1: sections[1], **{n: integrated[n] for n in (2, 3, 4, 5, 7)}}
    directory = (BASE / "home_integration/id__directory.md").read_text()
    compass = (BASE / "home_integration/id__compass_tables.md").read_text()
    labels = {target(m[2]): m[1] for m in LINK.finditer(directory + "\n" + compass)}
    def localize_label(m):
        return f"[{labels.get(target(m[2]), m[1])}]({m[2]})"
    candidates[6] = LINK.sub(localize_label, sections[6])
    opening = opening_candidate("id", prefix, sections[1])
    out = ["<!-- Indonesian working draft. AI-assisted, unreviewed. Canonical English controls.\n"
           "Historical candidate wording and terminology require fluent review. English fallback\n"
           "and mixed-language passages remain; do not publish or synchronize this draft. -->",
           "<!-- Opening: unreviewed localized candidate. -->" if opening else "<!-- EN source fallback: opening placement and reading widgets. -->",
           rebase(opening[0] if opening else prefix).strip()]
    for n in range(1, 8):
        candidate = candidates[n]
        if n == 1:
            out += ["<!-- §1: unreviewed localized candidate. -->" if opening else "<!-- §1: EN canonical-source fallback. No complete staged Indonesian section. -->",
                    rebase(opening[1] if opening else candidate).strip()]
            continue
        # Check source link coverage before using candidate text. Preserve complete source
        # as a clearly marked fallback if staged link destinations differ.
        if targets(candidate) != targets(sections[n]):
            out += [f"<!-- §{n}: candidate link sequence differs. EN source fallback pending reconciliation. -->",
                    rebase(sections[n]).strip()]
        else:
            out += [f"<!-- §{n}: unreviewed candidate; English terms and text may remain. -->",
                    rebase(candidate).strip()]
    return apply_field_candidates("\n\n".join(out) + "\n", "id")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).with_name("id__definitions_home_working.md")
    output = build()
    if args.check:
        if not path.exists() or path.read_text() != output:
            raise SystemExit("Indonesian pilot is stale")
        print("Indonesian pilot matches staged inputs")
    else:
        path.write_text(output)


if __name__ == "__main__":
    main()
