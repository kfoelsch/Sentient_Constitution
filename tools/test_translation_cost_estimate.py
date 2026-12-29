import pathlib
import sys
import unittest
from unittest.mock import patch

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.translation_cost_estimate import compare, normalize


class TranslationCostEstimateTests(unittest.TestCase):
    def test_normalize_ignores_link_targets_and_heading_numbers(self):
        self.assertEqual(normalize("## 3.2 Heading\n[Text](old.md) <a>"),
                         normalize("## 4.1 Heading\n[Text](new.md)"))

    @patch("tools.translation_cost_estimate.blob")
    def test_compare_counts_changed_current_lines(self, blob):
        blob.side_effect = ["same\nold", "same\nnew"]
        result = compare("new.md", "oldrev", "old.md", "newrev")
        self.assertEqual(result["normalized_chars"], 7)
        self.assertEqual(result["changed_normalized_chars"], 3)
        self.assertEqual(result["changed_pct"], 43)
        self.assertEqual(result["baseline_path"], "old.md")

    @patch("tools.translation_cost_estimate.blob")
    def test_empty_current(self, blob):
        blob.side_effect = ["old", ""]
        self.assertEqual(compare("new.md", "oldrev", "old.md", "newrev")["changed_pct"], 0)


if __name__ == "__main__":
    unittest.main()
