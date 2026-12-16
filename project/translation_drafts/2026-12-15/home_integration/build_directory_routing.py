"""Build the unlocalized §6 routing supplement. Run with --check to verify."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from local_markdown_fragment_audit import anchors_in

SOURCE = ROOT / "core_03.000_definitions_home.md"
OUT = HERE / "directory_routing_english.json"
LOCALES = "ar bn es fa fr hi id ja ko mr pt ru ta te th tr ur vi zh".split()
GROUP_B = set("id ja ko mr pt ru".split())
ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^)#]+)#([^)]*)\)", re.M)


def build():
    text = SOURCE.read_text(encoding="utf-8")
    section = text.split("### 6. Compass and Definition Map", 1)[1].split(
        "### 7. Two Complete Definitions", 1
    )[0]
    entries = ENTRY.findall(section)
    if len(entries) != len({anchor for _, _, anchor in entries}):
        raise ValueError("Duplicate source directory anchor")
    routing = {}
    coverage = {}
    target_anchors = {}
    for lang in LOCALES:
        folder = HERE if lang in GROUP_B else HERE.parent / "home_other_locales"
        draft = (folder / f"{lang}__directory.md").read_text(encoding="utf-8")
        candidates = {}
        for label, target, anchor in ENTRY.findall(draft):
            if anchor in candidates:
                raise ValueError(f"Duplicate draft anchor: {lang} {anchor}")
            candidates[anchor] = label
        missing, english = [], []
        for label, target, anchor in entries:
            if target not in target_anchors:
                target_anchors[target] = anchors_in((ROOT / target).read_text(encoding="utf-8"))
            if anchor not in target_anchors[target]:
                raise ValueError(f"Missing source anchor: {target}#{anchor}")
            if anchor not in candidates:
                missing.append(anchor)
            elif candidates[anchor] == label:
                english.append(anchor)
            else:
                continue
            routing[anchor] = {"label": label, "target": f"{target}#{anchor}"}
        coverage[lang] = {"missing": missing, "english_label_match": english}
    # Preserve canonical source order, independent of locale iteration.
    routing = {a: routing[a] for _, _, a in entries if a in routing}
    return {
        "status": "English routing only; no localized label or semantic review is asserted",
        "source": SOURCE.name,
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "directory_entry_count": len(entries),
        "interpretation": "missing means absent anchor; english_label_match means exact English label, including possible shared names. Other labels remain unverified candidates.",
        "routes": routing,
        "locales": coverage,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rendered = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != rendered:
            raise SystemExit("Directory routing supplement is stale")
        print("Directory routing supplement matches current source and drafts.")
    else:
        OUT.write_text(rendered, encoding="utf-8")


if __name__ == "__main__":
    main()
