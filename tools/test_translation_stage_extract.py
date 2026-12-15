import unittest

from translation_stage_extract import DEFAULT, LOCALES, SOURCES, extract


class StageExtractTests(unittest.TestCase):
    def test_all_supported_drafts(self):
        for locale in sorted(LOCALES):
            for source in SOURCES:
                with self.subTest(locale=locale, source=source):
                    path = DEFAULT / f"{locale}__{source}"
                    actual, body = extract(path)
                    self.assertEqual(actual, source)
                    self.assertIn("Extracted staging only", body)
                    self.assertNotIn("Raw material:", body)
                    self.assertNotIn("Carried-forward", body)

    def test_unsupported_home_refused(self):
        with self.assertRaises(ValueError):
            extract(DEFAULT / "id__core_03.000_definitions_home.md")


if __name__ == "__main__":
    unittest.main()
