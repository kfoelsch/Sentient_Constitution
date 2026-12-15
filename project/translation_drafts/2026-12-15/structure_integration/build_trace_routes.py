"""Build the English-only Trace routing supplement from the canonical source."""
import argparse
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = ROOT / "subcore_03.010_definition_structure.md"
OUTPUT = HERE / "trace_routes_english.json"
GROUP_B = "id ja ko mr pt ru".split()
OTHER = "ar bn es fa fr hi ta te th tr ur vi zh".split()


def build():
    source = SOURCE.read_text(encoding="utf-8")
    traces = {}
    for match in re.finditer(r"(?ms)^<details>\n<summary><strong><span[^\n]*>Trace</span>.*?^</details>", source):
        before = source[:match.start()]
        heading = re.findall(r"^#{3,4} (\d+(?:\.\d+)?)(?:\.|(?= )) ", before, re.M)[-1]
        body = match.group()
        links = []
        for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", body):
            path, _, anchor = target.partition("#")
            file = ROOT / (path or SOURCE.name)
            if not file.is_file():
                raise ValueError(f"Missing target {target}")
            links.append({"english_label": label, "source_target": target})
        traces[heading] = {"english_markdown": body, "links": links}
    if set(traces) != {"1", "3.3", "4", "5"}:
        raise ValueError(f"Unexpected Trace sections: {list(traces)}")
    navigation = re.findall(r"^\*\*(Previous file|Next file):\*\* \[([^\]]+)\]\(([^)]+)\)", source, re.M)
    for _, _, target in navigation:
        if not (ROOT / target).is_file():
            raise ValueError(f"Missing navigation target {target}")
    return {
        "source": SOURCE.name,
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "status": "English-only fallback; no localized Trace prose is supplied by this manifest",
        "locales": {
            **{locale: "partial integrated draft; English explanations and external labels may remain" for locale in GROUP_B},
            **{locale: "partial excerpts; Trace and navigation require localization and integration" for locale in OTHER},
        },
        "traces": traces,
        "navigation": [{"english_label": label, "source_target": target} for label, _, target in navigation],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    content = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        if OUTPUT.read_text(encoding="utf-8") != content:
            raise SystemExit("Trace routing supplement is stale")
        print("Trace routing supplement matches source")
    else:
        OUTPUT.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
