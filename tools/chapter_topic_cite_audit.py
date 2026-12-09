#!/usr/bin/env python3
"""Flag a chapter cited by a number that no longer owns the topic named beside it (CHAPTER-TOPIC-01).

Chapters were renumbered more than once, and prose cites such as "anti-constitutional
misconduct under Subcore 19-A" outlived the move: misconduct designation is Chapter
Fourteen, and Subcore 19-A is now Special Enforcement (move 1327). Move 1328 added the
older standing and forum numbers: "Chapter Fourteen" for Standing Records (Subcore 10-B),
"Chapter Sixteen" for standing effects (Subcore 10-F), "Chapter Twenty-One" for forums
(Chapter Sixteen), and "Chapter Twenty-Two" for forum families (Chapter Seventeen). Each row of ``TOPICS``
names a chapter number, the topic words that belong to another chapter, and that chapter.
A line that cites the number, names one of those topic words, and does not link the cited
chapter's own file is flagged.

Scope: the binding corpus (core, subcore, and adopted implementation files). ``--advisory``
reports without failing.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent
if str(_TOOLS) not in sys.path:
    sys.path.insert(0, str(_TOOLS))

from corpus_paths import binding_corpus_scope  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RULE = "CHAPTER-TOPIC-01"

# (cited number, regex of the cite, topic words owned elsewhere, words that mark a legitimate use,
#  the cited chapter's own file, right owner)
TOPICS = [
    (
        "Chapter Twenty",
        re.compile(r"\b[Cc]hapter\s+(?:\*\*)?[Tt]wenty(?![-\w])"),
        re.compile(r"misconduct|\bACMD\b|designation", re.IGNORECASE),
        re.compile(r"governance|legitimacy|voting|entitlement|stewardship", re.IGNORECASE),
        "core_20.000_governance.md",
        "Chapter Fourteen (Anti-Constitutional Misconduct Designation)",
    ),
    (
        "Chapter Fourteen",
        re.compile(r"\b[Cc]hapter\s+(?:\*\*)?Fourteen(?![-\w])"),
        re.compile(r"Standing Records?\b|Question 1|what happened", re.IGNORECASE),
        re.compile(r"misconduct|\bACMD\b|designation|anti-constitutional|slot 7|section 3\.7|Chapter Fourteen (?:findings|docket|section 7)|Until 20\d\d-", re.IGNORECASE),
        "core_14.000_misconduct_designation.md",
        "Subcore 10-B (Standing Records, Question 1)",
    ),
    (
        "Chapter Sixteen",
        re.compile(r"\b[Cc]hapter\s+(?:\*\*)?Sixteen(?![-\w])"),
        re.compile(r"standing effects?|Question 3|gated[- ]pathway|standing integration", re.IGNORECASE),
        re.compile(r"\bforums?\b|venue|primary stake", re.IGNORECASE),
        "core_16.000_forum.md",
        "Subcore 10-F (standing integration, Question 3)",
    ),
    (
        "Chapter Twenty-Two",
        re.compile(r"\b[Cc]hapters?\s+(?:\*\*)?Twenty-Two(?![-\w])"),
        re.compile(r"\bforums?\b|venue|primary stake|panel", re.IGNORECASE),
        re.compile(r"amendment|ratif|non-regression|weakens? a protection|Until 20\d\d-|v0\.\d", re.IGNORECASE),
        "core_22.000_amendment_ratification.md",
        "Chapter Sixteen (Forums)",
    ),
    (
        "Chapter Twenty-Three",
        re.compile(r"\b[Cc]hapters?\s+(?:\*\*)?Twenty-Three(?![-\w])"),
        re.compile(r"forum famil|forum tiers?|Escalation and Questions for Ruling|Timely Resolution", re.IGNORECASE),
        re.compile(r"expansion|supremacy|external law|amendment|ratif|Until 20\d\d-|v0\.\d", re.IGNORECASE),
        "core_23.000_expansion_supremacy.md",
        "Chapter Seventeen (Forum Families)",
    ),
]


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    cited: str
    owner: str
    text: str

    def format(self) -> str:
        return (f"{self.file}:{self.line}: {RULE}: '{self.cited}' cited beside a topic owned by {self.owner}; "
                f"cite the owner or link the cited chapter: {self.text[:140]!r}")


def scan_text(rel: str, text: str) -> list[Finding]:
    findings: list[Finding] = []
    for no, line in enumerate(text.split("\n"), start=1):
        for cited, cite_re, topic_re, legit_re, own_file, owner in TOPICS:
            if rel.endswith(own_file) or own_file in line:
                continue
            if legit_re is not None and legit_re.search(line):
                continue
            if cite_re.search(line) and topic_re.search(line):
                findings.append(Finding(rel, no, cited, owner, line.strip()))
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--advisory", action="store_true", help="Report findings but exit 0.")
    args = parser.parse_args()
    root = args.root.resolve()
    findings: list[Finding] = []
    for rel in binding_corpus_scope(root):
        path = root / rel
        if path.is_file() and path.suffix == ".md":
            findings.extend(scan_text(rel, path.read_text(encoding="utf-8")))
    if not findings:
        print(f"PASS: {RULE} — no chapter is cited by a number that no longer owns the topic beside it.")
        return 0
    for f in findings:
        print(f"  {f.format()}")
    status = "ADVISORY" if args.advisory else "FAIL"
    print(f"{status}: {RULE} — {len(findings)} finding(s).")
    return 0 if args.advisory else 1


if __name__ == "__main__":
    sys.exit(main())
