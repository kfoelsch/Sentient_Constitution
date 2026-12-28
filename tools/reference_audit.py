#!/usr/bin/env python3
"""Deterministic article-reference integrity audit for the constitutional corpus."""

from __future__ import annotations

from corpus_paths import JOINT_STRUCTURE_DIR

import argparse
import datetime as dt
import pathlib
import re
import sys
from dataclasses import dataclass

from corpus_paths import binding_corpus_scope

DEFAULT_ARTICLE_SOURCES = [
    "core_04.000_rights_part_a.md",
    "core_04.010_rights_part_b.md",
    "core_04.020_rights_part_c.md",
    "core_04.030_rights_part_d.md",
    "core_04.040_rights_part_e.md",
    "core_04.050_rights_part_f.md",
    "core_04.060_rights_part_g.md",
]

ARTICLE_HEADING_RE = re.compile(r"^### Article ([IVXLCDM]+):\s*(.+?)\s*$")
ARTICLE_REF_RE = re.compile(r"\bArticle ([IVXLCDM]+)\b")
LOCAL_MARKDOWN_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")

# These rules cover common stale-drifts tracked in prior audits.
#
# Each rule pairs a topic keyword with the Article that owns that topic. The
# keyword must appear verbatim in that Article's canonical heading, which
# `validate_semantic_rules` enforces at run time: if an Article is renumbered
# or retitled, the audit fails loudly instead of silently asserting a stale
# mapping and instructing authors to insert wrong citations.
SEMANTIC_RULES: list[tuple[re.Pattern[str], str, str]] = [
    (re.compile(r"\bstanding\b", re.IGNORECASE), "XXVIII", "standing"),
    (re.compile(r"\bverified violation\b", re.IGNORECASE), "XXIX", "verified violation"),
    (re.compile(r"\bequal basic rights\b", re.IGNORECASE), "VI", "equal basic rights"),
    (re.compile(r"\bcomprehensibility\b", re.IGNORECASE), "XX", "comprehensibility"),
    (re.compile(r"\broot cause\b", re.IGNORECASE), "XXI", "root cause analysis"),
    (re.compile(r"\bresource allocation\b", re.IGNORECASE), "V", "resource allocation"),
    (re.compile(r"\blifecycle\b", re.IGNORECASE), "XIX", "lifecycle and reversibility"),
]


def validate_semantic_rules(canonical: dict[str, str]) -> None:
    """Fail fast when a SEMANTIC_RULES mapping no longer matches Chapter Four.

    A semantic rule is only meaningful while its keyword still describes the
    Article it points at. Verifying the keyword against the live heading keeps
    the table honest across renumbering.
    """
    errors: list[str] = []
    for pattern, expected, label in SEMANTIC_RULES:
        title = canonical.get(expected)
        if title is None:
            errors.append(
                f"rule {label!r} expects Article {expected}, which no longer exists"
            )
            continue
        if not pattern.search(title):
            errors.append(
                f"rule {label!r} expects Article {expected}, but that Article is "
                f"titled {title!r} and does not match the rule keyword"
            )
    if errors:
        raise SystemExit(
            "reference_audit: SEMANTIC_RULES is stale relative to Chapter Four:\n"
            + "\n".join(f"  - {error}" for error in errors)
        )


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    kind: str
    detail: str
    text: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        help="Workspace root path. Defaults to current directory.",
    )
    parser.add_argument(
        "--source",
        default="core_04.000_rights_part_a.md",
        help="Primary file for article-heading discovery. If it has no headings, the audit merges ### Article … lines from the Chapter Four part files.",
    )
    parser.add_argument(
        "--scope",
        nargs="+",
        default=None,
        help="Files to scan for references.",
    )
    parser.add_argument(
        "--semantic-checks",
        action="store_true",
        help="Enable semantic drift checks (stricter, higher false-positive risk).",
    )
    parser.add_argument(
        "--write-evidence",
        action="store_true",
        help="Write a dated audit artifact under evidence/<date>/.",
    )
    parser.add_argument(
        "--date",
        default=dt.date.today().isoformat(),
        help="Date used in evidence path and report header (YYYY-MM-DD).",
    )
    return parser.parse_args()


