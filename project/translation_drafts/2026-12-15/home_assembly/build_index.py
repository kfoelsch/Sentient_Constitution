"""Index existing Definitions Home drafts without assembling or editing them."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = HERE.parent
SOURCE = ROOT / "core_03.000_definitions_home.md"
OUTPUT = HERE / "assembly_index.json"
GROUP_B = "id ja ko mr pt ru".split()
OTHER = "ar bn es fa fr hi ta te th tr ur vi zh".split()

# Each entry names a staging input and the scope for which it is a candidate.
# These descriptions do not assert sentence-level fidelity or review.
GROUP = {
    "1": [("home_continuation/{l}__sections_1_3.md", "staged §1, partial")],
    "2": [("home_integration/{l}__sections_2_5_7.md", "staged §2 prose and grounding"),
          ("home_integration/{l}__article_references.md", "§2 Article labels and links")],
    "3": [("home_integration/{l}__sections_2_5_7.md", "staged §§3–3.1.5")],
    "4": [("home_integration/{l}__sections_2_5_7.md", "staged §§4–4.2")],
    "5": [("home_integration/{l}__sections_2_5_7.md", "staged §5")],
    "6": [("home_integration/{l}__compass_tables.md", "apex and band tables; measurement family"),
          ("home_continuation/{l}__measurement_family.md", "earlier §6 measurement-family draft"),
          ("home_continuation/{l}__sections_1_3.md", "staged §6 prose and directory guidance"),
          ("home_integration/{l}__directory.md", "current-target directory; some English labels")],
    "7": [("home_integration/{l}__sections_2_5_7.md", "§7 framing and partial localized examples")],
}
GROUP_GAPS = {
    "1": "Check opening widgets, links and scope against current source.",
    "2": "Check historical wording and mixed Article titles.",
    "3": "Check staged prose, full list structure and linked titles.",
    "4": "Check joint-scope wording and link labels.",
    "5": "Check all three guarantee statements and terminology.",
    "6": "Tables and many directory labels remain English or historical candidates.",
    "7": "Examples contain English or mixed fields, Trace and link titles; compare each canonical home.",
}
OTHER_INPUTS = {
    "1": [],
    "2": [("{l}__canonical_home_and_opening.md", "§2 plain line and canonical-home rules"),
          ("{l}__section_2_local_labels.md", "local-label amendment condition")],
    "3": [("{l}__canonical_home_and_opening.md", "§3 opening paragraph"),
          ("{l}__invocation_and_cluster_rules.md", "selected §3.1.5 passage only")],
    "4": [("{l}__invocation_and_cluster_rules.md", "selected §§4.1–4.2 passages")],
    "5": [("{l}__section_5_proof.md", "plain-language and three proof guarantees")],
    "6": [("{l}__section_6_compass_prose.md", "compass prose and measurement-family note"),
          ("{l}__directory.md", "current-target directory; some English labels")],
    "7": [("{l}__section_7_example_details.md", "selected §7.1 conditions and §7.2 owner floor/anti-bypass"),
          ("{l}__section_7_no_bypass_condition.md", "selected No-Bypass condition")],
}
OTHER_GAPS = {
    "1": "No dedicated current §1 draft identified in this input group.",
    "2": "Opening rationale, grounding and full paragraph alignment need comparison.",
    "3": "Most §§3.1–3.1.5, headings and links remain to assemble.",
    "4": "Joint-cluster explanation, lists, headings and links remain to assemble.",
    "5": "Check full source framing, titles and links.",
    "6": "No localized compass tables identified; many directory labels remain English.",
    "7": "Most formal fields, Trace and links remain missing; plain lines are separate.",
}


def build():
    locales = {}
    input_hashes = {}

    def record(path, scope):
        if not path.is_file():
            raise FileNotFoundError(path)
        relative = path.relative_to(ROOT).as_posix()
        input_hashes[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
        return {"path": relative, "candidate_scope": scope}

    for locale in GROUP_B + OTHER:
        group = locale in GROUP_B
        sections = {}
        for section in map(str, range(1, 8)):
            if group:
                inputs = [record(BASE / name.format(l=locale), scope)
                          for name, scope in GROUP[section]]
                gaps = GROUP_GAPS[section]
            else:
                inputs = [record(BASE / "home_other_locales" / name.format(l=locale), scope)
                          for name, scope in OTHER_INPUTS[section]]
                gaps = OTHER_GAPS[section]
                if section == "7":
                    plain = "section_7_binding_plain" if locale == "es" else "section_7_plain_new"
                    inputs.insert(0, record(BASE / "home_other_locales" / f"{locale}__{plain}.md",
                                            "§7.2 plain line only" if locale == "es" else "new §7.1–7.2 plain lines"))
                    if locale == "es":
                        gaps += " Spanish §7.1 plain line remains open."
            sections[section] = {"status": "partial-unreviewed" if inputs else "missing",
                                 "inputs": inputs, "gaps": gaps}
        locales[locale] = {"group": "B" if group else "other", "sections": sections}
    fallback = [
        record(BASE / "home_integration/canonical_examples_english.md",
               "English §7 examples only; canonical source controls"),
        record(BASE / "home_other_locales/section_7_source_reference.md",
               "English §7 reference only"),
        record(BASE / "home_integration/directory_routing_english.json",
               "English §6 routing only; not localized labels"),
    ]
    return {
        "source": SOURCE.relative_to(ROOT).as_posix(),
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "status": "Assembly index only. Inputs are unreviewed candidates, not complete translations.",
        "path_base": "repository root",
        "fallbacks": fallback,
        "locales": locales,
        "input_sha256": dict(sorted(input_hashes.items())),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    content = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding="utf-8") != content:
            raise SystemExit("Assembly index is missing or stale")
        print("Assembly index matches source and inputs")
    else:
        OUTPUT.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
