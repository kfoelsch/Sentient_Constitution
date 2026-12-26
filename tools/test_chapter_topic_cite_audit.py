#!/usr/bin/env python3
"""Tests for CHAPTER-TOPIC-01 (chapter cited by a stale number for its topic)."""

from __future__ import annotations

import unittest

from chapter_topic_cite_audit import scan_text


def lines(text: str, rel: str = "core_04.020_rights_part_d.md") -> list[int]:
    return [f.line for f in scan_text(rel, text)]


class ChapterTopicTests(unittest.TestCase):
    def test_misconduct_under_chapter_twenty_fails(self):
        text = ("Intro.\n- may be alleged as **anti-constitutional misconduct** under **Chapter Nineteen**.\n"
                "- any Chapter Nineteen designation status;\n- the ACMD in chapter nineteen.\n")
        self.assertEqual(lines(text), [2, 3, 4])

    def test_special_enforcement_and_other_numbers_pass(self):
        text = ("- governance legitimacy under [Chapter Nineteen](core_19.000_governance.md#x) after a misconduct finding.\n"
                "- misconduct designation under Chapter Fourteen.\n"
                "- non-regression under Chapter Twenty-One covers a weakened protection.\n"
                "- Chapter Nineteen sets governance legitimacy.\n")
        self.assertEqual(lines(text), [])

    def test_old_standing_and_forum_numbers_fail(self):
        text = ("- the Standing Record under Chapter Fourteen.\n"
                "- standing effects under Chapter Fifteen.\n"
                "- the primary stake under Chapter Twenty-One section 4.\n"
                "- forum tiers under Chapter Twenty-Two.\n")
        self.assertEqual(lines(text), [1, 2, 3, 4])

    def test_legitimate_uses_of_those_numbers_pass(self):
        text = ("- Chapter Fourteen findings may not rest on a Standing Record alone.\n"
                "- Until 2026-11-21 the Standing Record tables were in Chapter Fourteen.\n"
                "- standing effects never decide a forum under Chapter Fifteen.\n"
                "- Chapter Twenty-Two amendment ratification needs a forum ruling first.\n")
        self.assertEqual(lines(text), [])

    def test_owner_file_is_not_read(self):
        self.assertEqual(lines("Chapter Nineteen: designation of steps.\n", "core_19.000_governance.md"), [])


if __name__ == "__main__":
    unittest.main()
