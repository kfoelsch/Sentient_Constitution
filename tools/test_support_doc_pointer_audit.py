#!/usr/bin/env python3
"""Unit tests for SUPPORT-DOC-POINTER-01 (tools/support_doc_pointer_audit.py)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import support_doc_pointer_audit as audit


class SupportDocPointerAuditTests(unittest.TestCase):
    def _audit_repo(self, files: dict[str, str]) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel, content in files.items():
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(content, encoding="utf-8")
            return audit.audit(root)

    def test_flags_unclassified_doc_architecture_reference(self) -> None:
        errors = self._audit_repo(
            {
                "subcore_08.010_sample.md": (
                    "# Sample\n\n"
                    "See [doc_architecture.md](doc_architecture.md) for the rule.\n"
                )
            }
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("SUPPORT-DOC-POINTER-01", errors[0])
        self.assertIn("doc_architecture", errors[0])

    def test_flags_readme_section_deep_link(self) -> None:
        errors = self._audit_repo(
            {
                "z_corpus_institutions/ci_04.205_sample.md": (
                    "# Sample\n\n"
                    "See [the chain](../README.md#reading-order) for details.\n"
                )
            }
        )
        self.assertEqual(len(errors), 1)
        self.assertIn("README section", errors[0])

    def test_allows_non_binding_classification_footer_and_bare_readme(self) -> None:
        errors = self._audit_repo(
            {
                "subcore_08.010_sample.md": (
                    "# Sample\n\n"
                    "The [non-binding support index](doc_architecture/generated/topic_router_reader_index.md) helps readers.\n"
                    "See [README.md](README.md) for the reading order.\n\n"
                    "**Next file:** [doc_architecture.md](doc_architecture.md)\n"
                )
            }
        )
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main()
