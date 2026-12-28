#!/usr/bin/env python3
"""Chapter Three anchor-presence and O/M/A/C widget row-shape integrity audit.

Rule: NAV-DAC-12 in tools/architecture/rule_registry.json.

This audit supersedes the one-off ``tools/verify_dec_anchors.py`` check by
running as a blocking regression gate alongside the other ``make regression``
audits. It enforces two invariants:

1. **Chapter Three anchor presence.** Every ``####`` and ``#####`` definition
   entry in ``core_03.000_definitions_home.md`` that owns ``- O:`` /
   ``- E:`` / ``- C:`` bullets carries the canonical anchor trio:

   - the entry-level slug (either from an explicit ``<a id="SLUG"></a>`` tag
     above the heading or from the heading's auto-slug),
   - ``SLUG-e`` for the E bullet,
   - ``SLUG-c`` for the C bullet.

   Entries listed under the documented exception sets are handled as
   described below:

   - **Cluster heads** (``CLUSTERED_HEADS``) — headings that are organizational
     parents for sub-entries and intentionally carry no ``- O:`` / ``- E:`` /
     ``- C:`` body bullets. No ``-e`` / ``-c`` anchors required.
   - **Content gaps** (``MISSING_C``) — entries that have an ``- E:`` bullet
     but deliberately lack a top-level ``- C:`` bullet (pending future
     authoring). The ``-c`` anchor requirement is relaxed; O/M/A/C widget rows
     pointing at those entries fall back to the entry heading anchor for the
     C link.

2. **O/M/A/C widget row-shape and anchor resolution.** Across the consumer core
   files (``core_00.000_preamble.md`, `core_02.000_values_principles.md`, and `core_02.040_stewardship_capacity_principles.md``, ``subcore_03.010_definition_structure.md``,
   the four Chapter Fourteen parts), every line inside a O/M/A/C widget that appears
   to be a widget row must match the canonical shape:

       - [Subcore 3-K — Name](core_03.000_definitions_home.md#slug) · [O](...) · [M](...) · [A](...) · [C](...)

   and every anchor in that row must resolve to a live Chapter Three anchor.
   The single-concept inline form is also recognized:

       <strong><span style="color: #2563eb;">Definition:</span></strong> [Name](...) · [O](...) · [M](...) · [A](...) · [C](...)

   Mis-shaped rows (missing separators, wrong arity, dead anchors) are
   reported with file/line/slug detail.

Run from the repository root:

    make ch5-dac-widget-audit

or directly:

    python3 tools/ch5_dac_widget_audit.py --root .

Exits 0 on PASS, non-zero on any violation.
"""

from __future__ import annotations

from corpus_paths import DEFINITIONS_DIR

import argparse
import re
import sys
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from ch5_paths import CH5_ALL, CH5_INDEX as CH5_PART_A, CH5_BANDS
from local_markdown_fragment_audit import anchor_info

CH5_FILENAME = CH5_PART_A

# Longest first so ``substantive-fairness-constitutional-e`` matches
# ``…-constitutional`` base when present, not ``substantive-fairness``.
_WIDGET_SLUG_SUFFIXES = (
    "-constitutional-a",
    "-constitutional-c",
    "-constitutional-m",
    "-constitutional",
    "-o",
    "-m",
    "-a",
    "-c",
)

# Files that host O/M/A/C widgets or inline Definition: lines. Chapter Three
# itself does not host widgets (definitions live there), but its own heading
# anchors must still resolve — so Chapter Three is the canonical anchor source
# rather than a consumer.
CONSUMERS = [
    "core_00.000_preamble.md",
    "core_02.000_values_principles.md",
    "core_02.010_values_principles_continuity_aim.md",
    "core_02.020_interaction_interpretation.md",
    "core_02.030_constitutional_interpretation.md",
    "core_02.040_stewardship_capacity_principles.md",
    "core_02.050_governance_incentive_application.md",
    "subcore_03.010_definition_structure.md",
    "subcore_03.020_definition_integrity.md",
    "subcore_10.020_standing_assessment.md",
    "subcore_10.040_standing_measurement.md",
    "subcore_10.060_standing_integration.md",
    "core_11.000_contribution_consequences.md",
    "core_12.000_violation_consequences.md",
    "core_13.000_final_effect_restoration_enforcement.md",
    "core_14.000_misconduct_designation.md",
    "subcore_14.010_misconduct_pattern_applications.md",
    "core_04.000_rights_part_a.md",
    "core_04.010_rights_part_b.md",
    "core_04.020_rights_part_c.md",
    "core_04.030_rights_part_d.md",
    "core_04.040_rights_part_e.md",
    "core_04.050_rights_part_f.md",
    "core_04.060_rights_part_g.md",
]

