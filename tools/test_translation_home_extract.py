import subprocess
import unittest

import translation_home_extract as home


class HomeExtractionTests(unittest.TestCase):
    def test_all_six_preserve_canonical_examples(self):
        source = subprocess.check_output(
            ["git", "show", f"{home.BASE}:{home.SOURCE}"], cwd=home.ROOT
        )
        for locale in sorted(home.LOCALES):
            with self.subTest(locale=locale):
                body = home.extract(home.INPUT / f"{locale}__{home.SOURCE}", source)
                examples = home.EXAMPLE.findall(body)
                self.assertEqual(len(examples), 2)
                self.assertTrue(all(example in source.decode() for example in examples))
                self.assertFalse(home.re.search(r"^# ", body, home.re.M))
                self.assertEqual(len(home.MARKER.findall(body)), 7)

    def test_wrong_source_pin_rejected(self):
        path = home.INPUT / f"id__{home.SOURCE}"
        with self.assertRaises(ValueError):
            home.extract(path, b"wrong source")


if __name__ == "__main__":
    unittest.main()
