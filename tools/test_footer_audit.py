#!/usr/bin/env python3
"""Unit tests for tools/footer_audit.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import footer_audit as audit  # noqa: E402


class FooterAuditTest(unittest.TestCase):
    def _audit_one(
        self, rel: str, text: str, prev: str | None, nxt: str
    ) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            target = root / rel.split("#", 1)[0]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            errors: list[str] = []
            audit.audit_file(root, rel, prev, nxt, errors)
            return errors

    def test_valid_prev_and_next_footer_passes(self) -> None:
        text = (
            "# Sample\n\nBody.\n\n---\n\n"
            "**Previous file:** [Prev](prev.md)\n\n"
            "**Next file:** [Next](next.md)\n"
        )
        self.assertEqual(self._audit_one("cur.md", text, "prev.md", "next.md"), [])

    def test_flags_missing_next_wrong_hrefs_adjacent_and_duplicate_hr(self) -> None:
        missing_next = "# Sample\n\nBody only.\n"
        errs = self._audit_one("cur.md", missing_next, "prev.md", "next.md")
        self.assertTrue(any("missing **Next file:**" in e for e in errs))

        bad_footer = (
            "# Sample\n\n---\n\n---\n\n"
            "**Previous file:** [WrongPrev](wrong_prev.md)\n"
            "**Next file:** [WrongNext](wrong_next.md)\n"
        )
        errs2 = self._audit_one("cur.md", bad_footer, "prev.md", "next.md")
        joined = "\n".join(errs2)
        self.assertIn("Next points to 'wrong_next.md'", joined)
        self.assertIn("Previous points to 'wrong_prev.md'", joined)
        self.assertIn("lack blank line between them", joined)
        self.assertIn("duplicate --- before navigation footer", joined)

    def test_flags_mid_file_stale_next_footer(self) -> None:
        text = (
            "# Sample\n\n"
            "**Previous file:** [Prev](prev.md)\n\n"
            "**Next file:** [Next](next.md)\n"
            + "\n".join(f"Trailing line {i}" for i in range(10))
            + "\n"
        )
        errs = self._audit_one("cur.md", text, "prev.md", "next.md")
        self.assertTrue(any("stale mid-file navigation footer" in e for e in errs))

    def test_skips_fragment_addressed_chain_node(self) -> None:
        self.assertEqual(
            self._audit_one("cur.md#section-1", "# No footer needed\n", "prev.md", "next.md"),
            [],
        )


if __name__ == "__main__":
    unittest.main()
