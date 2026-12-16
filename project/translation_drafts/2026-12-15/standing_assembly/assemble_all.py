"""Assemble the remaining standing-measurement locales from indexed excerpts."""
import argparse
import json
import re

import assemble_id as pilot
import build_index
from build_index import HERE, SOURCE, SOURCE_SHA256, LOCALES, GROUP_B

READ = pilot.excerpt
CUT = pilot.cut
OTHER = HERE.parent / "standing_other_locales"


def group_b(locale):
    def read(name, folder=pilot.FRESH):
        return READ(name, folder, locale)

    def split(text, pattern):
        if pattern == "^Dimensi ini bukan":
            paragraphs = text.split("\n\n")
            if len(paragraphs) != 5:
                raise ValueError(f"{locale}: unexpected §6.2 structure")
            return "\n\n".join(paragraphs[:2]), "\n\n".join(paragraphs[2:])
        if pattern == "^Jika bahaya belum terjadi":
            before, sep, last = text.rpartition("\n\n")
            if not sep:
                raise ValueError(f"{locale}: missing §6.2 risk paragraph")
            return before, last
        return CUT(text, pattern)

    pilot.excerpt, pilot.cut = read, split
    try:
        text = pilot.build()
    finally:
        pilot.excerpt, pilot.cut = READ, CUT
    return text.replace("Indonesian working draft", f"{locale} working draft").replace(
        "id__", f"{locale}__"
    )


