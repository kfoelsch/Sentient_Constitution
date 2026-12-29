#!/usr/bin/env python3
"""Unit tests for REF-FAMILY (tools/adopted_implementation_cite_audit.py)."""

from __future__ import annotations

import unittest

from rewrite_adopted_implementation_cites import WRAPPER_BOLD_RE, WRAPPER_LINK_RE, family_token


class AdoptedImplementationCiteAuditTests(unittest.TestCase):
    def test_wrapper_bold_regex_matches_wrapper_family_cites(self) -> None:
        text = "See `corpus_institutions.md` **CI-4.205** for local duties."
        matches = list(WRAPPER_BOLD_RE.finditer(text))
        self.assertEqual(len(matches), 1)
        self.assertEqual(family_token(matches[0].group(2)), "CI-4.205")

    def test_wrapper_link_regex_matches_wrapper_links(self) -> None:
        text = "See [CI-4.205](corpus_institutions.md#ci-4205) for local duties."
        matches = list(WRAPPER_LINK_RE.finditer(text))
        self.assertEqual(len(matches), 1)
        self.assertEqual(family_token(matches[0].group(1)), "CI-4.205")

    def test_subfile_link_is_not_flagged_as_wrapper_link(self) -> None:
        text = "See [CI-4.205](z_corpus_institutions/ci_04.205_transparency_participation_accessible_pathways.md)."
        self.assertEqual(list(WRAPPER_LINK_RE.finditer(text)), [])
        self.assertEqual(list(WRAPPER_BOLD_RE.finditer(text)), [])


if __name__ == "__main__":
    unittest.main()
