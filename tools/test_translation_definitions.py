import unittest
from pathlib import Path
from unittest.mock import patch

from translation_definitions import migrated_inventory


class MigratedInventoryTests(unittest.TestCase):
    def test_unmapped_ids_are_reported_without_becoming_mapped(self):
        path = Path("translations/es/definitions/example.md")
        entries = [("Def.P1", "body", 4), ("Def.O9", "old body", 12)]
        with patch("translation_definitions.entries", return_value=entries):
            mapped, unmapped = migrated_inventory([path], {"Def.P1"})
        self.assertEqual(mapped["Def.P1", "es"], [f"{path}:4"])
        self.assertEqual(unmapped["Def.O9"], [f"{path}:12"])
        self.assertNotIn(("Def.O9", "es"), mapped)


class EnglishSourcePathTests(unittest.TestCase):
    def test_locale_definitions_map_to_the_english_folder(self):
        import translation_audit

        name = next((translation_audit.ROOT / translation_audit.DEFINITIONS_DIR).glob("*standing.md")).name
        source = translation_audit.english_source_path(Path("definitions") / name)
        self.assertEqual(source.parent.name, translation_audit.DEFINITIONS_DIR)
        self.assertTrue(source.is_file())


if __name__ == "__main__":
    unittest.main()