# Headings that are cluster parents without direct O/E/C body. The audit does
# not require -e / -c anchors for these. Keep in sync with
# ``tools/convert_definitions_to_dec_widget.py::CLUSTERED_HEADS`` (slug form).
CLUSTERED_HEADS: set[str] = {
    "accountability-contestability-and-collective-accountability-failure-cluster",
    "incentive-alignment",
    "innovation-reward-and-anti-enclosure",
    "trust-degradation-and-misleading-reliance-constitutional",
    "trust-degradation-and-misleading-reliance",
}

# Entries with an O and E but no authored C bullet. Widget rows may fall back
# the C link to the heading anchor. Keep in sync with
# ``tools/convert_definitions_to_dec_widget.py::MISSING_C``.
MISSING_C: set[str] = set()

# Structural Chapter Three headings that should never be treated as definition
# entries even if the heuristic-body-probe would otherwise pick them up. These
# are the section/chapter framing headings under Chapter Three itself.
STRUCTURAL_HEADINGS: set[str] = {
    "canonical-home-and-non-duplication-rule",
    "independent-definitions-a-z",
    "semi-independent-definitions-a-z",
    "dependent-clusters-a-z",
    "all-definitions-and-clusters-a-z",
    "definitions-a-z-unified",
    "definitions-a-z",
    "clusters-a-z",
    "1-independent-definitions",
    "1-interdependent-definitions",
    "2-semi-independent-definitions",
    "section-2-semi-independent-definitions",
    "3-dependent-clusters-clustered-definitions",
    "section-3-dependent-clusters-clustered-definitions",
    "11-invocation-satisfaction-and-compliance",
    "2-independent-definitions",
    "2-interdependent-definitions",
    "21-invocation-satisfaction-and-compliance",
    "21-joint-invocation-and-satisfaction",
    "22-standalone-definitions-interaction-and-full-context",
    "31-joint-invocation-and-satisfaction",
    "32-standalone-definitions-interaction-and-full-context",
    "2-canonical-home-and-non-duplication-rule",
    "3-independent-definitions",
    "3-interdependent-definitions",
    "31-invocation-satisfaction-and-compliance",
    "4-dependent-cluster-rules",
    "41-joint-invocation-and-satisfaction",
    "42-standalone-definitions-interaction-and-full-context",
}


H4_RE = re.compile(r"^####\s+(.+?)\s*$")
H5_RE = re.compile(r"^#####\s+(.+?)\s*$")
ANCHOR_TAG_RE = re.compile(r'^<a id="([^"]+)"></a>\s*$')
INLINE_ANCHOR_TAG_RE = re.compile(r'<a id="([^"]+)"></a>')

DEC_SUMMARY_RE = re.compile(
    r'<summary><strong><span style="color: #2563eb;">'
    r"Definitions \(O · M · A · C\)</span></strong></summary>"
)
TRACE_SUMMARY_RE = re.compile(
    r'<summary><strong><span style="color: #2563eb;">'
    r"Trace</span></strong></summary>"
)
DETAILS_OPEN_RE = re.compile(r"^\s*<details>\s*$")
DETAILS_CLOSE_RE = re.compile(r"^\s*</details>\s*$")

# Canonical widget-row shape inside a O/M/A/C widget block. The separator is
# middle-dot with single spaces. Each href must point into Chapter Three.
#
# Example:
#   - [Subcore 3-L — Wellbeing](definitions/safety_resilience_emergency.md#wellbeing) · [Subcore 3-L — O](definitions/safety_resilience_emergency.md#wellbeing) · [Subcore 3-L — M](definitions/safety_resilience_emergency.md#wellbeing-a) · [Subcore 3-L — A](definitions/safety_resilience_emergency.md#wellbeing-a) · [Subcore 3-L — C](definitions/safety_resilience_emergency.md#wellbeing-c)
# M targets #{slug}-m when present (aim/leg apex heads); otherwise #{slug}-a
# (leaf guidepost form interweaves Measurement with Assessment).
ROW_RE = re.compile(
    r"^\s*-\s+"
    r"\[(?P<name>[^\]]+)\]\((?P<link>[^)]+)\)"
    r"\s+·\s+\[O\]\((?P<o>[^)]+)\)"
    r"\s+·\s+\[M\]\((?P<m>[^)]+)\)"
    r"\s+·\s+\[A\]\((?P<a>[^)]+)\)"
    r"\s+·\s+\[C\]\((?P<c>[^)]+)\)"
    r"\s*$"
)

