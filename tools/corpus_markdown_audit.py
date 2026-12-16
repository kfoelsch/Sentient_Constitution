#!/usr/bin/env python3
"""Structural Markdown checks on Sentient Constitution corpus files.

Catches recurring editorial failures (e.g. flattened nested list items) that do
not affect reference_audit but break reader scanability and intended hierarchy.

Also enforces a blank line before ``---`` horizontal rules (CommonMark / Cursor
preview): a ``---`` line immediately under non-empty text is parsed as a Setext
heading underline, not a thematic break.

Rule MD-HTML-BLOCK-BLANK-01: a standalone ``<br>`` (or ``</details>`` /
``</div>``) line must be followed by a blank line before any Markdown. Otherwise
CommonMark keeps the next line inside the HTML block, so a ``### Heading`` right
under a ``<br>`` spacer renders as literal ``###`` text.

Rule MD-LIST-INTRO-01: a bold list-intro lead-in must end with a colon, not a
period. That covers a standalone ``**Record and showing:**`` line, a
heading-echo run-in (``**Symmetric costly constraints:**`` … then a list), and
a list-item label (``- **Not standing:**`` …). Ordinary run-in labels that do
not restate the heading (``**Admission scope.**``) remain out of scope, with one
exception: the labels directly under a ``§1 Purpose, Role, and Scope`` heading
(``**Purpose:**``, ``**Role:**``, ``**Chapter scope:**``, ``**Out of scope:**``)
must end with a colon too.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

from corpus_paths import binding_corpus_scope

RULE_LIST_INTRO = "MD-LIST-INTRO-01"
RULE_HTML_BLOCK_BLANK = "MD-HTML-BLOCK-BLANK-01"
RULE_GLOSS_CLOSE = "MD-GLOSS-CLOSE-01"
RULE_INDENT_CODE = "MD-INDENT-CODE-01"
RULE_LIST_TRAILING_PROSE = "MD-LIST-TRAILING-PROSE-01"
INDENT_LIST_RE = re.compile(r"^(\s*)(?:[-*+] |\d+\. )")
INDENT_MD_LIKE_RE = re.compile(r"^\s{4,}(?:[-*+] |\d+\. |\*\*[A-Za-z])")
# Opening of an italic "In plain terms" gloss: one ``*`` (not ``**`` bold).
GLOSS_OPEN_RE = re.compile(r"^\*(?!\*)\s*In plain terms\b", re.IGNORECASE)
# Lines that end a paragraph even without a blank line (block-level starts).
GLOSS_PARA_BREAK_RE = re.compile(r"^(?:[-*+] |\d+\. |#{1,6}\s|>|<|\||```|~~~)")
# Standalone HTML lines that open a CommonMark HTML block. The block runs until
# the next blank line, so Markdown directly beneath (e.g. a heading) is
# swallowed and rendered as literal text.
HTML_BLOCK_LINE_RE = re.compile(r"^(?:<br\s*/?>|</details>|</div>)$", re.IGNORECASE)
# ASCII period plus CJK/Devanagari/Bengali danda and Urdu full stop.
LIST_INTRO_PERIODS = frozenset(".。।۔")
LIST_INTRO_HEADER_RE = re.compile(r"^\*\*(.+)[.\u3002\u0964\u06d4]\*\*\s*$")
LIST_ITEM_RE = re.compile(r"^(?:[-*] |\d+\. )")
HEADING_RE = re.compile(r"^#{2,6}\s+(?:\d+(?:\.\d+)*\s+)?(.+)$")
# Normalized title of the standard first section; its bold labels take a colon.
SECTION_ONE_HEADING_NORM = "purpose, role, and scope"
SECTION_NUMBER_PREFIX_RE = re.compile(r"^\d+(?:\.\d+)*\.?\s+")
SECTION_ONE_LABEL_RE = re.compile(r"^(?:<a id=\"[^\"]*\"></a>)*\*\*[^*]+[.\u3002\u0964\u06d4]\*\*\s+\S")
ITALIC_GLOSS_RE = re.compile(r"^\*[^*].*\*$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        default=".",
        help="Workspace root path. Defaults to current directory.",
    )
    parser.add_argument(
        "--file",
        default="subcore_03.020_definition_integrity.md",
        help="Corpus Markdown file for Subcore 3-B definition-integrity slices (under --root).",
    )
    parser.add_argument(
        "--ch4-file",
        default="subcore_03.030_burden_traceability_verification.md",
        help="Corpus Markdown file for Subcore 3-C traceability slices (under --root).",
    )
    parser.add_argument(
        "--thematic-break-files",
        default=None,
        help=(
            "Comma-separated Markdown paths (under --root) for horizontal-rule "
            "blank-line audit. Default: core + corpus annexes + key support docs."
        ),
    )
    return parser.parse_args()


def load_text(path: pathlib.Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        raise SystemExit(f"Missing required file: {path}")


def slice_between(text: str, start_line: str, end_line: str) -> str | None:
    """Inclusive start, exclusive end; both must be line prefixes at line start."""
    lines = text.splitlines()
    start_i = end_i = None
    for i, line in enumerate(lines):
        if line.startswith(start_line):
            start_i = i
            break
    if start_i is None:
        return None
    for j in range(start_i + 1, len(lines)):
        if lines[j].startswith(end_line):
            end_i = j
            break
    if end_i is None:
        return None
    return "\n".join(lines[start_i:end_i])


def next_non_empty(lines: list[str], start: int) -> int:
    j = start
    while j < len(lines) and not lines[j].strip():
        j += 1
    return j


def next_content_after_header(lines: list[str], header_i: int) -> int:
    """Skip blanks and ``<a id>`` tags after a standalone bold header."""
    j = next_non_empty(lines, header_i + 1)
    while j < len(lines) and lines[j].strip().startswith("<a id="):
        j = next_non_empty(lines, j + 1)
    return j


def is_markdown_list_item(line: str) -> bool:
    return bool(LIST_ITEM_RE.match(line.lstrip(" \t")))


def first_closed_bold_parts(text: str) -> tuple[str, str] | None:
    if not text.startswith("**"):
        return None
    close = text.find("**", 2)
    if close < 2:
        return None
    return text[2:close], text[close + 2 :]


def first_closed_bold(stripped: str) -> str | None:
    parts = first_closed_bold_parts(stripped)
    return None if parts is None else parts[0]


def split_list_item(raw: str) -> tuple[str, str] | None:
    match = re.match(r"^(\s*(?:[-*] |\d+\. ))(.*)$", raw)
    if not match:
        return None
    return match.group(1), match.group(2)


def normalize_heading_title(text: str) -> str:
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_`]", "", text)
    text = re.sub(r"\s+", " ", text).strip().casefold()
    return text.rstrip(".:")


def is_section_chrome(stripped: str, details_depth: int) -> bool:
    if not stripped or details_depth > 0:
        return True
    if stripped.startswith(("<a id=", "<br", "<details", "</details", "<summary", "</summary")):
        return True
    if stripped.startswith(">"):
        return True
    if ITALIC_GLOSS_RE.match(stripped):
        return True
    return False


def introduces_following_list(lines: list[str], header_i: int) -> bool:
    j = next_content_after_header(lines, header_i)
    return j < len(lines) and is_markdown_list_item(lines[j])


def list_intro_error(path_label: str, line_no: int, stripped: str) -> str:
    preview = stripped if len(stripped) <= 80 else stripped[:77] + "..."
    return (
        f"{path_label}:{line_no}: bold list-intro header must end with a colon, "
        f"not a period ({RULE_LIST_INTRO}): {preview!r}"
    )


def ends_with_list_intro_period(text: str) -> bool:
    return bool(text) and text[-1] in LIST_INTRO_PERIODS


def translation_markdown_files(root: pathlib.Path) -> list[pathlib.Path]:
    base = root / "translations"
    if not base.is_dir():
        return []
    return sorted(path for path in base.rglob("*.md") if path.is_file())


def list_item_label_needs_colon(body: str, following_is_list: bool) -> bool:
    parts = first_closed_bold_parts(body)
    if parts is None:
        return False
    inner, after = parts
    if not ends_with_list_intro_period(inner):
        return False
    return bool(after.strip()) or following_is_list


def check_list_intro_colon(lines: list[str], path_label: str) -> list[str]:
    """Bold list-intro lead-ins (standalone, heading-echo, or list-item) must use a colon."""
    errors: list[str] = []
    in_fence = False
    details_depth = 0
    heading_norm: str | None = None
    seen_body = False
    for i, raw in enumerate(lines):
        stripped = raw.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if stripped.startswith("<details"):
            details_depth += 1
        elif stripped.startswith("</details"):
            details_depth = max(0, details_depth - 1)
        heading_m = HEADING_RE.match(stripped)
        if heading_m and details_depth == 0:
            heading_norm = normalize_heading_title(heading_m.group(1))
            seen_body = False
            continue
        if (
            details_depth == 0
            and heading_norm is not None
            and SECTION_NUMBER_PREFIX_RE.sub("", heading_norm) == SECTION_ONE_HEADING_NORM
            and SECTION_ONE_LABEL_RE.match(stripped)
        ):
            errors.append(list_intro_error(path_label, i + 1, stripped))
            continue
        if is_section_chrome(stripped, details_depth):
            continue
        flagged = False
        if not seen_body:
            inner = first_closed_bold(stripped)
            if (
                heading_norm
                and inner is not None
                and ends_with_list_intro_period(inner)
                and normalize_heading_title(inner) == heading_norm
                and introduces_following_list(lines, i)
            ):
                errors.append(list_intro_error(path_label, i + 1, stripped))
                flagged = True
            seen_body = True
        if flagged:
            continue
        item = split_list_item(raw)
        if item is not None:
            _prefix, body = item
            if list_item_label_needs_colon(body, introduces_following_list(lines, i)):
                errors.append(list_intro_error(path_label, i + 1, stripped))
            continue
        if stripped.startswith(("#", "<", ">", "|")):
            continue
        if not LIST_INTRO_HEADER_RE.match(stripped):
            continue
        if not introduces_following_list(lines, i):
            continue
        errors.append(list_intro_error(path_label, i + 1, stripped))
    return errors


def is_nested_bullet(line: str) -> bool:
    stripped = line.lstrip(" \t")
    if line.startswith("\t"):
        return stripped.startswith(("- ", "* "))
    if line.startswith("  "):
        return stripped.startswith(("- ", "* "))
    return False


def collect_immediate_nested_bullets(section_lines: list[str], parent_i: int) -> list[str]:
    children: list[str] = []
    j = next_non_empty(section_lines, parent_i + 1)
    while j < len(section_lines):
        line = section_lines[j]
        stripped = line.strip()
        if not stripped:
            j += 1
            continue
        if line.startswith("#"):
            break
        if is_nested_bullet(line):
            children.append(line)
            j += 1
            continue
        if line.startswith(("- ", "* ")):
            break
        if children:
            j += 1
            continue
        break
    return children


def check_oec_intro_sublist_nesting(lines: list[str], path_label: str) -> list[str]:
    """O/E/C lines that introduce sublists must use nested child bullets."""
    errors: list[str] = []

    for i, raw in enumerate(lines):
        stripped = raw.strip()
        if not (
            stripped.startswith("- O:")
            or stripped.startswith("- E:")
            or stripped.startswith("- C:")
        ):
            continue
        if not stripped.endswith(":"):
            continue

        saw_child = False
        j = i + 1
        while j < len(lines):
            nxt = lines[j]
            nxt_stripped = nxt.strip()
            if not nxt_stripped:
                j += 1
                continue
            if nxt_stripped.startswith(("#", "<a id=", "<details>", "</details>", "---")):
                break
            if nxt_stripped.startswith(("- O:", "- E:", "- C:")):
                break
            if nxt.startswith(("  - ", "  * ", "\t- ", "\t* ")):
                saw_child = True
                j += 1
                continue
            if nxt.startswith(("- ", "* ")) or nxt.startswith((" - ", " * ")):
                preview = stripped if len(stripped) <= 120 else stripped[:117] + "..."
                errors.append(
                    f"{path_label}:{j + 1}: child bullets under {preview!r} must be nested "
                    "with indentation (e.g. '  - '), not written as peer or single-space bullets"
                )
                break
            if saw_child:
                j += 1
                continue
            break

    return errors


def check_ch4_32_mandatory_traceability_bidirectional(section_lines: list[str]) -> list[str]:
    errors: list[str] = []
    parent_i = None
    for i, line in enumerate(section_lines):
        if line.rstrip() == "- be bidirectional, such that:":
            parent_i = i
            break
    if parent_i is None:
        errors.append(
            "Subcore 3-C Chapter Two §8.2: missing parent bullet '- be bidirectional, such that:'"
        )
        return errors

    children = collect_immediate_nested_bullets(section_lines, parent_i)
    if len(children) < 2:
        errors.append(
            "Subcore 3-C Chapter Two §8.2: '- be bidirectional, such that:' must be followed by at least two nested child bullets"
        )

    return errors


DEFAULT_THEMATIC_BREAK_TARGETS: tuple[str, ...] = (
    "core_00.000_preamble.md",
    "core_02.000_values_principles.md",
    "core_02.010_values_principles_continuity_aim.md",
    "core_02.020_interaction_interpretation.md",
    "core_02.030_constitutional_interpretation.md",
    "core_02.040_stewardship_capacity_principles.md",
    "core_02.050_governance_incentive_application.md",
    "subcore_03.010_definition_structure.md",
    "subcore_03.020_definition_integrity.md",
    "subcore_03.030_burden_traceability_verification.md",
    "core_03.000_definitions_home.md",
    "subcore_03.040_apex_accountability_leg.md",
    "subcore_03.045_apex_continuity_aim.md",
    "subcore_03.050_apex_flourishing_aim.md",
    "subcore_03.055_apex_oversight_leg.md",
    "subcore_03.060_apex_participation_leg.md",
    "subcore_03.065_apex_timeliness_leg.md",
    "subcore_03.068_apex_constitutional_performance.md",
    "subcore_03.070_band_accountability.md",
    "subcore_03.075_band_continuity.md",
    "subcore_03.080_band_integrative.md",
    "subcore_03.085_band_oversight.md",
    "subcore_03.090_band_participation.md",
    "core_06.000_functional_independence_separation_of_duties.md",
    "subcore_08.020_system_alignment_certification_evaluation.md#subcore-8-b-system-alignment-certification--evaluation",
    "subcore_10.020_standing_assessment.md",
    "subcore_10.040_standing_measurement.md",
    "subcore_10.060_standing_integration.md",
    "core_11.000_contribution_consequences.md",
    "core_12.000_violation_consequences.md",
    "core_13.000_final_effect_restoration_enforcement.md",
    "core_14.000_misconduct_designation.md",
    "subcore_14.010_misconduct_pattern_applications.md",
    "core_16.000_forum.md",
    "core_17.000_forum_families_escalation_timeliness_support.md",
    "core_18.000_assemblies.md",
    "core_19.000_enforcement.md",
    "subcore_19.010_special_enforcement.md",
    "core_04.000_rights_part_a.md",
    "core_04.010_rights_part_b.md",
    "core_04.020_rights_part_c.md",
    "core_04.030_rights_part_d.md",
    "core_04.040_rights_part_e.md",
    "core_04.050_rights_part_f.md",
    "core_04.060_rights_part_g.md",
    "core_20.000_governance.md",
    "core_21.000_non_regression.md",
    "core_22.000_amendment_ratification.md",
    "core_23.000_expansion_supremacy.md",
    "core_24.000_incorporation.md",
    "corpus_systems.md",
    "corpus_institutions.md",
    "corpus_forum.md",
    "corpus_joint_structure.md",
    "project/CONSTITUTIONAL_REGRESSION_SCENARIOS.md",
    "README.md",
    "doc_architecture.md",
    "archive/ARCHITECTURE_PRIMER_ARCHIVED_2026-05-08.md",
)


def check_horizontal_rule_preceding_blank(lines: list[str], path_label: str) -> list[str]:
    """``---`` must be preceded by a blank line (avoid Setext H2 misparsing)."""
    errors: list[str] = []
    in_fence = False
    in_yaml_fm = False

    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if i == 0 and s == "---":
            in_yaml_fm = True
            continue
        if in_yaml_fm:
            if s == "---":
                in_yaml_fm = False
            continue
        if s != "---":
            continue
        if i == 0:
            continue
        if lines[i - 1].strip() != "":
            prev = lines[i - 1].strip()
            preview = prev if len(prev) <= 120 else prev[:117] + "..."
            errors.append(
                f"{path_label}:{i + 1}: horizontal rule '---' must be preceded by a "
                f"blank line (CommonMark Setext ambiguity); previous text: {preview!r}"
            )
    return errors


def check_html_block_following_blank(lines: list[str], path_label: str) -> list[str]:
    """Standalone ``<br>``-type lines must be followed by a blank line before Markdown."""
    errors: list[str] = []
    in_fence = False
    for i, line in enumerate(lines[:-1]):
        s = line.strip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence or not HTML_BLOCK_LINE_RE.match(s):
            continue
        nxt = lines[i + 1].strip()
        if not nxt or nxt.startswith("<"):
            continue
        preview = nxt if len(nxt) <= 120 else nxt[:117] + "..."
        errors.append(
            f"{path_label}:{i + 2}: Markdown directly after {s!r} is swallowed into the "
            f"HTML block; insert a blank line ({RULE_HTML_BLOCK_BLANK}): {preview!r}"
        )
    return errors


def italic_span_closed(last_line: str) -> bool:
    """True when the paragraph's last line ends with a single closing ``*``.

    A trailing ``**`` is a bold closer and does not close the italic; ``***``
    (bold closer plus italic closer) does.
    """
    t = last_line.rstrip()
    return t.endswith("*") and (not t.endswith("**") or t.endswith("***"))


def check_gloss_italic_closed(lines: list[str], path_label: str) -> list[str]:
    """MD-GLOSS-CLOSE-01: ``*In plain terms: ...`` paragraphs must close with ``*``."""
    errors: list[str] = []
    in_fence = False
    i, n = 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            i += 1
            continue
        if in_fence or not GLOSS_OPEN_RE.match(s):
            i += 1
            continue
        j = i
        while (
            j + 1 < n
            and lines[j + 1].strip()
            and not GLOSS_PARA_BREAK_RE.match(lines[j + 1].strip())
        ):
            j += 1
        if not italic_span_closed(lines[j]):
            tail = lines[j].strip()
            tail = tail if len(tail) <= 80 else "..." + tail[-77:]
            errors.append(
                f"{path_label}:{i + 1}: italic gloss opens with '*In plain terms' but the "
                f"paragraph does not end with a closing '*' (renders a literal asterisk "
                f"and drops the italics) ({RULE_GLOSS_CLOSE}); paragraph ends: {tail!r}"
            )
        i = j + 1
    return errors


def resolve_thematic_paths(root: pathlib.Path, arg: str | None) -> list[pathlib.Path]:
    if arg is None:
        names = [
            *binding_corpus_scope(root, include_support_docs=True),
            "project/CONSTITUTIONAL_REGRESSION_SCENARIOS.md",
            "archive/ARCHITECTURE_PRIMER_ARCHIVED_2026-05-08.md",
        ]
    else:
        names = tuple(n.strip() for n in arg.split(",") if n.strip())
    paths: list[pathlib.Path] = []
    for name in names:
        p = root / name
        if p.is_file():
            paths.append(p)
    return paths


def check_ch2_42_evansion_nesting(section_lines: list[str]) -> list[str]:
    """First category under Common Evasion Patterns must retain nested examples."""
    errors: list[str] = []
    cat_i = None
    for i, line in enumerate(section_lines):
        if line.rstrip().startswith("- **Fake measures and paperwork**"):
            cat_i = i
            break
    if cat_i is None:
        errors.append(
            "Subcore 3-B §4.1: missing category line '- **Fake measures and paperwork**'"
        )
        return errors

    children = collect_immediate_nested_bullets(section_lines, cat_i)
    if not children:
        errors.append(
            "Subcore 3-B §4.1: missing nested lines under Fake measures and paperwork"
        )
        return errors
    return errors


def check_unintended_indented_code_block(lines: list[str], label: str) -> list[str]:
    """Flag 4+ leading spaces on Markdown list/bold lines after a column-0 block (MD-INDENT-CODE-01).

    In CommonMark, a column-0 block (such as a table or paragraph) terminates any
    enclosing list. A subsequent blank line followed by 4+ leading spaces is then
    parsed as an indented code block rather than a nested list item, rendering
    raw Markdown syntax in a monospace box.
    """
    errors: list[str] = []
    in_fence = False
    in_list = False
    after_blank = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            in_list = False
            after_blank = False
            continue
        if in_fence:
            continue
        if not stripped:
            after_blank = True
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent == 0:
            in_list = bool(INDENT_LIST_RE.match(line))
            after_blank = False
            continue
        if not in_list and after_blank and indent >= 4 and INDENT_MD_LIKE_RE.match(line):
            errors.append(
                f"{label}:{idx}: {RULE_INDENT_CODE}: 4+ leading spaces after a column-0 block "
                f"starts an unintended indented code block in CommonMark: {stripped[:90]!r}"
            )
        if INDENT_LIST_RE.match(line) and indent < 4:
            in_list = True
        after_blank = False
    return errors


def check_list_trailing_prose(lines: list[str], label: str) -> list[str]:
    """Flag column-0 prose or bold headers immediately after a list item without a blank line (MD-LIST-TRAILING-PROSE-01).

    In CommonMark, unindented text on the line immediately after a list item is
    parsed as a lazy continuation of that item rather than a separate paragraph
    or group label.
    """
    errors: list[str] = []
    in_fence = False
    in_comment = False
    prev_was_list_item = False
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if in_comment:
            if "-->" in line:
                in_comment = False
            prev_was_list_item = False
            continue
        if stripped.startswith("<!--"):
            in_comment = "-->" not in stripped
            prev_was_list_item = False
            continue
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            prev_was_list_item = False
            continue
        if in_fence:
            continue
        if not stripped:
            prev_was_list_item = False
            continue
        is_list = bool(INDENT_LIST_RE.match(line))
        if (
            prev_was_list_item
            and not line[0].isspace()
            and not is_list
            and not stripped.startswith(("#", ">", "|", "---", "<"))
        ):
            errors.append(
                f"{label}:{idx}: {RULE_LIST_TRAILING_PROSE}: column-0 text immediately after a "
                f"list item without a blank line becomes a lazy continuation in CommonMark: "
                f"{stripped[:90]!r}"
            )
        prev_was_list_item = is_list
    return errors


def main() -> int:
    args = parse_args()
    root = pathlib.Path(args.root).resolve()
    ch3_path = root / args.file
    ch4_path = root / args.ch4_file
    ch3_text = load_text(ch3_path)
    ch4_text = load_text(ch4_path)

    findings: list[str] = []
    thematic_paths = resolve_thematic_paths(root, args.thematic_break_files)

    for tb_path in thematic_paths:
        tb_lines = tb_path.read_text(encoding="utf-8").splitlines()
        rel = tb_path.relative_to(root).as_posix()
        findings.extend(check_horizontal_rule_preceding_blank(tb_lines, rel))
        findings.extend(check_oec_intro_sublist_nesting(tb_lines, rel))

    html_block_paths = {p.resolve() for p in thematic_paths}
    html_block_paths.update(
        (root / rel).resolve()
        for rel in binding_corpus_scope(root, include_support_docs=True)
        if (root / rel).is_file()
    )
    html_block_paths.update(p.resolve() for p in translation_markdown_files(root))
    for hb_path in sorted(html_block_paths):
        rel = hb_path.relative_to(root).as_posix()
        findings.extend(
            check_html_block_following_blank(
                hb_path.read_text(encoding="utf-8").splitlines(), rel
            )
        )
        findings.extend(
            check_gloss_italic_closed(
                hb_path.read_text(encoding="utf-8").splitlines(), rel
            )
        )

    for rel in binding_corpus_scope(root):
        path = root / rel
        if path.is_file():
            file_lines = path.read_text(encoding="utf-8").splitlines()
            findings.extend(check_list_intro_colon(file_lines, rel))
            findings.extend(check_unintended_indented_code_block(file_lines, rel))
            findings.extend(check_list_trailing_prose(file_lines, rel))

    for path in translation_markdown_files(root):
        rel = path.relative_to(root).as_posix()
        findings.extend(
            check_list_intro_colon(path.read_text(encoding="utf-8").splitlines(), rel)
        )

    s65 = slice_between(
        ch4_text,
        "### 4. Definition Traceability Requirement",
        "### 5. Observability of Traceability Requirement",
    )
    if s65 is None:
        findings.append(
            "Could not slice Subcore 3-C §4 (missing heading or section 5 boundary)"
        )
    else:
        findings.extend(
            check_ch4_32_mandatory_traceability_bidirectional(s65.splitlines())
        )

    s42 = slice_between(
        ch3_text,
        "#### 4.1 Common Evasion Patterns",
        "#### 4.2 Cross-Component Scope Integrity Constraint",
    )
    if s42 is None:
        findings.append(
            "Could not slice Subcore 3-B §4.1 (missing heading or §4.2 boundary)"
        )
    else:
        findings.extend(check_ch2_42_evansion_nesting(s42.splitlines()))

    print("Corpus Markdown structure audit:")
    print(f"- Subcore 3-B slice file: {args.file}")
    print(f"- Subcore 3-C slice file: {args.ch4_file}")
    print(
        "- Horizontal-rule (---) blank-line targets: "
        + ", ".join(p.relative_to(root).as_posix() for p in thematic_paths)
    )
    if findings:
        print("- Result: FAIL")
        for f in findings:
            print(f"  - {f}")
        return 1

    print("- Result: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
