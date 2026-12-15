"""Assemble the Indonesian pilot from existing, unreviewed source-linked excerpts."""
import argparse
import hashlib
import re
from pathlib import Path
from urllib.parse import urlsplit, unquote
from build_index import HERE, ROOT, SOURCE, SOURCE_SHA256

OUT = HERE / "id__working.md"
FRESH = HERE.parent / "standing_fresh"
CONT = HERE.parent / "standing_continuation"


def excerpt(name, folder=FRESH, locale="id"):
    path = folder / f"{locale}__{name}.md"
    text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8"), flags=re.S)
    if "## Draft translation" in text:
        text = text.split("## Draft translation", 1)[1]
    text = text.strip()
    # All output and input files live one directory below the draft date.
    # Resolve links against the input, then rebase them to the output.
    def rebase(match):
        raw = match.group(1)
        u = urlsplit(raw)
        if u.scheme or u.netloc:
            return match.group(0)
        dest = (path.parent / unquote(u.path)).resolve() if u.path else SOURCE
        if not dest.exists() and u.path:
            # Some historical excerpt links used a sibling path for a root file.
            candidate = ROOT / Path(unquote(u.path)).name
            if candidate.is_file():
                dest = candidate
        import os
        rel = os.path.relpath(dest, HERE)
        return "](" + rel + ("#" + u.fragment if u.fragment else "") + ")"
    text = re.sub(r"\]\(([^)\s]+)\)", rebase, text)
    return text


def cut(text, pattern):
    match = re.search(pattern, text, re.M)
    if not match:
        raise ValueError(f"Missing boundary {pattern}")
    return text[:match.start()].strip(), text[match.start():].strip()


def build():
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError("Source changed; review the pilot before regenerating")
    parts = [
        "# Indonesian working draft — Standing Measurement",
        "Unreviewed partial assembly. English labels, technical identifiers and some "
        "source pointers remain. This is not a complete or approved translation. "
        "The canonical English source controls. §1, file framing and full Trace "
        "are outside this pilot.",
        "[Canonical source](../../../../subcore_10.040_standing_measurement.md)",
    ]
    def add(name, text):
        if text:
            parts.append(f"<!-- Existing draft excerpt: {name}; unreviewed. -->\n\n{text}")
    def gap(text):
        parts.append("> **Gap / review needed:** " + text)
    add("standing_fresh/id__section_2.md", excerpt("section_2"))
    gap("§2 Trace and terminology need review.")
    add("standing_fresh/id__section_3_1.md", excerpt("section_3_1"))
    add("standing_fresh/id__sections_3_2_3_3.md", excerpt("sections_3_2_3_3"))
    add("standing_continuation/id__section_3_4.md", excerpt("section_3_4", CONT))
    gap("§3.4 linked titles and all §3 Trace require review.")

    prose = excerpt("section_4_prose")
    intro, rest = cut(prose, r"^#### 4\.1\b")
    _, rest = cut(rest, r"^#### 4\.2\b")
    pre, rest = cut(rest, r"^\*\*1\.")
    one, rest = cut(rest, r"^\*\*2\.")
    two, three = cut(rest, r"^\*\*3\.")
    table = excerpt("tables_4_1_4_2")
    table41, table42 = cut(table, r"^#### 4\.2\b")
    add("standing_fresh/id__section_4_prose.md", intro)
    add("standing_fresh/id__tables_4_1_4_2.md (§4.1)", table41)
    add("standing_fresh/id__section_4_prose.md (§4.2)", "\n\n".join(x for x in [pre, one, two] if x))
    add("standing_fresh/id__tables_4_1_4_2.md (§4.2)", table42.split("\n", 1)[1].strip())
    add("standing_fresh/id__section_4_prose.md (item 3)", three)
    add("standing_fresh/id__sections_4_2_1_4_2_2_opening.md",
        excerpt("sections_4_2_1_4_2_2_opening"))
    add("standing_fresh/id__sections_4_2_2_tables_partial.md",
        excerpt("sections_4_2_2_tables_partial"))
    rows = excerpt("section_4_2_2_final_rows")
    # The two rows belong to the preceding responsibility table.
    parts[-1] += "\n" + rows
    boundary, five = cut(excerpt("boundary_and_section_5_opening"), r"^### 5\b")
    add("standing_fresh/id__boundary_and_section_5_opening.md (§4.2.2)", boundary)
    add("standing_fresh/id__boundary_and_section_5_opening.md (§5)", five)
    add("standing_fresh/id__section_5_descriptor_rule.md", excerpt("section_5_descriptor_rule"))
    for n in ("section_5_1", "section_5_2", "section_6_opening", "section_6_1"):
        add(f"standing_fresh/id__{n}.md", excerpt(n))
    six, after = cut(excerpt("section_6_2_prose"), r"^Dimensi ini bukan")
    add("standing_fresh/id__section_6_2_prose.md (§6.2 opening)", six)
    add("standing_fresh/id__section_6_2_table.md", excerpt("section_6_2_table"))
    # The risk paragraph in the prose excerpt is covered by the risk excerpt.
    after, _ = cut(after, r"^Jika bahaya belum terjadi")
    add("standing_fresh/id__section_6_2_prose.md (§6.2 continuation)", after)
    add("standing_fresh/id__lequ_at_risk.md", excerpt("lequ_at_risk"))
    for n in ("section_7_opening", "sections_7_1_7_3_limits"):
        add(f"standing_fresh/id__{n}.md", excerpt(n))
    eight, rules = cut(excerpt("section_8_rules_partial"), r"^\*\*Assignment rule")
    add("standing_fresh/id__section_8_rules_partial.md (§8 opening)", eight)
    add("standing_fresh/id__section_8_chart.md", excerpt("section_8_chart"))
    add("standing_fresh/id__section_8_rules_partial.md (rules)", rules)
    add("standing_fresh/id__section_8_table_labels.md", excerpt("section_8_table_labels"))
    add("standing_fresh/id__section_8_implementation.md", excerpt("section_8_implementation"))
    for n in ("section_9", "section_10", "section_11_guide_partial"):
        add(f"standing_fresh/id__{n}.md", excerpt(n))
    gap("§§8–11 retain English headings or labels and condensed examples or tables. "
        "Check every row, chart, link, omitted Trace and scope against the canonical source.")
    return "\n\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = build()
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != result:
            raise SystemExit("Indonesian pilot is stale")
        print("Indonesian pilot matches its source excerpts.")
    else:
        OUT.write_text(result, encoding="utf-8")


if __name__ == "__main__":
    main()