PROSE_ANNOTATION_RE = re.compile(r"^\*[^*]+\*")

# Inline "Definition:" single-concept form.
INLINE_RE = re.compile(
    r'^<strong><span style="color: #2563eb;">Definition:</span></strong>'
    r"\s+\[(?P<name>[^\]]+)\]\((?P<link>[^)]+)\)"
    r"\s+·\s+\[O\]\((?P<o>[^)]+)\)"
    r"\s+·\s+\[M\]\((?P<m>[^)]+)\)"
    r"\s+·\s+\[A\]\((?P<a>[^)]+)\)"
    r"\s+·\s+\[C\]\((?P<c>[^)]+)\)"
    r"\s*$"
)

# A loose "row-like" detector for catching mis-shaped rows inside a O/M/A/C
# widget. We treat any line starting with a list bullet followed by a markdown
# link as a candidate, so we can flag shape violations that ROW_RE does not
# match.
ROW_LIKE_RE = re.compile(r"^\s*-\s+\[[^\]]+\]\(")


def auto_slug(heading: str) -> str:
    """Match the GitHub-flavored-markdown auto-slug GitHub renders for a
    heading. Mirrors the convention used across the corpus: lower-case,
    punctuation stripped, whitespace collapsed to hyphens.
    """
    s = heading.lower()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"\s+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s


def collect_ch5_anchors(ch5_text: str) -> set[str]:
    """Return the set of live anchor slugs in Chapter Three.

    Sources:
    - Explicit ``<a id="..."></a>`` tags anywhere in the file (line-start or
      inline).
    - Auto-slugs of ``###``, ``####``, and ``#####`` headings.
    """
    anchors: set[str] = set()
    for m in INLINE_ANCHOR_TAG_RE.finditer(ch5_text):
        anchors.add(m.group(1))
    for line in ch5_text.splitlines():
        for pat in (re.compile(r"^###\s+(.+?)\s*$"), H4_RE, H5_RE):
            m = pat.match(line)
            if m:
                anchors.add(auto_slug(m.group(1)))
    return anchors


def collect_all_ch5_anchors(root: Path) -> set[str]:
    merged: set[str] = set()
    for name in CH5_ALL:
        p = root / name
        if p.exists():
            text = p.read_text(encoding="utf-8")
            merged |= collect_ch5_anchors(text)
            # Heading slugs are valid link targets too (HTML-ANCHOR-LINK-01).
            merged |= anchor_info(text)[1]
    merged |= directory_slugs_from_part_a(root)
    return merged


def directory_slugs_from_part_a(root: Path) -> set[str]:
    """Anchor fragments declared by the Chapter Nine-Z directory."""
    path = root / CH5_PART_A
    if not path.exists():
        return set()
    part_a = path.read_text(encoding="utf-8")
    unified_heading = "#### All definitions and clusters (A–Z)"
    definitions_heading = "#### Definitions A-Z"
    directory_end_marker = "\n</details>"
    semi_marker = '<a id="semi-independent-definitions-a-z"></a>'
    dep_marker = '<a id="dependent-clusters-a-z"></a>'
    indep_marker = '<a id="independent-definitions-a-z"></a>'
    out: set[str] = set()

    def scan_directory_block(block: str) -> None:
        for line in block.splitlines():
            s = line.strip()
            m = re.match(r"^-\s\[[^\]]+\]\(#([^)]+)\)\s*$", s)
            if m:
                out.add(m.group(1))
                continue
            m = re.match(
                r"^-\s\[[^\]]+\]\((?:\.\./)*(core_05(?:-05_definitions_a_independent|[opaci]_[a-z_]+)\.md)#([^)]+)\)\s*$",
                s,
            )
            if m:
                out.add(m.group(2))
                continue

    if unified_heading in part_a:
        _, rest = part_a.split(unified_heading, 1)
        block = rest.split(directory_end_marker, 1)[0]
        scan_directory_block(block)
        return out

    if definitions_heading in part_a:
        _, rest = part_a.split(definitions_heading, 1)
        block = rest.split(directory_end_marker, 1)[0]
        scan_directory_block(block)
        return out

    if semi_marker not in part_a or dep_marker not in part_a:
        return set()
    before_semi, semi_and_rest = part_a.split(semi_marker, 1)
    _, indep_section = before_semi.split(indep_marker, 1)
    semi_section, dep_and_rest = semi_and_rest.split(dep_marker, 1)
    dep_section = dep_and_rest.split(directory_end_marker, 1)[0]
    scan_directory_block(indep_section)
    scan_directory_block(semi_section)
    scan_directory_block(dep_section)

    return out


