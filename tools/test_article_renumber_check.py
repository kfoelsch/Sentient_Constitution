#!/usr/bin/env python3
"""Tests for tools/article_renumber_check.py (ARTICLE-RENUMBER-CHECK-01)."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from article_renumber_check import check, numeral_counts, parse_map, remap_history  # noqa: E402

PART = """# Part D

## Articles

### Article XVIII: Security Limits

Security text. See Article XX-A.

#### Article XVIII-A: Covert Power

Covert text.

### Article XIX: Audit and Verification

Audit text.

#### Article XIX-A: Auditability

Evidence text.

## Closing
"""

PART_AFTER = """# Part D

## Articles

### Article XVIII: Audit and Verification

Audit text.

#### Article XVIII-A: Auditability

Evidence text.

### Article XIX: Security Limits

Security text. See Article XX-A.

#### Article XIX-A: Covert Power

Covert text.

## Closing
"""

MAP = "XVIII=XIX,XIX=XVIII"


class RenumberCheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.git("init", "-q")
        self.write("core_04.020_rights_part_d.md", PART)
        self.write("guide.md", "Audit is in Article XIX and [XIX-A](core_04.020_rights_part_d.md#article-xix-a-auditability); also Articles XVII-XIX and XXIII.\n")
        self.write("project/reviews/old.md", "Then: [Article XIX](../../core_04.020_rights_part_d.md#article-xix-audit-and-verification) was audit.\n")
        self.write("translations/fr/part_d.md", "Article XIX\n")
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
        self.base = self.git("rev-parse", "HEAD").strip()
        self.write("core_04.020_rights_part_d.md", PART_AFTER)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def git(self, *args: str) -> str:
        return subprocess.check_output(["git", *args], cwd=self.root, text=True)

    def write(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def run_check(self) -> list[str]:
        return check(self.root, self.base, parse_map(MAP), "core_04.020_rights_part_d.md", ("translations/",))

    def test_correct_renumbering_passes(self) -> None:
        self.write("guide.md", "Audit is in Article XVIII and [XVIII-A](core_04.020_rights_part_d.md#article-xviii-a-auditability); also Articles XVII-XVIII and XIX and XXIII.\n")
        self.assertEqual(self.run_check(), [])

    def test_double_renumbering_fails(self) -> None:
        self.write("guide.md", "Audit is in Article XIX and [XVIII-A](core_04.020_rights_part_d.md#article-xviii-a-auditability); also Articles XVII-XVIII and XIX and XXIII.\n")
        self.assertTrue(any("guide.md: citations of XIX" in f for f in self.run_check()))

    def test_dropped_unmapped_numeral_fails(self) -> None:
        self.write("guide.md", "Audit is in Article XVIII and [XVIII-A](core_04.020_rights_part_d.md#article-xviii-a-auditability); also Articles XVII-XVIII and XIX.\n")
        self.assertTrue(any("citations of XXIII" in f for f in self.run_check()))

    def test_broken_anchor_fails(self) -> None:
        self.write("guide.md", "Audit is in Article XVIII and [XVIII-A](core_04.020_rights_part_d.md#article-xviii-a-covert-power); also Articles XVII-XVIII and XIX and XXIII.\n")
        self.assertTrue(any("missing Article anchor" in f for f in self.run_check()))

    def test_frozen_and_history_text_fail(self) -> None:
        self.write("guide.md", "Audit is in Article XVIII and [XVIII-A](core_04.020_rights_part_d.md#article-xviii-a-auditability); also Articles XVII-XVIII and XIX and XXIII.\n")
        self.write("translations/fr/part_d.md", "Article XVIII\n")
        self.write("project/reviews/old.md", "Then: [Article XVIII](../../core_04.020_rights_part_d.md#article-xviii-audit-and-verification) was audit.\n")
        findings = self.run_check()
        self.assertTrue(any("frozen path changed" in f for f in findings))
        self.assertTrue(any("dated history text changed" in f for f in findings))

    def test_remap_history_retargets_by_title(self) -> None:
        self.write("guide.md", "Audit is in Article XVIII and [XVIII-A](core_04.020_rights_part_d.md#article-xviii-a-auditability); also Articles XVII-XVIII and XIX and XXIII.\n")
        remap_history(self.root, self.base, "core_04.020_rights_part_d.md", ["project/reviews/old.md"])
        text = (self.root / "project/reviews/old.md").read_text(encoding="utf-8")
        self.assertIn("[Article XIX](../../core_04.020_rights_part_d.md#article-xviii-audit-and-verification)", text)
        self.assertEqual(self.run_check(), [])

    def test_block_not_verbatim_fails(self) -> None:
        self.write("core_04.020_rights_part_d.md", PART_AFTER.replace("Covert text.", "Covert text changed."))
        self.assertTrue(any("not a verbatim move" in f for f in self.run_check()))

    def test_range_expansion(self) -> None:
        cites, _ = numeral_counts("Articles XIV-XVI and XX/XX")
        self.assertEqual(dict(cites), {"XIV": 1, "XV": 1, "XVI": 1})

    def test_map_must_be_permutation(self) -> None:
        with self.assertRaises(SystemExit):
            parse_map("XVIII=XIX")


if __name__ == "__main__":
    unittest.main()
