#!/usr/bin/env python3
"""Audit the Implementation widget and inline line (NAV-IMPL-WIDGET-01).

``tools/architecture/implementation_map.json`` lists units (a core section or Article) and the
implementation files that own their detail. For each unit the audit requires:

* exactly one owner: a single inline ``Implementation:`` line, no widget;
* two or more owners: a collapsed ``Implementation (non-operative)`` widget, one bullet per
  owner in registry order, followed by ``<br>``; no ``<br>`` sits between it and the widgets above
  it (NAV-DAC-12-SPACER: one ``<br>`` after the last widget of a stack);
* the widget or line sits last in the unit's opening stack (after Trace and O/M/A/C), before
  the first prose;
* every row is ``[Title](path#anchor)`` with the owner file's own title and the anchor of its first
  heading; an owner registered with a section ("CI-19.205 §7") shows that section's title and
  links that section's heading (move 1291);
* NAV-IMPL-SECTION-01: when the unit's Trace cites exactly one section of an owner the registry
  lists whole, the registry must name that section, so the link lands on the text it carries out;
* an owner's ``Core home`` is the unit's chapter, unless the registry gives a ``why``;
* no Implementation widget or line appears anywhere that the registry does not list;
* a body item labeled "Implementation…:" (for example "Implementation:", "Implementation detail:",
  "Implementation routing:") that names an implementation file (a CI, CS, CJS, or CF ID) sits
  under a registered unit whose widget or inline line lists that file (move 1282). Such an item
  is a prose list of implementation files, which belongs in the widget; an operative sentence that
  hands detail to a file may stay, once the unit's widget lists it. Lines inside a widget
  (Trace, O/M/A/C, a definition card) are not read for this check, and a Chapter Three definition
  entry may name the file instead on an "Implementation owner" line of its own Trace.
  Pointer sentences ("see CS-…", "the mechanics live in CF-…") and "Where the details live:"
  items are caught by the sibling rule NAV-IMPL-PROSE-01 (``implementation_prose_audit.py``).

Coverage (implementation files in no unit) is reported, not gated, while the rollout is partial.
``--write`` inserts the block for a unit that has none. The audit reads every corpus file.
"""

from __future__ import annotations

from corpus_paths import numbered_subcore_paths

import argparse
import glob
import json
import posixpath
import re
import sys
from pathlib import Path

REGISTRY = "tools/architecture/implementation_map.json"
SUMMARY = "Implementation (non-operative)"
SUMMARY_LINE = f'<summary><strong><span style="color: #2563eb;">{SUMMARY}</span></strong></summary>'
INLINE_PREFIX = '<strong><span style="color: #2563eb;">Implementation:</span></strong> '
OLD_INLINE_PREFIX = "Implementation: "
ID_RE = re.compile(r"^(CJS|CS|CI|CF)-(\d+)\.(\d+)(?: §(\d+(?:\.\d+)*))?$")
SECTION_CITE_RE = re.compile(r"\b((?:CJS|CS|CI|CF)-\d+\.\d+) §(\d+(?:\.\d+)*)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.*?)\s*$")
ROW_RE = re.compile(r"^\[(?P<title>.+)\]\((?P<path>[^)#\s]+)#(?P<anchor>[^)\s]+)\)$")
ENTRY_RE = re.compile(r"\[[^\]]+\]\([^)\s]+\)")
ANCHOR_ID_RE = re.compile(r'<a id="([^"]+)"')


def slug(heading: str) -> str:
    text = re.sub(r"<[^>]+>", "", heading).strip().lower()
    text = re.sub(r"[^\w\s\-]", "", text)
    return re.sub(r"\s", "-", text)


def owner_info(root: Path, ident: str) -> dict | None:
    match = ID_RE.match(ident)
    if not match:
        return None
    prefix, chapter, section, part = match.group(1).lower(), int(match.group(2)), match.group(3), match.group(4)
    found = sorted(glob.glob(str(root / f"corpus_*/{prefix}_{chapter:02d}.{section}_*.md")))
    if len(found) != 1:
        return None
    path = Path(found[0])
    text = path.read_text(encoding="utf-8")
    heading = next((line for line in text.split("\n") if HEADING_RE.match(line)), "")
    h1 = HEADING_RE.match(heading).group(1) if heading else ""
    title = h1.split(":", 1)[1].strip() if re.match(r"^(CJS|CS|CI|CF)-\d+\.\d+:", h1) else h1
    anchors = {slug(m.group(1)) for line in text.split("\n") for m in [HEADING_RE.match(line)] if m}
    anchors |= set(ANCHOR_ID_RE.findall(text))
    anchor = slug(h1)
    if part:
        # A section owner ("CI-19.205 §7"): the row names and links that section (move 1291).
        base = ident.split(" ", 1)[0]
        sec_re = re.compile(rf"^{re.escape(base)} §{re.escape(part)}(?::|\s)\s*(.*)$")
        sec = next((m for line in text.split("\n") if (h := HEADING_RE.match(line)) and (m := sec_re.match(h.group(1)))), None)
        if sec is None:
            return None
        title, anchor = sec.group(1).strip(), slug(sec.group(0))
    home = re.search(r"^Core home: (\d+)", text, re.MULTILINE)
    return {
        "path": path.relative_to(root).as_posix(),
        "title": title,
        "anchor": anchor,
        "anchors": anchors,
        "home": home.group(1) if home else None,
    }


