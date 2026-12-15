"""Generate an English-only routing reference for the Subcore 3-B drafts."""
import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = ROOT / "subcore_03.020_definition_integrity.md"
OUTPUT = HERE / "trace_routes_english.json"


def build():
    source = SOURCE.read_text(encoding="utf-8")
    widgets = []
    for match in re.finditer(r"(?ms)^<details>\n<summary>[^\n]*?(?:>Trace</span>|Subcore 3-B index)[\s\S]*?^</details>", source):
        body = match.group()
        links = []
        for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body):
            path, _, anchor = target.partition("#")
            if not (ROOT / (path or SOURCE.name)).is_file():
                raise ValueError(f"Missing target {target}")
            links.append({"english_label": label, "source_target": target})
        widgets.append({"english_markdown": body, "links": links})
    if len(widgets) != 4:
        raise ValueError(f"Expected three Trace widgets and one index, found {len(widgets)}")
    return {
        "source": SOURCE.name,
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "status": "English-only routing reference; targets relative to repository root",
        "locales": "ar bn es fa fr hi id ja ko mr pt ru ta te th tr ur vi zh".split(),
        "widgets": widgets,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    content = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if OUTPUT.read_text(encoding="utf-8") != content:
            raise SystemExit("Stale Trace routing reference")
        print("Trace routes match source")
    else:
        OUTPUT.write_text(content, encoding="utf-8")
