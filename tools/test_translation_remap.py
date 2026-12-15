import unittest

from translation_remap import match_sections, sections


class RemapTests(unittest.TestCase):
    def test_renumbered_heading_maps_as_changed(self):
        old = sections("old.md", '<a id="old"></a>\n### 2. Proof\nEvidence.\n')
        new = sections("new.md", '<a id="new"></a>\n### 3. Proof\nEvidence.\n')
        row = match_sections(old, new)[0]
        self.assertEqual((row["method"], row["status"]), ("title", "changed"))
        self.assertEqual(row["targets"][0]["file"], "new.md")

    def test_duplicate_targets_require_review(self):
        old = sections("old.md", "### Proof\nEvidence.\n")
        new = sections("a.md", "### Proof\nEvidence.\n") + sections("b.md", "### Proof\nEvidence.\n")
        self.assertEqual(match_sections(old, new)[0]["status"], "ambiguous")

    def test_fences_do_not_create_sections(self):
        fence = chr(96) * 3
        result = sections("a.md", f"# Title\n\n{fence}md\n### Example\n{fence}\n")
        self.assertEqual([item.title for item in result], ["Title"])

    def test_unchanged_and_unmapped(self):
        old = sections("a.md", "# Title\nText\n## Other\nMore\n")
        new = sections("a.md", "# Title\nText\n")
        self.assertEqual([row["status"] for row in match_sections(old, new)], ["unchanged", "unmapped"])
        self.assertEqual(match_sections(new, new)[0]["status"], "unchanged")


if __name__ == "__main__":
    unittest.main()