def render(infos: list[dict]) -> list[str]:
    entries = [f"[{info['title']}]({info['path']}#{info['anchor']})" for info in infos]
    if len(entries) == 1:
        return [f"{INLINE_PREFIX}{entries[0]}.", ""]
    return ["<details>", SUMMARY_LINE, ""] + [f"- {entry}" for entry in entries] + ["", "</details>", "<br>", ""]


def opening_stack(lines: list[str], heading_index: int) -> tuple[list[tuple[int, int]], int]:
    """Return the widgets of the opening stack as (start, end) and the index after the stack."""
    widgets: list[tuple[int, int]] = []
    i = heading_index + 1
    after = i
    while i < len(lines):
        stripped = lines[i].strip()
        if stripped == "" or stripped == "<br>" or re.match(r'<a id="[^"]*"></a>$', stripped):
            i += 1
            after = i
            continue
        # An inline Definition line is part of the stack (rule 12 spacer treats it as a stacked widget).
        if stripped.startswith('<strong><span style="color: #2563eb;">Definition:</span></strong>'):
            i += 1
            after = i
            continue
        if stripped == "<details>":
            end = next((k for k in range(i, len(lines)) if lines[k].strip() == "</details>"), None)
            if end is None:
                break
            widgets.append((i, end))
            i = end + 1
            after = i
            continue
        break
    return widgets, after


def corpus_files(root: Path) -> list[Path]:
    return sorted(
        list(root.glob("core_*.md"))
        + numbered_subcore_paths(root)
        + list(root.glob("definitions/*.md"))
        + list(root.glob("corpus_*.md"))
        + list(root.glob("corpus_*/*.md"))
    )


PROSE_LABEL_RE = re.compile(r"^(\s*)(?:- )?(?:\*\*|\*)?Implementation\b[^:\n]{0,40}:")
PROSE_ID_RE = re.compile(r"\b(?:CJS|CS|CI|CF)-\d+\.\d+")


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip())


def prose_items(lines: list[str]) -> list[tuple[int, list[str]]]:
    """Body items labeled "Implementation…:" outside widgets, with the IDs their block names."""
    found: list[tuple[int, list[str]]] = []
    depth = 0
    for i, line in enumerate(lines):
        stripped = line.strip()
        depth += stripped.count("<details") - stripped.count("</details>")
        if depth > 0 or line.startswith((INLINE_PREFIX, "Implementation: [")):
            continue
        match = PROSE_LABEL_RE.match(line)
        if not match:
            continue
        indent = len(match.group(1))
        label_only = len(stripped) < 45 and stripped.endswith((":", ":**"))
        block = [line]
        for k in range(i + 1, len(lines)):
            nxt = lines[k]
            if not nxt.strip():
                ahead = next((x for x in lines[k + 1 :] if x.strip()), "")
                if _indent(ahead) > indent or (label_only and k == i + 1):
                    continue
                break
            if _indent(nxt) <= indent and not (label_only and nxt.lstrip().startswith("- ") and _indent(nxt) == indent):
                break
            block.append(nxt)
        ids = sorted(set(PROSE_ID_RE.findall(" ".join(block))))
        if ids:
            found.append((i, ids))
    return found


def trace_owners(lines: list[str], heading: str) -> set[str]:
    """IDs that an "Implementation owner" line in the unit's own Trace names (the definition-entry form)."""
    hits = find_heading(lines, heading)
    if len(hits) != 1:
        return set()
    widgets, _ = opening_stack(lines, hits[0])
    ids: set[str] = set()
    for start, end in widgets:
        reading = False
        for line in lines[start:end]:
            if line.startswith("- "):
                reading = line.startswith("- Implementation")
            if reading:
                ids |= set(PROSE_ID_RE.findall(line))
    return ids


