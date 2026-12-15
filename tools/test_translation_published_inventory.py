import hashlib
from pathlib import Path
import tempfile
import unittest

from translation_published_inventory import inventory
from translation_remap import sections


class PublishedInventoryTests(unittest.TestCase):
    def test_source_and_translation_pins_are_independent(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / "translations/ar/example.md"
            path.parent.mkdir(parents=True)
            path.write_text("new translation")
            source = b"### 1. Proof\nEvidence.\n"
            sha = hashlib.sha256(source).hexdigest()
            record = dict(locale="ar", translation_file="translations/ar/example.md",
                          translation_sha256="old", source_file="core_01.md",
                          source_revision="revision", source_sha256=sha)
            current = sections("new.md", source.decode())
            resolver = lambda *_: ("old.md", source, "recovered-by-hash")
            row = inventory([record], current, root, resolver)[0]
            self.assertEqual(row["translation_pin"], "changed")
            self.assertEqual(row["source_resolution"], "recovered-by-hash")
            self.assertEqual(row["targets"], ["new.md"])

    def test_rejects_wrong_source_hash_and_external_paths(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            path = root / "translations/ar/example.md"
            path.parent.mkdir(parents=True)
            path.write_text("text")
            record = dict(translation_file="translations/ar/example.md",
                          source_file="core_01.md", source_revision="revision",
                          source_sha256="wrong")
            resolver = lambda *_: ("old.md", b"source", "recorded")
            row = inventory([record], [], root, resolver)[0]
            self.assertEqual(row["status"], "source-pin-mismatch")
            record["translation_file"] = "../outside.md"
            row = inventory([record], [], root, resolver)[0]
            self.assertEqual(row["status"], "missing-or-invalid-translation")


if __name__ == "__main__":
    unittest.main()