def anchor_resolves_for_widget(slug: str, anchors: set[str]) -> bool:
    if slug in anchors:
        return True
    for suf in _WIDGET_SLUG_SUFFIXES:
        if slug.endswith(suf):
            base = slug[: -len(suf)]
            if base in anchors:
                return True
    return False


def resolve_entry_slug(lines: list[str], heading_idx: int) -> str:
    """Return the canonical slug for the heading at ``lines[heading_idx]``.

    Explicit ``<a id="..."></a>`` immediately above (allowing blank lines)
    wins; otherwise auto-slug the heading text.
    """
    m = re.match(r"^#{3,5} (.+)$", lines[heading_idx])
    assert m is not None
    heading = m.group(1)

    j = heading_idx - 1
    while j >= 0 and lines[j].strip() == "":
        j -= 1
    # Editorial separator (horizontal rule) may sit between the explicit
    # entry anchor and the #### heading — skip it when resolving the slug.
    while j >= 0 and lines[j].strip() == "---":
        j -= 1
        while j >= 0 and lines[j].strip() == "":
            j -= 1
    if j >= 0:
        m_anchor = ANCHOR_TAG_RE.match(lines[j])
        if m_anchor:
            return m_anchor.group(1)

    return auto_slug(heading)


def scan_entry_body(lines: list[str], heading_idx: int) -> dict[str, object]:
    """Probe the body of the Chapter Three entry starting at ``heading_idx``.

    Returns a dict with:
        - ``has_o``, ``has_e``, ``has_c`` — whether a top-level ``- O:``,
          ``- E:``, or ``- C:`` bullet appears in the entry body.
        - ``inline_anchors`` — set of slugs from ``<a id="...">`` tags found
          in the entry body (used to verify the -e / -c anchors).
        - ``anchor_line`` — dict slug -> 1-based line number for each inline
          anchor (for accurate failure reporting).
    """
    has_o = has_e = has_c = False
    inline_anchors: set[str] = set()
    anchor_line: dict[str, int] = {}

    i = heading_idx + 1
    n = len(lines)
    while i < n:
        stripped = lines[i].strip()
        # Stop at the next H4/H5/H3/H2/H1 heading (new entry or section).
        if (
            stripped.startswith("#### ")
            or stripped.startswith("##### ")
            or stripped.startswith("### ")
            or stripped.startswith("## ")
            or stripped.startswith("# ")
        ):
            break
        # Recognize both the letter markers (- O: / - E: / - C:) and the
        # reader-facing guidepost headers used by measurement-migrated pilot
        # terms (What it is / How to measure and assess / What must hold).
        if stripped.startswith("- O:") or stripped.startswith("- **What it is**"):
            has_o = True
        elif stripped.startswith("- A:") or stripped.startswith(
            "- **How to measure and assess**"
        ):
            has_e = True
        elif stripped.startswith("- C:") or stripped.startswith(
            "- **What must hold**"
        ):
            has_c = True
        for m in INLINE_ANCHOR_TAG_RE.finditer(lines[i]):
            slug = m.group(1)
            inline_anchors.add(slug)
            anchor_line.setdefault(slug, i + 1)
        i += 1
    return {
        "has_o": has_o,
        "has_e": has_e,
        "has_c": has_c,
        "inline_anchors": inline_anchors,
        "anchor_line": anchor_line,
        "end_idx": i,
    }


