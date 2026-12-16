"""Index existing standing-measurement excerpts without modifying their text."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from local_markdown_fragment_audit import anchors_in, github_slug

SOURCE = ROOT / "subcore_10.040_standing_measurement.md"
SOURCE_SHA256 = "45c4c1db697f17a9772f6de875d31e09db26627b07d47e7778709a526a9aa1c8"
LOCALES = "ar bn es fa fr hi id ja ko mr pt ru ta te th tr ur vi zh".split()
GROUP_B = set("id ja ko mr pt ru".split())
SECTION4_LOCALES = set("ar bn es fa fr hi ta te th tr ur vi zh".split())

# A shared file can span more than one section. Its text must be divided
# at the source boundaries during assembly, never copied twice wholesale.
# Each tuple holds the section, Group B paths, other-locale paths, and gaps.
ROWS = [
    ("2", ["section_2"], ["section_2_plain", "section_2_explanation_grounding"],
     "Trace and exact grounding labels need review."),
    ("3", ["section_3_1"], ["section_3_1"],
     "Opening and §3.1; check mixed headings and Trace."),
    ("3.1", ["section_3_1"], ["section_3_1"],
     "Baseline prose; verify exact terminology."),
    ("3.2", ["sections_3_2_3_3"], ["section_3_2_limits_partial"],
     "Other locales lack the remaining rights-trade limits and public-health exception; list structure needs review."),
    ("3.3", ["sections_3_2_3_3"], ["section_3_3"],
     "Scope and routing; verify source links and list structure."),
    ("3.4", ["continuation:section_3_4"], [],
     "Other locales have no current-source excerpt; Group B omits source links in some prose."),
    ("4", ["section_4_prose"], [],
     "Other locales lack current-source prose for §§4–6."),
    ("4.1", ["section_4_prose", "tables_4_1_4_2"], [],
     "Split shared files at §4.1; reconcile table labels and no-offset reminder."),
    ("4.2", ["section_4_prose", "tables_4_1_4_2"], [],
     "Split shared files at §4.2 and interleave the scaling table before item 3."),
    ("4.2.1", ["sections_4_2_1_4_2_2_opening"], [],
     "Check table and route terminology against the current source."),
    ("4.2.2", ["sections_4_2_1_4_2_2_opening", "sections_4_2_2_tables_partial",
                "section_4_2_2_final_rows", "boundary_and_section_5_opening"], [],
     "Append final rows to the responsibility table; skip duplicate reused rows. Review conduct and attribution terms."),
    ("5", ["boundary_and_section_5_opening", "section_5_descriptor_rule"], [],
     "Split the preceding boundary from §5; verify rule placement."),
    ("5.1", ["section_5_1"], [],
     "Catalog prose and routing only; detailed descriptors live in Subcore 10-C."),
    ("5.2", ["section_5_2"], [],
     "Catalog prose and routing only; detailed descriptors live in Subcore 10-C."),
    ("6", ["section_6_opening"], [],
     "Slot grammar introduction; verify Trace and headings."),
    ("6.1", ["section_6_1"], [],
     "Table headers and headings retain English in places."),
    ("6.2", ["section_6_2_prose", "section_6_2_table", "lequ_at_risk"], [],
     "Interleave the scaling table and risk rules in source order; review labels and uncertainty language."),
    ("7", ["section_7_opening"], ["section_7_opening"],
     "Trace and linked titles retain English in places."),
    ("7.1", ["sections_7_1_7_3_limits"], ["sections_7_1_7_3_limits"],
     "Shared excerpt; split at each subsection. Headings may remain English."),
    ("7.2", ["sections_7_1_7_3_limits"], ["sections_7_1_7_3_limits"],
     "Shared excerpt; verify canonical routing and headings."),
    ("7.3", ["sections_7_1_7_3_limits"], ["sections_7_1_7_3_limits"],
     "Application limits follow this subsection; check scope and links."),
    ("8", ["section_8_rules_partial", "section_8_table_labels", "section_8_chart",
           "section_8_implementation"],
          ["section_8_rules_partial", "section_8_table_labels", "section_8_chart",
           "section_8_implementation"],
     "Mixed English headings and units; reconcile rules, table, chart and implementation note in source order. Chart is a draft."),
    ("9", ["section_9"], ["section_9"],
     "Headings and linked labels may remain English."),
    ("10", ["section_10"], ["section_10"],
     "Illustration summaries only; compare each example and its links."),
    ("11", ["section_11_guide_partial"], ["section_11_guide_partial"],
     "Compact owner/effect tables; check every row and source link. Headings retain English."),
    ("11.1", ["section_11_guide_partial"], ["section_11_guide_partial"],
     "Shared excerpt; check distinctions and labels independently."),
]


def path_for(locale, name):
    if name.startswith("assembly:"):
        return HERE / f"{locale}__{name.split(':', 1)[1]}.md"
    folder = "standing_fresh" if locale in GROUP_B else "standing_other_locales"
    if name.startswith("continuation:"):
        folder, name = "standing_continuation", name.split(":", 1)[1]
    return HERE.parent / folder / f"{locale}__{name}.md"


def build():
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA256:
        raise ValueError("Source changed; review excerpt mapping before updating the source pin")
    source = SOURCE.read_text(encoding="utf-8")
    anchors = anchors_in(source)
    headings = {}
    for line in source.splitlines():
        match = re.match(r"^#{3,5} (\d+(?:\.\d+)*)[. ]", line)
        if match:
            headings[match.group(1)] = github_slug(line.lstrip("# "))
    records = []
    for locale in LOCALES:
        for section, group_b, other, gap in ROWS:
            names = group_b if locale in GROUP_B else other
            if locale in SECTION4_LOCALES and section in ("6", "6.1", "6.2"):
                names = [f"assembly:section_{section.replace('.', '_')}_plain"]
                gap = "Plain prose only. Slot labels, scaling table, detailed rules and Trace remain open."
            if locale in SECTION4_LOCALES and section == "6.2":
                names.extend(["assembly:section_6_2_method", "assembly:section_6_2_dimensions", "assembly:section_6_2_risk", "assembly:section_6_2_at_risk", "assembly:section_6_2_exclusions"])
                gap = "English summary of exclusions, attribution, calibration and force limits. Translate and check against source; full wording and Trace remain open."
            if locale in SECTION4_LOCALES and section == "6.1":
                names.append("assembly:section_6_1_labels")
                if locale in {"ar", "es", "fr", "tr", "zh"}:
                    gap = "Translated display-label candidates; verify terminology. Table layout and label meaning require fluent review."
                else:
                    gap = "English display labels retained. Translate and review the labels. Table layout remains to be checked."
            if locale in SECTION4_LOCALES and section in ("5.1", "5.2"):
                names = [f"assembly:section_{section.replace('.', '_')}_catalog"]
                gap = "Catalog routing prose only. Check links, domain names, and full source wording."
            if locale in SECTION4_LOCALES and section == "5":
                names = ["assembly:section_5_plain", "assembly:section_5_rule"]
                gap = "Introduction and descriptor rule drafts. Trace and catalog text remain open."
            if locale in SECTION4_LOCALES and section == "4.2.2":
                names = ["assembly:section_4_2_2_summary"]
                gap = ("Translated candidate; verify conduct/attribution distinctions, linked targets, and table details against source."
                       if locale in {"ar", "bn"} else "English summary pending translation. Check conduct categories, attribution exceptions, misaligned-reward routing, and table details against source.")
            if locale in SECTION4_LOCALES and section in ("4.2", "4.2.1"):
                names = ["assembly:section_4_2"]
                gap = "Prose or list draft; compare the source table, labels, links and conditions."
            if locale in SECTION4_LOCALES and section in ("4", "4.1"):
                names = ["assembly:section_4_4_1"]
                gap = ("Prose draft only. Check Trace and table structure against the source."
                       if section == "4" else "Check the result fields and no-offset reminder.")
            paths = [path_for(locale, name) for name in names]
            for path in paths:
                if not path.is_file():
                    raise ValueError(f"Missing excerpt: {path}")
            anchor = headings[section]
            if anchor not in anchors:
                raise ValueError(f"Missing source anchor: {anchor}")
            records.append({
                "locale": locale, "section": section,
                "source": f"../../../../{SOURCE.name}#{anchor}",
                "state": "partial_unreviewed" if paths else "missing",
                "excerpts": [str(Path("..") / p.relative_to(HERE.parent)) for p in paths],
                "review": gap,
            })
    return "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n"
                   for row in records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = HERE / "index.jsonl"
    rendered = build()
    if args.check:
        if not output.exists() or output.read_text(encoding="utf-8") != rendered:
            raise SystemExit("Standing assembly index is stale")
        print("Standing assembly index matches source anchors and excerpt paths.")
    else:
        output.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