def other(locale):
    records = [json.loads(line) for line in (HERE / "index.jsonl").read_text().splitlines()]
    rows = {r["section"]: r for r in records if r["locale"] == locale}
    parts = [
        f"# {locale} working draft — Standing Measurement",
        "Unreviewed partial assembly. English source headings, labels and technical "
        "identifiers remain. Missing material is marked below. The canonical "
        "English source controls. §1, framing and full Trace remain outside this draft.",
        "[Canonical source](../../../../subcore_10.040_standing_measurement.md)",
    ]
    def add(name, body):
        parts.append(f"<!-- Existing draft excerpt: standing_other_locales/{locale}__{name}.md; unreviewed. -->\n\n{body}")

    def read(name):
        return READ(name, OTHER, locale)

    def label(section):
        row = rows[section]
        match = re.search(r"^#{3,5} (" + re.escape(section) + r"[. ].*)$",
                          SOURCE.read_text(encoding="utf-8"), re.M)
        if not match:
            raise ValueError(f"Missing source heading: {section}")
        parts.append(f"### [{match.group(1)}]({row['source']}) (English source heading)")

    def gap(section):
        parts.append(f"> **Gap / review needed (§{section}):** {rows[section]['review']}")

    label("2")
    add("section_2_plain", read("section_2_plain"))
    add("section_2_explanation_grounding", read("section_2_explanation_grounding"))
    gap("2")
    label("3")
    add("section_3_1", read("section_3_1"))
    label("3.2")
    add("section_3_2_limits_partial", read("section_3_2_limits_partial"))
    gap("3.2")
    add("section_3_3", read("section_3_3"))
    label("3.4")
    gap("3.4")
    if locale in build_index.SECTION4_LOCALES:
        parts.append(f"<!-- Existing draft excerpt: {locale}__section_4_4_1.md; unreviewed. -->\n\n"
                     + READ("section_4_4_1", HERE, locale))
        parts.append(f"<!-- Existing draft excerpt: {locale}__section_4_2.md; unreviewed. -->\n\n"
                     + READ("section_4_2", HERE, locale))
        gap("4.2.1")
        parts.append(f"<!-- Draft: {locale}__section_4_2_2_summary.md; candidate summary; review required. -->\n\n"
                     + READ("section_4_2_2_summary", HERE, locale))
        gap("4.2.2")
    else:
        label("4")
        gap("4")
    label("5")
    parts.append(f"<!-- Draft: {locale}__section_5_plain.md; unreviewed. -->\n\n"
                 + READ("section_5_plain", HERE, locale))
    parts.append(f"<!-- Draft: {locale}__section_5_rule.md; unreviewed. -->\n\n"
                 + READ("section_5_rule", HERE, locale))
    gap("5")
    for section, name in (("5.1", "section_5_1_catalog"), ("5.2", "section_5_2_catalog")):
        label(section)
        parts.append(f"<!-- Draft: {locale}__{name}.md; unreviewed. -->\n\n" + READ(name, HERE, locale))
        if section == "6.2":
            parts.append(f"<!-- Draft: {locale}__section_6_2_dimensions.md; unreviewed summary. -->\n\n"
                         + READ("section_6_2_dimensions", HERE, locale))
        if section == "6.2":
            parts.append(f"<!-- Draft: {locale}__section_6_2_method.md; unreviewed. -->\n\n"
                         + READ("section_6_2_method", HERE, locale))
        if section == "6.2":
            parts.append(f"<!-- Draft: {locale}__section_6_2_risk.md; unreviewed. -->\n\n"
                         + READ("section_6_2_risk", HERE, locale))
            parts.append(f"<!-- Draft: {locale}__section_6_2_at_risk.md; unreviewed summary. -->\n\n"
                         + READ("section_6_2_at_risk", HERE, locale))
        if section == "6.1":
            parts.append(f"<!-- Draft: {locale}__section_6_1_labels.md; unreviewed. -->\n\n"
                         + READ("section_6_1_labels", HERE, locale))
        gap(section)
    for section, name in (("6", "section_6_plain"), ("6.1", "section_6_1_plain"), ("6.2", "section_6_2_plain")):
        label(section)
        parts.append(f"<!-- Draft: {locale}__{name}.md; unreviewed. -->\n\n" + READ(name, HERE, locale))
        if section == "6.2":
            parts.append(f"<!-- Draft: {locale}__section_6_2_dimensions.md; unreviewed summary. -->\n\n"
                         + READ("section_6_2_dimensions", HERE, locale))
        if section == "6.2":
            parts.append(f"<!-- Draft: {locale}__section_6_2_method.md; unreviewed. -->\n\n"
                         + READ("section_6_2_method", HERE, locale))
        if section == "6.2":
            parts.append(f"<!-- Draft: {locale}__section_6_2_risk.md; unreviewed. -->\n\n"
                         + READ("section_6_2_risk", HERE, locale))
            parts.append(f"<!-- Draft: {locale}__section_6_2_at_risk.md; unreviewed summary. -->\n\n"
                         + READ("section_6_2_at_risk", HERE, locale))
        if section == "6.1":
            parts.append(f"<!-- Draft: {locale}__section_6_1_labels.md; unreviewed. -->\n\n"
                         + READ("section_6_1_labels", HERE, locale))
        gap(section)
    add("section_7_opening", read("section_7_opening"))
    add("sections_7_1_7_3_limits", read("sections_7_1_7_3_limits"))
    opening, rules = CUT(read("section_8_rules_partial"), r"^\*\*Assignment rule")
    add("section_8_rules_partial", opening)
    add("section_8_chart", read("section_8_chart"))
    add("section_8_rules_partial (rules)", rules)
    add("section_8_table_labels", read("section_8_table_labels"))
    add("section_8_implementation", read("section_8_implementation"))
    gap("8")
    for name in ("section_9", "section_10", "section_11_guide_partial"):
        add(name, read(name))
    gap("11")
    parts.append("> **Review needed:** Check all excerpts, labels, tables, chart, "
                 "links and omitted Trace against the canonical source.")
    return "\n\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--locale", choices=[l for l in LOCALES if l != "id"])
    args = parser.parse_args()
    if (HERE / "index.jsonl").read_text(encoding="utf-8") != build_index.build():
        raise SystemExit("Assembly index is stale")
    locales = [args.locale] if args.locale else [l for l in LOCALES if l != "id"]
    for locale in locales:
        result = group_b(locale) if locale in GROUP_B else other(locale)
        output = HERE / f"{locale}__working.md"
        if args.check:
            if not output.exists() or output.read_text(encoding="utf-8") != result:
                raise SystemExit(f"Stale working draft: {locale}")
        else:
            output.write_text(result, encoding="utf-8")
    print(f"{len(locales)} working drafts {'checked' if args.check else 'generated'}.")


if __name__ == "__main__":
    main()