def ancestor_headings(lines: list[str], index: int) -> list[str]:
    """Headings that contain line ``index``: the nearest one and each shallower one above it."""
    chain: list[str] = []
    level = 7
    for k in range(index, -1, -1):
        match = re.match(r"^(#{1,6})\s+(.*?)\s*$", lines[k])
        if match and len(match.group(1)) < level:
            chain.append(match.group(2))
            level = len(match.group(1))
            if level == 1:
                break
    return chain


def find_heading(lines: list[str], heading: str) -> list[int]:
    return [i for i, line in enumerate(lines) if (m := HEADING_RE.match(line)) and m.group(1) == heading]


def audit(root: Path, registry: dict, write: bool = False) -> tuple[list[str], dict]:
    findings: list[str] = []
    chapters = json.loads((root / "tools/architecture/chapter_numbers.json").read_text(encoding="utf-8"))["chapters"]
    home_of = {c["destination_file"]: c["core_home"] for c in chapters if c.get("layer") == "CORE"}
    claimed: dict[str, set[int]] = {}
    covered: set[str] = set()
    for unit in registry.get("units", []):
        name, heading, owners = unit["file"], unit["heading"], unit["owners"]
        path = root / name
        if not path.is_file():
            findings.append(f"{REGISTRY}: {name} does not exist")
            continue
        infos = []
        for ident in owners:
            info = owner_info(root, ident)
            if info is None:
                findings.append(f"{REGISTRY}: {name} / {heading}: owner {ident} is not one implementation file")
                continue
            if info["home"] != home_of.get(name) and not unit.get("why"):
                findings.append(f"{name}: {heading}: owner {ident} has Core home {info['home']}, the unit is in chapter {home_of.get(name)}; give a 'why' or remove it")
            covered.add(info["path"])
            import os
            infos.append(dict(info, path=os.path.relpath(info["path"], path.parent.relative_to(root))))
        if len(infos) != len(owners):
            continue
        lines = path.read_text(encoding="utf-8").split("\n")
        hits = find_heading(lines, heading)
        if len(hits) != 1:
            findings.append(f"{name}: heading '{heading}' found {len(hits)} times, expected once")
            continue
        widgets, after = opening_stack(lines, hits[0])
        impl_widgets = [w for w in widgets if lines[w[0] + 1].strip() == SUMMARY_LINE]
        inline = lines[after].startswith((INLINE_PREFIX, OLD_INLINE_PREFIX)) if after < len(lines) else False
        label = f"{name}: {heading}"
        # A link should land on the text it carries out: when the unit's Trace cites one section of a
        # file the registry lists whole, the registry names that section instead (move 1291).
        stack_text = "\n".join(
            "\n".join(lines[s : e + 1]) for s, e in widgets if lines[s + 1].strip() != SUMMARY_LINE)
        cited: dict[str, set[str]] = {}
        for base, part in SECTION_CITE_RE.findall(stack_text):
            cited.setdefault(base, set()).add(part)
        for ident in owners:
            if " " not in ident and len(cited.get(ident, set())) == 1:
                part = next(iter(cited[ident]))
                findings.append(f"{label}: NAV-IMPL-SECTION-01: the Trace cites {ident} §{part} only; register the owner as '{ident} §{part}' so the link lands on that section")
        if write and not impl_widgets and not inline:
            if widgets:
                # No <br> between stacked widgets and an Implementation widget or inline Implementation line.
                last_end = widgets[-1][1]
                tail = [x for x in lines[last_end + 1 : after] if x.strip() != "<br>"]
                while tail and not tail[0].strip():
                    tail.pop(0)
                lines[last_end + 1 : after] = [""] + render(infos) + tail
            else:
                lines[after:after] = render(infos)
            path.write_text("\n".join(lines), encoding="utf-8")
            widgets, after = opening_stack(lines, hits[0])
            impl_widgets = [w for w in widgets if lines[w[0] + 1].strip() == SUMMARY_LINE]
            inline = lines[after].startswith((INLINE_PREFIX, OLD_INLINE_PREFIX)) if after < len(lines) else False
        one = len(infos) == 1
        if one:
            if impl_widgets:
                findings.append(f"{label}: NAV-IMPL-WIDGET-01: one owner takes an inline 'Implementation:' line, not a widget")
            if not inline:
                findings.append(f"{label}: NAV-IMPL-WIDGET-01: missing the inline 'Implementation:' line after the opening widgets")
            else:
                claimed.setdefault(name, set()).add(after)
                if not lines[after].startswith(INLINE_PREFIX):
                    findings.append(
                        f"{label}: NAV-IMPL-WIDGET-01: inline Implementation line must use the blue widget style "
                        f"('{INLINE_PREFIX.strip()} ...')"
                    )
                if widgets and any(lines[k].strip() == "<br>" for k in range(widgets[-1][1] + 1, after)):
                    findings.append(
                        f"{label}: NAV-IMPL-WIDGET-01: remove <br> between the preceding widget and the inline Implementation line"
                    )
                entries = ENTRY_RE.findall(lines[after])
                findings.extend(check_rows(label, entries, infos))
        else:
            if inline:
                findings.append(f"{label}: NAV-IMPL-WIDGET-01: two or more owners take a widget, not an inline line")
            if len(impl_widgets) != 1:
                findings.append(f"{label}: NAV-IMPL-WIDGET-01: needs one 'Implementation (non-operative)' widget, found {len(impl_widgets)}")
            else:
                start, end = impl_widgets[0]
                claimed.setdefault(name, set()).add(start)
                if widgets[-1] != impl_widgets[0]:
                    findings.append(f"{label}: NAV-IMPL-WIDGET-01: the Implementation widget must be last in the opening stack, after Trace and O/M/A/C")
                rows = [line[2:] for line in lines[start + 2 : end] if line.startswith("- ")]
                findings.extend(check_rows(label, rows, infos))
                follow = next((lines[k].strip() for k in range(end + 1, len(lines)) if lines[k].strip()), "")
                if follow != "<br>":
                    findings.append(f"{label}: NAV-IMPL-WIDGET-01: a <br> must follow the Implementation widget, as it follows O/M/A/C")
    listed: dict[tuple[str, str], set[str]] = {}
    for unit in registry.get("units", []):
        listed[(unit["file"], unit["heading"])] = {o.split(" ", 1)[0] for o in unit["owners"]}
    for path in corpus_files(root):
        rel = path.relative_to(root).as_posix()
        if not (rel.startswith("core_") or rel.startswith("subcore_")):
            continue
        lines = path.read_text(encoding="utf-8").split("\n")
        for index, ids in prose_items(lines):
            owners: set[str] = set()
            for heading in ancestor_headings(lines, index):
                owners |= listed.get((rel, heading), set())
                owners |= trace_owners(lines, heading)
            missing = [ident for ident in ids if ident not in owners]
            if missing:
                findings.append(
                    f"{rel}:{index + 1}: NAV-IMPL-WIDGET-01: an 'Implementation' item names {', '.join(missing)} in prose; "
                    f"register the unit in {REGISTRY} so its widget or inline line lists the file, and keep only operative text in the body"
                )
    for path in corpus_files(root):
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8").split("\n")
        for number, line in enumerate(text):
            is_widget = line.strip() == SUMMARY_LINE
            is_inline = line.startswith((INLINE_PREFIX, OLD_INLINE_PREFIX))
            if not (is_widget or is_inline):
                continue
            key = number - 1 if is_widget else number
            if key not in claimed.get(rel, set()):
                findings.append(f"{rel}:{number + 1}: NAV-IMPL-WIDGET-01: Implementation widget or line is not in {REGISTRY}")
    return findings, {"covered": sorted(covered)}


