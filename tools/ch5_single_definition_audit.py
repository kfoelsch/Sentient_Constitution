#!/usr/bin/env python3
"""Audit Chapter Three single-definition and directory invariants.

The rule enforced here is intentionally simple:

- each visible Chapter Three definition label appears once;
- the non-operative directory has separate Definitions A-Z and Clusters A-Z
  lists, with no duplicate display labels;
- placeholder-only O/E/C shells are forbidden;
- a linked term appears in at most one ``Cluster members.`` roster.

HTML anchors and Markdown fragments are treated only as navigation targets.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from ch5_paths import CH5_ALL, CH5_INDEX as CH5_PART_A, CH5_BANDS, CH5_APEX

from heading_anchor_href import normalize_href

HEADING_RE = re.compile(r"^(#{3,5})\s+(.+)$")
ANCHOR_RE = re.compile(r'<a id="([^"]+)"></a>')
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
DIR_ROW_RE = re.compile(r"^-\s+\[([^\]]+)\]\(([^)]+)\)\s*$")

SECTION1_HEADING = "### 1. Independent Definitions"
DEFINITIONS_HEADING = "#### Definitions A-Z"
CLUSTERS_HEADING = "#### Clusters A-Z"

PLACEHOLDER_PATTERNS = (
    "canonical definition is in",
    "non-canonical pointer",
    "placeholder preserves",
    "alphabetical locator stub",
    "retained title is an alphabetical locator",
)


@dataclass(frozen=True)
class Entry:
    label: str
    href: str
    file: str
    line: int
    body: str


@dataclass(frozen=True)
class ClusterHead:
    label: str
    href: str
    file: str
    line: int


@dataclass(frozen=True)
class DirectoryRow:
    label: str
    href: str
    line: int
    list_name: str


@dataclass(frozen=True)
class ClusterMember:
    label: str
    href: str
    target: str
    owner: str
    line: int


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", default=".", help="Repository root.")
    return p.parse_args()


def auto_anchor(label: str) -> str:
    out = label.strip().lower()
    out = re.sub(r"[^\w\s-]", "", out)
    out = re.sub(r"\s+", "-", out)
    out = re.sub(r"-+", "-", out)
    return out.strip("-")


def previous_entry_anchor(lines: list[str], heading_idx: int) -> str | None:
    anchors: list[str] = []
    idx = heading_idx - 1
    while idx >= 0:
        stripped = lines[idx].strip()
        if not stripped:
            idx -= 1
            continue
        match = ANCHOR_RE.match(stripped)
        if match:
            anchors.append(match.group(1))
            idx -= 1
            continue
        if stripped == "---":
            idx -= 1
            continue
        break
    return anchors[0] if anchors else None


def body_until_next_heading(lines: list[str], heading_idx: int, max_depth: int) -> str:
    body: list[str] = []
    for idx in range(heading_idx + 1, len(lines)):
        stripped = lines[idx].strip()
        match = HEADING_RE.match(stripped)
        if (
            match
            and len(match.group(1)) <= max_depth
            and not match.group(2).strip().startswith("In plain terms:")
        ):
            break
        body.append(lines[idx])
    return "\n".join(body)


def owns_oec(body: str) -> bool:
    # Recognize both the letter markers (- O: / - A: / - C:) and the
    # reader-facing guidepost headers used by measurement-migrated terms
    # (What it is / How to measure and assess / What must hold).
    has_o = bool(
        re.search(r"^-\s+(?:\*\*)?O(?::|\*\*:)", body, re.MULTILINE)
        or re.search(r"^-\s+\*\*What it is\*\*", body, re.MULTILINE)
    )
    has_ec = bool(
        re.search(r"^-\s+(?:\*\*)?[AC](?::|\*\*:)", body, re.MULTILINE)
        or re.search(
            r"^-\s+\*\*(?:How to measure and assess|What must hold)\*\*",
            body,
            re.MULTILINE,
        )
    )
    return has_o and has_ec


def href_for(file_name: str, anchor: str | None, label: str) -> str:
    fragment = anchor or auto_anchor(label)
    if file_name == CH5_PART_A:
        return f"#{fragment}"
    return f"{file_name}#{fragment}"


def is_definition(prefix: str, lines: list[str], idx: int) -> bool:
    """Member and independent IDs identify entries. Some group titles are also indexed."""
    return bool(re.fullmatch(r"Def\.[OPACI](?:-I\d+|(?:-S)?\d+\.\d+)", prefix)
                or (re.fullmatch(r"Def\.[OPACI]-S\d+", prefix)
                    and "<!-- directory entry -->" in lines[idx+1:idx+3]))


def collect_entries_and_clusters(root: Path) -> tuple[list[Entry], list[ClusterHead]]:
    entries: list[Entry] = []
    clusters: list[ClusterHead] = []
    for file_name in CH5_ALL:
        if file_name == CH5_PART_A:
            continue
        path = root / file_name
        lines = path.read_text(encoding="utf-8").splitlines()
        for idx, raw in enumerate(lines):
            stripped = raw.strip()
            match = HEADING_RE.match(stripped)
            if not match:
                continue
            depth = len(match.group(1))
            label = match.group(2).strip()
            if label.startswith("In plain terms:"):
                continue

            prefix, _, name = label.partition(" ")
            if re.fullmatch(r"Def\.[OPACI]\d+", prefix):
                clusters.append(ClusterHead(label=label, href=href_for(
                    file_name, previous_entry_anchor(lines, idx), label),
                    file=file_name, line=idx+1))
                continue
            if not is_definition(prefix, lines, idx):
                continue
            label = name
            body = body_until_next_heading(lines, idx, depth)
            if owns_oec(body):
                entries.append(
                    Entry(
                        label=label,
                        href=href_for(file_name, previous_entry_anchor(lines, idx), label),
                        file=file_name,
                        line=idx + 1,
                        body=body,
                    )
                )
    return entries, clusters


def parse_directory(root: Path) -> tuple[list[DirectoryRow], list[str]]:
    path = root / CH5_PART_A
    lines = path.read_text(encoding="utf-8").splitlines()
    violations: list[str] = []
    try:
        defs_idx = next(i for i, line in enumerate(lines) if line.strip() == DEFINITIONS_HEADING)
        clusters_idx = next(i for i, line in enumerate(lines) if line.strip() == CLUSTERS_HEADING)
    except StopIteration:
        return [], [f"{path}: directory must contain '{DEFINITIONS_HEADING}' and '{CLUSTERS_HEADING}'"]
    if clusters_idx <= defs_idx:
        violations.append(f"{path}: '{CLUSTERS_HEADING}' must follow '{DEFINITIONS_HEADING}'")

    rows: list[DirectoryRow] = []

    def scan(start: int, end: int, list_name: str) -> None:
        for idx in range(start + 1, end):
            stripped = lines[idx].strip()
            if not stripped or stripped.startswith("<a id="):
                continue
            if stripped.startswith("#### "):
                continue
            if stripped == "</details>":
                break
            if stripped.startswith("- "):
                match = DIR_ROW_RE.match(stripped)
                if not match:
                    violations.append(f"{path}:{idx + 1}: malformed directory row: {stripped}")
                    continue
                rows.append(
                    DirectoryRow(
                        label=match.group(1).strip(),
                        href=match.group(2).strip(),
                        line=idx + 1,
                        list_name=list_name,
                    )
                )

    details_end = next(
        (i for i in range(clusters_idx + 1, len(lines)) if lines[i].strip() == "</details>"),
        len(lines),
    )
    scan(defs_idx, clusters_idx, "Definitions A-Z")
    scan(clusters_idx, details_end, "Clusters A-Z")
    return rows, violations


def normalized_sort_key(label: str, *, cluster: bool = False) -> str:
    if cluster:
        label = re.sub(r"^Def\.[OPACI]\d+\s+", "", label)
    return label.casefold()


def sorted_violations(rows: list[DirectoryRow]) -> list[str]:
    violations: list[str] = []
    for list_name, cluster in (("Definitions A-Z", False), ("Clusters A-Z", True)):
        subset = [row for row in rows if row.list_name == list_name]
        prev: DirectoryRow | None = None
        prev_key = ""
        for row in subset:
            key = normalized_sort_key(row.label, cluster=cluster)
            if prev is not None and key < prev_key:
                violations.append(
                    f"{CH5_PART_A}:{row.line}: {list_name} row '{row.label}' "
                    f"should sort before '{prev.label}'"
                )
            prev = row
            prev_key = key
    return violations


def chapter_five_member_target(href: str) -> str | None:
    """Return the canonical Chapter Three target for a cluster-member href.

    Cluster rosters may point to definitions in any Chapter Three part. A local
    fragment in the dependent-clusters file is still a Chapter Three definition
    target, so compare it as part C rather than comparing only display labels.
    """
    if href.startswith("#"):
        return f"{CH5_BANDS[0]}{href}"
    if "#" not in href:
        return None
    file_name, fragment = href.split("#", 1)
    if file_name in CH5_ALL and fragment:
        return f"{file_name}#{fragment}"
    return None


def collect_cluster_members(root: Path) -> list[ClusterMember]:
    members: list[ClusterMember] = []
    for file_name in CH5_BANDS:
        path = root / file_name
        lines = path.read_text(encoding="utf-8").splitlines()
        owner = ""
        in_roster = False
        for idx, raw in enumerate(lines):
            stripped = raw.strip()
            heading = re.match(r"^###\s+(Def\.[OPACI]\d+\s+.+)$", stripped)
            if heading:
                owner = heading.group(1)
                in_roster = False
                continue
            if stripped == "**Cluster members.** This cluster comprises:" or stripped.startswith(
                "**Cluster members.** This cluster comprises "
            ):
                in_roster = True
                continue
            if in_roster and (
                stripped.startswith("**")
                or stripped == "---"
                or stripped.startswith("<a id=")
                or stripped.startswith("#### ")
                or stripped.startswith("##### ")
            ):
                in_roster = False
                continue
            if in_roster and stripped.startswith("- "):
                for label, href in LINK_RE.findall(stripped):
                    from posixpath import dirname, join, normpath
                    full = file_name + href if href.startswith("#") else normpath(join(dirname(file_name), href))
                    target = chapter_five_member_target(full)
                    if target:
                        members.append(
                            ClusterMember(
                                label=label,
                                href=href,
                                target=target,
                                owner=owner,
                                line=idx + 1,
                            )
                        )
    return members


def audit(root: Path) -> list[str]:
    violations: list[str] = []
    entries, clusters = collect_entries_and_clusters(root)
    directory_rows, directory_parse_violations = parse_directory(root)
    violations.extend(directory_parse_violations)

    by_label: dict[str, list[Entry]] = defaultdict(list)
    for entry in entries:
        by_label[entry.label].append(entry)
        lowered = entry.body.casefold()
        if any(marker in lowered for marker in PLACEHOLDER_PATTERNS):
            violations.append(
                f"{root / entry.file}:{entry.line}: placeholder-only or locator-style "
                f"definition body is not allowed for '{entry.label}'"
            )
    for label, label_entries in sorted(by_label.items()):
        if len(label_entries) > 1:
            rendered = ", ".join(f"{e.file}:{e.line}" for e in label_entries)
            violations.append(f"duplicate Chapter Three definition label '{label}': {rendered}")

    if directory_rows:
        directory_by_label: dict[str, list[DirectoryRow]] = defaultdict(list)
        for row in directory_rows:
            directory_by_label[row.label].append(row)
        for label, rows in sorted(directory_by_label.items()):
            if len(rows) > 1:
                rendered = ", ".join(f"line {row.line} ({row.list_name})" for row in rows)
                violations.append(f"{CH5_PART_A}: duplicate directory display label '{label}': {rendered}")
        violations.extend(sorted_violations(directory_rows))

        # Directory rows may link a heading slug (editor-resolvable) or the stable
        # <a id>; compare both sides by heading slug (HTML-ANCHOR-LINK-01).
        def norm(href: str) -> str:
            return normalize_href(root, CH5_PART_A, href)

        expected_defs = {(entry.label, norm(entry.href)) for entry in entries}
        actual_defs = {
            (row.label, norm(row.href))
            for row in directory_rows
            if row.list_name == "Definitions A-Z"
        }
        apex_prefix = tuple(f"{name}#" for name in CH5_APEX)
        actual_defs_leaves = {
            (label, href)
            for label, href in actual_defs
            if not href.startswith(apex_prefix)
        }
        expected_clusters = {(cluster.label, norm(cluster.href)) for cluster in clusters}
        actual_clusters = {
            (row.label, norm(row.href))
            for row in directory_rows
            if row.list_name == "Clusters A-Z"
        }
        for label, href in sorted(expected_defs - actual_defs):
            violations.append(f"{CH5_PART_A}: missing definition directory row [{label}]({href})")
        for label, href in sorted(actual_defs_leaves - expected_defs):
            violations.append(f"{CH5_PART_A}: extra definition directory row [{label}]({href})")
        for label, href in sorted(expected_clusters - actual_clusters):
            violations.append(f"{CH5_PART_A}: missing cluster directory row [{label}]({href})")
        for label, href in sorted(actual_clusters - expected_clusters):
            violations.append(f"{CH5_PART_A}: extra cluster directory row [{label}]({href})")

    cluster_members = collect_cluster_members(root)

    member_by_label: dict[str, list[ClusterMember]] = defaultdict(list)
    for member in cluster_members:
        member_by_label[member.label].append(member)
    for label, members in sorted(member_by_label.items()):
        if len(members) > 1:
            rendered = ", ".join(f"line {m.line} ({m.owner})" for m in members)
            violations.append(
                f"Chapter Three band file: cluster member '{label}' appears in more than one roster: {rendered}"
            )

    member_by_target: dict[str, list[ClusterMember]] = defaultdict(list)
    for member in cluster_members:
        member_by_target[member.target].append(member)
    for target, members in sorted(member_by_target.items()):
        owners = {member.owner for member in members}
        if len(owners) > 1:
            rendered = ", ".join(
                f"line {m.line} [{m.label}]({m.href}) in {m.owner}" for m in members
            )
            violations.append(
                f"Chapter Three band file: definition target '{target}' appears as a member "
                f"of more than one cluster: {rendered}"
            )

    return violations


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve()
    violations = audit(root)
    if violations:
        print("FAIL: Chapter Three single-definition audit detected issues:", file=sys.stderr)
        for violation in violations:
            print(violation, file=sys.stderr)
        return 1
    print(
        "PASS: Chapter Three has one definition row per label, one directory row "
        "per label, and one cluster-owner roster per term/definition target."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
