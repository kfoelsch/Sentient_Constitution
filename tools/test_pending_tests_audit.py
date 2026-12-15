#!/usr/bin/env python3
"""Tests for PENDING-TESTS-01 (forms waiting for testing)."""

from __future__ import annotations

import unittest

from pending_tests_audit import check

FILE = "corpus_institutions/ci_99.205_example.md"
MARKED = (
    "> **Testing status:** waiting for testing.\n\n"
    "## CI-99.205 §1: First Form\n\ntext\n\n"
    "## CI-99.205 §2: Second Form\n\ntext\n"
)


def ledger(*forms: tuple[str, str, str]) -> dict:
    return {"files": [{"file": FILE, "forms": [
        {"section": s, "name": n, "status": st} for s, n, st in forms
    ]}]}


BOTH = (("CI-99.205 §1", "First Form", "pending"), ("CI-99.205 §2", "Second Form", "pending"))


class PendingTestsTests(unittest.TestCase):
    def test_lists_each_pending_form(self) -> None:
        problems, pending = check(ledger(*BOTH), {FILE: MARKED})
        self.assertEqual(problems, [])
        self.assertEqual(len(pending), 2)
        self.assertIn("CI-99.205 §1 (First Form)", pending[0])

    def test_tested_form_is_not_pending(self) -> None:
        problems, pending = check(
            ledger(("CI-99.205 §1", "First Form", "tested"), BOTH[1]), {FILE: MARKED})
        self.assertEqual(problems, [])
        self.assertEqual(len(pending), 1)

    def test_unlisted_section_fails(self) -> None:
        problems, _ = check(ledger(BOTH[0]), {FILE: MARKED})
        self.assertTrue(any("§2" in p and "not in the ledger" in p for p in problems))

    def test_missing_section_and_wrong_name_fail(self) -> None:
        problems, _ = check(ledger(BOTH[0], ("CI-99.205 §2", "Other", "pending"),
                                   ("CI-99.205 §3", "Third", "pending")), {FILE: MARKED})
        self.assertTrue(any("named 'Other'" in p for p in problems))
        self.assertTrue(any("§3 is in the ledger but not a section" in p for p in problems))

    def test_marker_and_ledger_must_agree(self) -> None:
        problems, _ = check(ledger(*BOTH), {FILE: MARKED.replace("waiting for testing", "tested")})
        self.assertTrue(any("has no 'Testing status" in p for p in problems))
        problems, _ = check({"files": []}, {FILE: MARKED})
        self.assertTrue(any("not in the ledger" in p for p in problems))

    def test_all_tested_asks_for_removal(self) -> None:
        problems, _ = check(ledger(*((s, n, "tested") for s, n, _ in BOTH)), {FILE: MARKED})
        self.assertTrue(any("remove the file entry" in p for p in problems))

    def test_bad_status_fails(self) -> None:
        problems, _ = check(ledger(("CI-99.205 §1", "First Form", "done"), BOTH[1]), {FILE: MARKED})
        self.assertTrue(any("status must be one of" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
