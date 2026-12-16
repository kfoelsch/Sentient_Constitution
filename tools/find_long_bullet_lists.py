#!/usr/bin/env python3
"""Find Markdown unordered lists with five or more sibling bullets.

Without paths, scan the full binding corpus. With paths, scan the named files.
Nested lists are counted separately from their parents. This is a review aid:
a long list is not necessarily a defect and the command does not change files.

It also counts heavy bullets: bullets whose visible text (links reduced to their
label, emphasis markers dropped) runs past --heavy characters (default 350).
Heavy bullets are advisory; in focus mode they fail only when
LONG_LIST_HEAVY_GATE=1 is set (the Subcore 3 plan gates a file this way once its
reading pass is done).

It also counts inline lists: bullets that pack several items into one line,
either with a semicolon inside the bullet (a closing "; and" or "; or" does not
count) or as a run of four or more comma-separated links. Trace lines (Upstream,
Downstream, Read with) are skipped. Inline lists are advisory: a semicolon can
also join two halves of one thought, so each flag is reviewed, not split blindly.
"""
from __future__ import annotations

import argparse
import os
import re
from dataclasses import dataclass
from pathlib import Path

from corpus_paths import binding_corpus_scope

BULLET = re.compile(r"^( *)([-+*])\s+\S")
HEADING = re.compile(r"^\s*#{1,6}\s+(.+?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


@dataclass
class ListRun:
    start: int
    indent: int
    count: int
    heading: str


LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
EMPHASIS = re.compile(r"\*\*|__|(?<!\w)[*_](?!\s)|(?<!\s)[*_](?!\w)")
TAG = re.compile(r"<[^>]+>")


def visible_length(text: str) -> int:
    """Length of a bullet's text as a reader sees it."""
    text = LINK.sub(r"\1", text)
    text = TAG.sub("", text)
    text = EMPHASIS.sub("", text)
    return len(text.strip())


def find_heavy(text: str, limit: int = 350) -> list[tuple[int, int]]:
    """Return (line number, visible length) for bullets longer than limit, outside fenced code and comments."""
    found: list[tuple[int, int]] = []
    fence_char = ""
    fence_length = 0
    in_comment = False
    for number, original in enumerate(text.splitlines(), 1):
        line = original.expandtabs(4)
        stripped = line.strip()
        if in_comment:
            if '-->' in line:
                in_comment = False
            continue
        if stripped.startswith('<!--'):
            in_comment = '-->' not in stripped
            continue
        fence = FENCE.match(line)
        if fence:
            token = fence.group(1)
            if not fence_char:
                fence_char, fence_length = token[0], len(token)
            elif token[0] == fence_char and len(token) >= fence_length:
                fence_char = ''
            continue
        if fence_char:
            continue
        match = BULLET.match(line)
        if match:
            body = line[match.end() - 1:]
            size = visible_length(body)
            if size > limit:
                found.append((number, size))
    return found


LINK_PLACEHOLDER = "\x00"
TRACE_LABEL = re.compile(r"^(?:\*\*)?(?:Upstream|Downstream|Read with|Sibling Tetrad legs?)\b")
LINK_RUN = re.compile("\x00(?:\\s*,\\s*(?:and |or )?\x00){3,}")


def inline_list_kind(body: str) -> str | None:
    """Return 'semicolon' or 'links' when a bullet holds an inline list, else None."""
    text = LINK.sub(LINK_PLACEHOLDER, body).strip()
    if TRACE_LABEL.match(text):
        return None
    if LINK_RUN.search(text):
        return 'links'
    text = re.sub(r";(?: (?:and|or))?$", "", text)
    depth = 0
    for char in text:
        if char in "([":
            depth += 1
        elif char in ")]":
            depth = max(0, depth - 1)
        elif char == ";" and depth == 0:
            return 'semicolon'
    return None


def find_inline(text: str) -> list[tuple[int, str]]:
    """Return (line number, kind) for bullets holding inline lists, outside fenced code and comments."""
    found: list[tuple[int, str]] = []
    fence_char = ""
    fence_length = 0
    in_comment = False
    for number, original in enumerate(text.splitlines(), 1):
        line = original.expandtabs(4)
        stripped = line.strip()
        if in_comment:
            if '-->' in line:
                in_comment = False
            continue
        if stripped.startswith('<!--'):
            in_comment = '-->' not in stripped
            continue
        fence = FENCE.match(line)
        if fence:
            token = fence.group(1)
            if not fence_char:
                fence_char, fence_length = token[0], len(token)
            elif token[0] == fence_char and len(token) >= fence_length:
                fence_char = ''
            continue
        if fence_char:
            continue
        match = BULLET.match(line)
        if match:
            kind = inline_list_kind(line[match.end() - 1:])
            if kind:
                found.append((number, kind))
    return found


def find_lists(text: str, minimum: int = 5) -> list[ListRun]:
    """Return sibling-list runs, including nested runs, outside fenced code."""
    found: list[ListRun] = []
    stack: list[ListRun] = []
    heading = "(before first heading)"
    fence_char = ""
    fence_length = 0
    in_comment = False

    def close_to(indent: int) -> None:
        while stack and stack[-1].indent >= indent:
            run = stack.pop()
            if run.count >= minimum:
                found.append(run)

    for number, original in enumerate(text.splitlines(), 1):
        line = original.expandtabs(4)
        stripped = line.strip()
        if in_comment:
            if '-->' in line:
                in_comment = False
            continue
        if stripped.startswith('<!--'):
            in_comment = '-->' not in stripped
            continue
        fence = FENCE.match(line)
        if fence:
            token = fence.group(1)
            if not fence_char:
                fence_char, fence_length = token[0], len(token)
            elif token[0] == fence_char and len(token) >= fence_length:
                fence_char = ''
            continue
        if fence_char:
            continue
        match = BULLET.match(line)
        if match:
            indent = len(match.group(1))
            while stack and stack[-1].indent > indent:
                close_to(stack[-1].indent)
            if stack and stack[-1].indent == indent:
                stack[-1].count += 1
            else:
                stack.append(ListRun(number, indent, 1, heading))
            continue
        h = HEADING.match(line)
        if h:
            close_to(0)
            heading = h.group(1)
        elif stripped and stack:
            indent = len(line) - len(line.lstrip())
            if indent <= stack[-1].indent:
                close_to(indent)
    close_to(0)
    return sorted(found, key=lambda run: (run.start, run.indent))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='*', type=Path, help='Markdown files (default: the full binding corpus)')
    parser.add_argument('--minimum', type=int, default=5, help='Minimum sibling bullets (default: 5)')
    parser.add_argument('--heavy', type=int, default=350, help='Visible characters above which a bullet counts as heavy (default: 350)')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--audit', action='store_true', help='Scan the full corpus and summarize findings')
    parser.add_argument('--focus', type=Path, help='With --audit, report and fail on findings in this corpus file')
    args = parser.parse_args()
    if args.minimum < 1:
        parser.error('--minimum must be at least 1')
    root = args.root.resolve()
    if args.audit and args.paths:
        parser.error('--audit scans the full corpus; do not supply paths')
    if args.focus and not args.audit:
        parser.error('--focus requires --audit')
    focus_value = args.focus or (os.environ.get('LONG_LIST_FOCUS') if args.audit else None)
    corpus = [root / name for name in binding_corpus_scope(root) if (root / name).is_file()]
    focus = None
    if focus_value:
        focus = Path(focus_value)
        focus = (focus if focus.is_absolute() else root / focus).resolve()
        if focus not in corpus:
            parser.error('focus must name an existing file in the binding corpus')
    paths = corpus if args.audit else (args.paths or corpus)
    total = 0
    heavy_total = 0
    inline_total = 0
    focus_inline = []
    focus_findings = []
    focus_heavy = []
    for path in paths:
        path = path if path.is_absolute() else root / path
        try:
            label = str(path.relative_to(root))
        except ValueError:
            label = str(path)
        text = path.read_text(encoding='utf-8')
        heavy = find_heavy(text, args.heavy) if args.audit else []
        heavy_total += len(heavy)
        inline = find_inline(text) if args.audit else []
        inline_total += len(inline)
        if focus is not None and path.resolve() == focus:
            focus_inline = [f'{label}:{n}: inline list ({kind})' for n, kind in inline]
        if focus is not None and path.resolve() == focus:
            focus_heavy = [f'{label}:{n}: heavy bullet ({size} characters)' for n, size in heavy]
        for run in find_lists(text, args.minimum):
            result = f'{label}:{run.start}: {run.count} bullets (indent {run.indent}) — {run.heading}'
            total += 1
            if focus is not None and path.resolve() == focus:
                focus_findings.append(result)
            if not args.audit:
                print(result)
    if args.audit and focus is not None:
        for result in focus_findings:
            print(result)
        print(f"{'FAIL' if focus_findings else 'PASS'}: LONG-LIST-01: {len(focus_findings)} list(s) in {focus.relative_to(root)}; scanned {len(corpus)} corpus files ({total} total findings).")
        gate_heavy = os.environ.get('LONG_LIST_HEAVY_GATE') == '1'
        for result in focus_heavy:
            print(result)
        print(f"{'FAIL' if gate_heavy and focus_heavy else 'ADVISORY'}: HEAVY-BULLET: {len(focus_heavy)} bullet(s) over {args.heavy} visible characters in {focus.relative_to(root)} ({heavy_total} across the corpus).")
        for result in focus_inline:
            print(result)
        print(f"ADVISORY: INLINE-LIST: {len(focus_inline)} bullet(s) holding an inline list in {focus.relative_to(root)} ({inline_total} across the corpus).")
        return 1 if focus_findings or (gate_heavy and focus_heavy) else 0
    if args.audit:
        print(f'ADVISORY: LONG-LIST-01: {total} list(s) with at least {args.minimum} sibling bullets across {len(corpus)} corpus files.')
        print(f'ADVISORY: HEAVY-BULLET: {heavy_total} bullet(s) over {args.heavy} visible characters across {len(corpus)} corpus files.')
        print(f'ADVISORY: INLINE-LIST: {inline_total} bullet(s) holding an inline list across {len(corpus)} corpus files.')
    else:
        print(f'{total} list(s) with at least {args.minimum} sibling bullets.')
    return 0



if __name__ == '__main__':
    raise SystemExit(main())
