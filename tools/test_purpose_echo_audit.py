#!/usr/bin/env python3
"""Tests for PURPOSE-ECHO-01 (a Purpose line repeating the plain-terms line above it)."""

from __future__ import annotations

import unittest

from purpose_echo_audit import scan_text


def lines(text: str) -> list[int]:
    return [f.line for f in scan_text("core_04.020_rights_part_d.md", text)]


class PurposeEchoTests(unittest.TestCase):
    def test_purpose_listing_the_same_topics_fails(self):
        text = ("### 1. Purpose, Role, and Scope\n\n"
                "*In plain terms: Part D covers trustworthy systems, security and force limits, information "
                "integrity, verification, lifecycle discipline, and sandboxed innovation.*\n\n"
                "**Purpose:** Part D carries the trustworthy-systems, security, information-integrity, "
                "verification, lifecycle, and sandboxed-innovation floors.\n")
        self.assertEqual(lines(text), [5])

    def test_purpose_saying_what_it_is_for_passes(self):
        text = ("*In plain terms: the systems sentients depend on must work as promised and be open to "
                "independent checking, and force has firm limits.*\n\n"
                "**Purpose:** Part D states the Rights Floors that keep systems, force, and information "
                "trustworthy, from a system's design and checking to its retirement.\n")
        self.assertEqual(lines(text), [])

    def test_short_lead_in_and_distant_plain_terms_are_not_checked(self):
        text = ("*In plain terms: Chapter Eight explains what happens after the outcome of a review.*\n\n"
                "**Purpose:** Chapter Eight states what happens after the outcome:\n\n"
                "*In plain terms: forums decide cases on the record and publish their reasons.*\n"
                "a\nb\nc\nd\ne\nf\n"
                "**Purpose:** forums decide cases on the record and publish their reasons for everyone to read.\n")
        self.assertEqual(lines(text), [])


if __name__ == "__main__":
    unittest.main()