def audit_chapter_five(ch5_path: Path) -> list[str]:
    """Return a list of violation strings for Chapter Three anchor presence.

    Scope: only ``####`` (H4) definition entries. ``#####`` (H5) component
    entries exist only as cluster sub-components (Incentive Alignment,
    Innovation Reward, Privacy, Trust Degradation, Trustworthiness, Harm /
    Materiality / Verifiability / Foreseeability clusters, etc.) and carry
    intentionally partial bullet shapes (for example, ``- O:`` only as a
    scope-of-sub-rule). Enforcing the full O/E/C anchor trio on them would
    misread cluster structure. The auto-slug of each H4 heading is still
    added to the live-anchor set in ``collect_ch5_anchors`` so H5-targeted
    widget rows remain resolvable.
    """
    text = ch5_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    violations: list[str] = []

    for idx, line in enumerate(lines):
        # Independent terms and semi-independent members were H4 in the band layout.
        # Dependent components may still carry only a partial set of bullets.
        m = (re.match(r"^#{3,4} Def\.[A-Z]-(?:I\d+|S\d+\.\d+) ", line)
             if ch5_path.parent.name == DEFINITIONS_DIR else H4_RE.match(line))
        if not m:
            continue
        slug = resolve_entry_slug(lines, idx)
        if slug in STRUCTURAL_HEADINGS:
            continue
        if slug in CLUSTERED_HEADS:
            # Cluster heads intentionally carry no direct O/E/C body; skip.
            continue

        body = scan_entry_body(lines, idx)

        # Entries that do not assert O/E/C are out of scope (for example,
        # Chapter Three §2 structural sub-heads that happen to be H4 but carry
        # only explanatory prose).
        if not body["has_o"]:
            continue

        lineno = idx + 1
        inline_anchors = body["inline_anchors"]

        # An entry with - O: should also have - A: and - C: (unless MISSING_C).
        if not body["has_e"]:
            violations.append(
                f"{ch5_path}:{lineno}: Chapter Three entry '{slug}' has '- O:' "
                f"but is missing a top-level '- A:' bullet"
            )
        if slug not in MISSING_C and not body["has_c"]:
            violations.append(
                f"{ch5_path}:{lineno}: Chapter Three entry '{slug}' has '- O:' "
                f"but is missing a top-level '- C:' bullet (and is not in the "
                f"MISSING_C exception set)"
            )

        # -a anchor is required when - A: is present.
        if body["has_e"] and f"{slug}-a" not in inline_anchors:
            violations.append(
                f"{ch5_path}:{lineno}: Chapter Three entry '{slug}' is "
                f"missing expected anchor <a id=\"{slug}-a\"></a> above the "
                f"'- A:' bullet"
            )
        # -c anchor is required when - C: is present and not in MISSING_C.
        if (
            body["has_c"]
            and slug not in MISSING_C
            and f"{slug}-c" not in inline_anchors
        ):
            violations.append(
                f"{ch5_path}:{lineno}: Chapter Three entry '{slug}' is "
                f"missing expected anchor <a id=\"{slug}-c\"></a> above the "
                f"'- C:' bullet"
            )

    return violations


def slug_from_ch5_href(href: str) -> str | None:
    """Return the slug if ``href`` points into Chapter Three, else None."""
    for fname in CH5_ALL:
        prefix = f"{fname}#"
        if href.startswith(prefix):
            return href[len(prefix) :]
    return None


