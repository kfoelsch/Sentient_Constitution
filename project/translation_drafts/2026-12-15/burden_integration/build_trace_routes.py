"""Generate the English-only Subcore 3-C Trace routing reference."""
import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = ROOT / "subcore_03.030_burden_traceability_verification.md"
OUTPUT = HERE / "trace_routes_english.json"


def build():
    source = SOURCE.read_text(encoding="utf-8")
    widgets = []
    for match in re.finditer(r"(?ms)^<details>\n<summary>[^\n]*>Trace</span>.*?^</details>", source):
        body = match.group()
        links = []
        for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body):
            path = target.partition("#")[0]
            if not (ROOT / (path or SOURCE.name)).is_file():
                raise ValueError(f"Missing target {target}")
            links.append({"english_label": label, "source_target": target})
        widgets.append({"english_markdown": body, "links": links})
    if len(widgets) != 4:
        raise ValueError(f"Expected four Trace widgets, found {len(widgets)}")
    return {
        "source": SOURCE.name,
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "status": "English-only reference; targets relative to repository root",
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
            raise SystemExit("Stale Trace reference")
        print("Trace reference matches source")
    else:
        OUTPUT.write_text(content, encoding="utf-8")