def load_text(path: pathlib.Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise SystemExit(f"Missing required file: {path}")


def canonical_map(source_text: str) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for line in source_text.splitlines():
        match = ARTICLE_HEADING_RE.match(line.strip())
        if match:
            mapping[match.group(1)] = match.group(2)
    if not mapping:
        raise SystemExit("No canonical Article headings found in source file.")
    return mapping


def canonical_map_from_paths(root: pathlib.Path, source: str) -> dict[str, str]:
    """Merge `### Article …` headings from the primary --source file and all Chapter Four part files.

    Part A only contains top-level `### Article` rows for early articles; later Roman articles live in
    other `core_06.0*_rights_part_*.md` files. A partial map from the first file alone is incorrect.
    """
    seen: set[str] = set()
    ordered_paths: list[str] = []
    if source and source not in seen:
        ordered_paths.append(source)
        seen.add(source)
    for rel_path in DEFAULT_ARTICLE_SOURCES:
        if rel_path not in seen:
            ordered_paths.append(rel_path)
            seen.add(rel_path)

    mapping: dict[str, str] = {}
    for rel_path in ordered_paths:
        part_path = root / rel_path
        if not part_path.is_file():
            continue
        text = part_path.read_text(encoding="utf-8")
        for line in text.splitlines():
            match = ARTICLE_HEADING_RE.match(line.strip())
            if match:
                mapping[match.group(1)] = match.group(2)

    if not mapping:
        raise SystemExit("No canonical Article headings found in source file or Chapter Four part files.")
    return mapping


def scan_file(
    rel_path: str,
    text: str,
    canonical: dict[str, str],
    semantic_checks: bool,
    allowed_local_refs: set[str],
) -> list[Finding]:
    findings: list[Finding] = []
    cjs_file = rel_path == "corpus_joint_structure.md" or rel_path.startswith(
        f"{JOINT_STRUCTURE_DIR}/"
    )
    for idx, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue

        if cjs_file:
            for target in outside_corpus_local_refs(
                root_rel=rel_path,
                raw_line=raw_line,
                allowed_local_refs=allowed_local_refs,
            ):
                findings.append(
                    Finding(
                        file=rel_path,
                        line=idx,
                        kind="cjs-outside-corpus-reference",
                        detail=(
                            "CJS corpus text should keep shared interpretation and "
                            f"routing references inside active corpus files; outside target: {target}"
                        ),
                        text=raw_line.strip(),
                    )
                )

        refs = ARTICLE_REF_RE.findall(raw_line)
        refs_set = set(refs)
        for numeral in refs:
            if numeral not in canonical:
                findings.append(
                    Finding(
                        file=rel_path,
                        line=idx,
                        kind="unknown-article",
                        detail=f"Reference to Article {numeral}, which is absent in canonical map",
                        text=raw_line.strip(),
                    )
                )

        if semantic_checks and refs_set:
            for pattern, expected, label in SEMANTIC_RULES:
                if pattern.search(raw_line) and expected not in refs_set:
                    findings.append(
                        Finding(
                            file=rel_path,
                            line=idx,
                            kind="semantic-mismatch",
                            detail=f"Line discusses {label} but does not cite expected Article {expected}",
                            text=raw_line.strip(),
                        )
                    )
    return findings


def outside_corpus_local_refs(
    root_rel: str,
    raw_line: str,
    allowed_local_refs: set[str],
) -> list[str]:
    """Return local links/path references from a CJS file that leave corpus scope."""
    refs: set[str] = set()
    source_dir = pathlib.PurePosixPath(root_rel).parent

    for match in LOCAL_MARKDOWN_LINK_RE.finditer(raw_line):
        target = normalize_local_target(source_dir, match.group(1))
        if target is not None:
            refs.add(target)

    for match in INLINE_CODE_RE.finditer(raw_line):
        for token in re.split(r"\s+", match.group(1).strip()):
            if "/" not in token:
                continue
            target = normalize_local_target(source_dir, token.rstrip(".,;:"))
            if target is not None:
                refs.add(target)

    return sorted(
        ref
        for ref in refs
        if ref not in allowed_local_refs
        and not any(allowed.startswith(f"{ref.rstrip('/')}/") for allowed in allowed_local_refs)
    )


def normalize_local_target(
    source_dir: pathlib.PurePosixPath,
    target: str,
) -> str | None:
    target = target.strip("<>")
    if (
        not target
        or target.startswith("#")
        or re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE)
    ):
        return None

    target = target.split("#", 1)[0].strip()
    if not target:
        return None

    normalized = source_dir / pathlib.PurePosixPath(target)
    parts: list[str] = []
    for part in normalized.parts:
        if part in ("", "."):
            continue
        if part == "..":
            if parts:
                parts.pop()
            else:
                return target
        else:
            parts.append(part)
    return "/".join(parts)