def audit_widgets_in_file(
    path: Path, anchors: set[str]
) -> list[str]:
    """Scan ``path`` for O/M/A/C widget blocks and inline Definition: lines,
    returning violation strings.

    Checks:
    - Widget blocks must contain only widget-shape rows (plus blank lines)
      between summary and ``</details>``.
    - Every row must match ``ROW_RE`` exactly.
    - Every href in every row must point into Chapter Three and resolve to a
      live anchor.
    - Inline ``Definition:`` single-concept lines must match ``INLINE_RE`` and
      resolve.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    violations: list[str] = []

    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        # Detect a O/M/A/C widget: <details> followed by the DEC summary.
        if DETAILS_OPEN_RE.match(line):
            # Peek next non-blank line.
            j = i + 1
            while j < n and lines[j].strip() == "":
                j += 1
            if j < n and DEC_SUMMARY_RE.search(lines[j]):
                # This is a O/M/A/C widget block. Walk until </details>.
                block_start = i + 1
                k = j + 1
                while k < n and not DETAILS_CLOSE_RE.match(lines[k]):
                    raw = lines[k]
                    stripped = raw.strip()
                    # Permissible: blank line.
                    if stripped == "":
                        k += 1
                        continue
                    # Permissible: a row matching ROW_RE.
                    if ROW_RE.match(raw):
                        m = ROW_RE.match(raw)
                        assert m is not None
                        row_violations = validate_row(
                            path, k + 1, m, anchors
                        )
                        violations.extend(row_violations)
                        k += 1
                        continue
                    if PROSE_ANNOTATION_RE.match(stripped):
                        k += 1
                        continue
                    # Mis-shaped row-like line.
                    if ROW_LIKE_RE.match(raw):
                        violations.append(
                            f"{path}:{k + 1}: O/M/A/C widget row does not "
                            f"match canonical shape "
                            f"'- [Name](...) · [O](...) · [M](...) · [A](...) · [C](...)': "
                            f"{stripped}"
                        )
                        k += 1
                        continue
                    # Other non-empty content inside a O/M/A/C widget is a
                    # shape violation.
                    violations.append(
                        f"{path}:{k + 1}: unexpected non-row content inside "
                        f"O/M/A/C widget block (started line {block_start}): "
                        f"{stripped}"
                    )
                    k += 1
                if k >= n:
                    violations.append(
                        f"{path}:{block_start}: unterminated O/M/A/C widget "
                        f"<details> block"
                    )
                    i = n
                    continue
                i = k + 1
                continue
        # Detect an inline Definition: single-concept line.
        if INLINE_RE.match(line):
            m = INLINE_RE.match(line)
            assert m is not None
            violations.extend(validate_row(path, i + 1, m, anchors))
        elif line.lstrip().startswith(
            '<strong><span style="color: #2563eb;">Definition:'
        ):
            # Shape looks like an inline O/M/A/C line but didn't match INLINE_RE.
            violations.append(
                f"{path}:{i + 1}: inline 'Definition:' line does not match "
                f"canonical shape "
                f"'<strong>...Definition:</strong> [Name](...) · [O](...) · "
                f"[M](...) · [A](...) · [C](...)'"
            )
        i += 1

    return violations


def validate_row(
    path: Path,
    lineno: int,
    match: re.Match[str],
    anchors: set[str],
) -> list[str]:
    """Validate the O/M/A/C href resolution for a single widget/inline row."""
    violations: list[str] = []
    name = match.group("name")
    link_href = match.group("link")
    o_href = match.group("o")
    m_href = match.group("m")
    a_href = match.group("a")
    c_href = match.group("c")

    for label, href in (
        ("link", link_href),
        ("O", o_href),
        ("M", m_href),
        ("A", a_href),
        ("C", c_href),
    ):
        slug = slug_from_ch5_href(href)
        if slug is None:
            violations.append(
                f"{path}:{lineno}: O/M/A/C row [{name}] {label}-link does not "
                f"point into Chapter Three: {href}"
            )
            continue
        if not anchor_resolves_for_widget(slug, anchors):
            violations.append(
                f"{path}:{lineno}: O/M/A/C row [{name}] {label}-link anchor "
                f"#{slug} does not resolve in Chapter Three ({', '.join(CH5_ALL)})"
            )
    return violations


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        help="Workspace root (default: current directory).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path(args.root)

    ch5_path = root / CH5_FILENAME
    if not ch5_path.exists():
        print(f"Missing required file: {ch5_path}", file=sys.stderr)
        return 2

    anchors = collect_all_ch5_anchors(root)

    violations: list[str] = []
    for fname in CH5_ALL:
        p = root / fname
        if p.exists():
            violations.extend(audit_chapter_five(p))

    for consumer_name in CONSUMERS:
        consumer = root / consumer_name
        if not consumer.exists():
            # Silent skip: consumer list is stable but tolerate file removals.
            continue
        violations.extend(audit_widgets_in_file(consumer, anchors))

    if violations:
        for v in violations:
            print(v, file=sys.stderr)
        print(
            f"\nFAIL: {len(violations)} Chapter Three anchor / O/M/A/C widget "
            f"integrity violation(s).",
            file=sys.stderr,
        )
        return 1

    print(
        "PASS: Chapter Three definition entries carry canonical anchors and "
        "all O/M/A/C widget rows resolve to live Chapter Three anchors."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
