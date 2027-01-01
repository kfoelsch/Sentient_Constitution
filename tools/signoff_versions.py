#!/usr/bin/env python3
"""What changed in a signed file since the custodian signed it (SIGN-OFF-VERSION-01).

The sign-off ledger stores, for each signed file, the Git blob ID of the text the custodian signed. The ID
is both a fingerprint (a later edit changes it) and the key that brings the signed text back from Git
history. Comparison leaves out link targets, HTML, emphasis, punctuation at the end of a word, list marks,
the Trace and Corpus placement widgets, and citation wiring (the number or title of a cited chapter,
article, subcore, or section, which the citation audits check). Everything else is shown. It does not
judge meaning; when in doubt a change is listed.
"""

from __future__ import annotations

import difflib
import hashlib
import re
import subprocess
from pathlib import Path

WIDGET_RE = re.compile(
    r"<details>\s*<summary>(?:(?!</summary>).)*?>(?:Trace|Corpus placement)\b(?:(?!</summary>).)*</summary>"
    r".*?</details>",
    re.S,
)
NUM = (r"(?:(?:Twenty|Thirty)(?:-(?:One|Two|Three|Four|Five|Six|Seven|Eight|Nine))?|One|Two|Three|Four|Five|Six"
       r"|Seven|Eight|Nine|Ten|Eleven|Twelve|Thirteen|Fourteen|Fifteen|Sixteen|Seventeen|Eighteen|Nineteen)")
ID = rf"(?:Chapter {NUM}|Article [IVXL]+(?:-[A-Z])?|Subcore \d+-[A-Z]+|C(?:S|I|F|JS)-\d+(?:\.\d+)*)"
GLOSS_RE = re.compile(rf"(\b{ID}\*{{0,2}}(?: §\s*[\d.]+)?)\s*\(\*[^()]*\*\)")
LINK_TITLE_RE = re.compile(rf"^(\**{ID}(?: §\s*[\d.]+)?)(?=[\s*]).*$")
SEP = r"(?:, and |, or |, | and | or | through |–)"
CITE_RES = (
    (re.compile(rf"\bChapters? {NUM}(?:{SEP}{NUM})*"), re.compile(NUM)),
    (re.compile(rf"\bArticles? [IVXL]+(?:-[A-Z])?(?:{SEP}[IVXL]+(?:-[A-Z])?)*"), re.compile(r"\b[IVXL]+(?:-[A-Z])?\b")),
    (re.compile(rf"\bSubcores? \d+-[A-Z]+(?:{SEP}\d+-[A-Z]+)*"), re.compile(r"\b\d+-[A-Z]+\b")),
    (re.compile(r"\bC(?:S|I|F|JS)-\d+(?:\.\d+)*"), re.compile(r".+")),
)
HEADING_RE = re.compile(r"^#{1,6}\s+(.*)$")


def blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def signed_text(root: Path, blob: str) -> str | None:
    """The text the custodian signed, or None when this clone does not hold it."""
    try:
        out = subprocess.run(["git", "cat-file", "blob", blob], cwd=root, capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return out.stdout.decode("utf-8", errors="replace")


def visible_lines(text: str) -> list[tuple[str, str]]:
    """(section heading, visible words) for each line that says something."""
    text = WIDGET_RE.sub("", text)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    out: list[tuple[str, str]] = []
    section = "Opening"
    for raw in text.split("\n"):
        line = re.sub(r"\[([^\]]*)\]\([^)]*\)", lambda m: LINK_TITLE_RE.sub(r"\1", m.group(1)), raw)
        line = GLOSS_RE.sub(r"\1", line)
        line = re.sub(r"<[^>]+>", "", line)
        line = re.sub(r"[*_`]", "", line)
        heading = HEADING_RE.match(line)
        if heading:
            line = heading.group(1)
            line = re.sub(r"^\d+(?:\.\d+)*\.?\s+", "", line)
            section = line.strip()
        line = re.sub(r"§+\s*\d+(?:\.\d+)*", "§", line)
        line = re.sub(r"^\s*(?:[-+>]|\d+\.)\s+", "", line)
        line = " ".join(line.split())
        if line.strip("-| :"):
            out.append((section, line))
    return out


def keys(line: str) -> list[str]:
    """The words of a line as compared: citation numbers become #, case and closing punctuation drop."""
    for whole, part in CITE_RES:
        line = whole.sub(lambda m: part.sub("#", m.group(0)), line)
    # A displayed file name is link wiring, like the link target: a rename is not a change of wording.
    line = re.sub(r"[\w./-]+\.md\b", "#", line)
    return [w.lower().strip(".,;:()") for w in line.split()]


def word_diff(old: str, new: str) -> str:
    a, b = old.split(), new.split()
    ka, kb = keys(old), keys(new)
    parts: list[str] = []
    for op, i, j, k, m in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
        if op == "equal":
            same = b[k:m]
            parts.append(" ".join(same) if len(same) <= 16 else " ".join(same[:8] + ["…"] + same[-8:]))
            continue
        if i != j:
            parts.append("~~" + " ".join(a[i:j]) + "~~")
        if k != m:
            parts.append("**" + " ".join(b[k:m]) + "**")
    return " ".join(parts)


def changes(old: str, new: str) -> list[tuple[str, str]]:
    """(section, marked-up change) for each changed passage. Text that only moved is not listed."""
    a, b = visible_lines(old), visible_lines(new)
    wa, wb = [t for _, t in a], [t for _, t in b]
    qa, qb = [" ".join(w for w in keys(t) if w) for t in wa], [" ".join(w for w in keys(t) if w) for t in wb]

    def close(x: int, y: int) -> float:
        return difflib.SequenceMatcher(None, qa[x].split(), qb[y].split()).ratio()

    removed: list[tuple[str, str, str]] = []
    found: list[tuple[str, str | None, str | None]] = []
    for op, i, j, k, m in difflib.SequenceMatcher(None, qa, qb, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        olds, news = list(range(i, j)), list(range(k, m))
        # Pair each new line with the closest old line in the same passage.
        for y in news:
            best = max(olds, key=lambda x: close(x, y), default=None)
            if best is not None and close(best, y) >= 0.5:
                olds.remove(best)
                found.append((b[y][0], wa[best], wb[y]))
            else:
                found.append((b[y][0], None, wb[y]))
        removed.extend((a[x][0], wa[x], qa[x]) for x in olds)
    gone = [q for _, _, q in removed]
    out: list[tuple[str, str]] = []
    for section, before, after in found:
        moved = " ".join(w for w in keys(after or "") if w)
        if before is None and moved in gone:
            gone.remove(moved)
            continue
        out.append((section, word_diff(before or "", after or "")))
    for section, before, key in removed:
        if key in gone:
            gone.remove(key)
            out.append((section, f"~~{before}~~"))
    return out