def check_rows(label: str, rows: list[str], infos: list[dict]) -> list[str]:
    findings: list[str] = []
    if len(rows) != len(infos):
        return [f"{label}: NAV-IMPL-WIDGET-01: expected {len(infos)} implementation entries, found {len(rows)}"]
    for row, info in zip(rows, infos):
        match = ROW_RE.match(row.strip())
        if not match:
            findings.append(f"{label}: NAV-IMPL-WIDGET-01: entry is not '[Title](path#anchor)': {row[:80]}")
            continue
        if match.group("path") != info["path"]:
            findings.append(f"{label}: NAV-IMPL-WIDGET-01: entry order or target differs from the registry at {info['path']}")
        elif match.group("title") != info["title"]:
            findings.append(f"{label}: NAV-IMPL-WIDGET-01: title '{match.group('title')}' is not the owner's title '{info['title']}' (the file's, or its section's when the registry names one)")
        elif match.group("anchor") not in info["anchors"]:
            findings.append(f"{label}: NAV-IMPL-WIDGET-01: #{match.group('anchor')} is not a heading or anchor in {info['path']}")
        elif match.group("anchor") != info["anchor"]:
            findings.append(f"{label}: NAV-IMPL-WIDGET-01: the entry links #{match.group('anchor')}, the registry owner's heading is #{info['anchor']}")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Repository root (default: .).")
    parser.add_argument("--write", action="store_true", help="Insert the block for a unit that has none.")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    registry = json.loads((root / REGISTRY).read_text(encoding="utf-8"))
    findings, info = audit(root, registry, write=args.write)
    if findings:
        print("FAIL: implementation widgets")
        for finding in findings:
            print(f"  {finding}")
        return 1
    print(f"PASS: implementation widgets: {len(registry['units'])} units match the registry; {len(info['covered'])} implementation files listed (coverage is reported, not gated).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
