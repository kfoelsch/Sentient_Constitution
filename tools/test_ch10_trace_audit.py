#!/usr/bin/env python3
"""Unit tests for tools/ch10_trace_audit.py."""

from __future__ import annotations

import contextlib
import io
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch10_trace_audit as audit  # noqa: E402

TRACE_SUMMARY = '<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>'
NEIGHBORS_SUMMARY = (
    '<summary><strong><span style="color: #2563eb;">Article neighbors (non-operative)</span></strong></summary>'
)


class Ch10TraceAuditTest(unittest.TestCase):
    def _run_on_text(self, text: str) -> tuple[int, str, str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "sample.md").write_text(text, encoding="utf-8")
            out_buf = io.StringIO()
            err_buf = io.StringIO()
            argv = ["ch10_trace_audit.py", "--root", str(root), "--files", "sample.md"]
            with mock.patch.object(sys, "argv", argv):
                with contextlib.redirect_stdout(out_buf), contextlib.redirect_stderr(err_buf):
                    rc = audit.main()
            return rc, out_buf.getvalue(), err_buf.getvalue()

    def test_next_nonempty_finds_index_or_none(self) -> None:
        self.assertEqual(audit.next_nonempty(["", "  ", "hi"], 0), 2)
        self.assertIsNone(audit.next_nonempty(["", "   "], 0))

    def test_valid_subarticle_with_optional_neighbors_passes(self) -> None:
        text = (
            "#### Article I-A: Sample Right\n\n"
            "<details>\n"
            f"{NEIGHBORS_SUMMARY}\n"
            "- Prev / Next\n"
            "</details>\n\n"
            "<details>\n"
            f"{TRACE_SUMMARY}\n"
            "- Upstream: Principles: P1.\n"
            "</details>\n"
        )
        rc, out, err = self._run_on_text(text)
        self.assertEqual(rc, 0, err)
        self.assertIn("PASS", out)

    def test_flags_missing_trace_block(self) -> None:
        text = "#### Article I-B: Missing Trace\n\nPlain body paragraph.\n"
        rc, _, err = self._run_on_text(text)
        self.assertEqual(rc, 1)
        self.assertIn("must carry a local Trace/details block", err)

    def test_flags_wrong_summary_unterminated_missing_principles_and_legacy_defs(self) -> None:
        wrong_sum = (
            "#### Article I-C: Wrong Summary\n"
            "<details>\n"
            "<summary>Other</summary>\n"
            "</details>\n"
        )
        rc, _, err = self._run_on_text(wrong_sum)
        self.assertEqual(rc, 1)
        self.assertIn("standard Trace summary label", err)

        unterminated = f"#### Article I-D: Unterminated\n<details>\n{TRACE_SUMMARY}\n- Principles: P1.\n"
        rc2, _, err2 = self._run_on_text(unterminated)
        self.assertEqual(rc2, 1)
        self.assertIn("unterminated Trace/details block", err2)

        missing_p_and_legacy = (
            "#### Article I-E: Legacy Defs\n"
            "<details>\n"
            f"{TRACE_SUMMARY}\n"
            "- Definitions: Wellbeing.\n"
            "</details>\n"
        )
        rc3, _, err3 = self._run_on_text(missing_p_and_legacy)
        self.assertEqual(rc3, 1)
        self.assertIn("must include a '- Principles:'", err3)
        self.assertIn("legacy '- Definitions:' line found inside Trace", err3)


if __name__ == "__main__":
    unittest.main()