def report_markdown(
    run_date: str,
    scope: list[str],
    canonical: dict[str, str],
    findings: list[Finding],
) -> str:
    lines: list[str] = []
    lines.append(f"# Reference Integrity Audit - {run_date}")
    lines.append("")
    lines.append("## Scope")
    for file_path in scope:
        lines.append(f"- `{file_path}`")
    lines.append("")
    lines.append("## Canonical Chapter Three Map Snapshot")
    for numeral, title in sorted(canonical.items(), key=lambda item: roman_to_int(item[0])):
        lines.append(f"- `Article {numeral}` - {title}")
    lines.append("")
    lines.append("## Findings")

    if findings:
        lines.append("| File | Line | Type | Detail |")
        lines.append("|---|---:|---|---|")
        for item in findings:
            lines.append(
                f"| `{item.file}` | {item.line} | `{item.kind}` | {item.detail} |"
            )
        lines.append("")
        lines.append("## Manual Review Context")
        for item in findings:
            lines.append(
                f"- `{item.file}:{item.line}` - {item.text}"
            )
    else:
        lines.append("- No mismatches detected.")

    lines.append("")
    lines.append("## Result")
    lines.append("- `PASS`" if not findings else "- `FAIL`")
    lines.append("")
    return "\n".join(lines)


def roman_to_int(roman: str) -> int:
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    prev = 0
    for char in reversed(roman):
        cur = values[char]
        if cur < prev:
            total -= cur
        else:
            total += cur
            prev = cur
    return total


def write_evidence(root: pathlib.Path, run_date: str, report: str) -> pathlib.Path:
    evidence_dir = root / "evidence" / run_date
    evidence_dir.mkdir(parents=True, exist_ok=True)
    evidence_file = evidence_dir / f"REFERENCE_INTEGRITY_AUDIT_{run_date}.md"
    evidence_file.write_text(report, encoding="utf-8")
    return evidence_file


def main() -> int:
    args = parse_args()
    root = pathlib.Path(args.root).resolve()
    scope = args.scope or binding_corpus_scope(root, include_support_docs=True)
    allowed_local_refs = set(binding_corpus_scope(root, include_support_docs=True))
    allowed_local_refs.update(
        {
            "doc_architecture/generated/topic_router_reader_index.md",
            "doc_architecture/generated/ci_primary_router_index.md",
            "doc_architecture/generated/stable_id_index.md",
        }
    )
    canonical = canonical_map_from_paths(root, args.source)
    if args.semantic_checks:
        validate_semantic_rules(canonical)

    findings: list[Finding] = []
    for rel_path in scope:
        file_path = root / rel_path
        if not file_path.is_file():
            print(
                f"reference_audit: skipping missing scope file: {rel_path}",
                file=sys.stderr,
            )
            continue
        text = load_text(file_path)
        findings.extend(
            scan_file(
                rel_path=rel_path,
                text=text,
                canonical=canonical,
                semantic_checks=args.semantic_checks,
                allowed_local_refs=allowed_local_refs,
            )
        )

    report = report_markdown(args.date, scope, canonical, findings)
    if args.write_evidence:
        evidence_path = write_evidence(root, args.date, report)
        print(f"Wrote evidence report: {evidence_path}")
    else:
        print(report)

    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
