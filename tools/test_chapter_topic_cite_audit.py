#!/usr/bin/env python3
"""Tests for CHAPTER-TOPIC-01 (chapter cited by a stale number for its topic)."""

from __future__ import annotations

import unittest

from chapter_topic_cite_audit import scan_text


def lines(text: str, rel: str = "core_04.020_rights_part_d.md") -> list[int]:
    return [f.line for f in scan_text(rel, text)]


class ChapterTopicTests(unittest.TestCase):
    def test_misconduct_under_chapter_twenty_fails(self):
        text = ("Intro.\n- may be alleged as **anti-constitutional misconduct** under **Chapter Twenty**.\n"
                "- any Chapter Twenty designation status;\n- the ACMD in chapter twenty.\n")
        self.assertEqual(lines(text), [2, 3, 4])

    def test_special_enforcement_and_other_numbers_pass(self):
        text = ("- freezing money under [Chapter Twenty](core_20.000_special_enforcement.md#x) after a misconduct finding.\n"
                "- misconduct designation under Chapter Fourteen.\n"
                "- non-regression under Chapter Twenty-Two covers a weakened protection.\n"
                "- Chapter Twenty sets the force ladder.\n")
        self.assertEqual(lines(text), [])

    def test_old_standing_and_forum_numbers_fail(self):
        text = ("- the Standing Record under Chapter Fourteen.\n"
                "- standing effects under Chapter Sixteen.\n"
                "- the primary stake under Chapter Twenty-Two section 4.\n"
                "- forum tiers under Chapter Twenty-Three.\n")
        self.assertEqual(lines(text), [1, 2, 3, 4])

    def test_legitimate_uses_of_those_numbers_pass(self):
        text = ("- Chapter Fourteen findings may not rest on a Standing Record alone.\n"
                "- Until 2026-11-21 the Standing Record tables were in Chapter Fourteen.\n"
                "- standing effects never decide a forum under Chapter Sixteen.\n"
                "- Chapter Twenty-Three amendment ratification needs a forum ruling first.\n")
        self.assertEqual(lines(text), [])

    def test_owner_file_is_not_read(self):
        self.assertEqual(lines("Chapter Twenty: designation of steps.\n", "core_20.000_special_enforcement.md"), [])


if __name__ == "__main__":
    unittest.main()
