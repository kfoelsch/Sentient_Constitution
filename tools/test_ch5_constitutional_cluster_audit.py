#!/usr/bin/env python3
"""Unit tests for tools/ch5_constitutional_cluster_audit.py."""

from __future__ import annotations

import contextlib
import io
import pathlib
import sys
import tempfile
import unittest
from unittest import mock

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import ch5_constitutional_cluster_audit as audit  # noqa: E402


def _build_valid_repo(root: pathlib.Path) -> None:
    index_path = root / audit.CH5_INDEX
    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text(
        f'<a id="{audit.COMPASS_ANCHOR}"></a>\n\n'
        "**Apex files.** Table.\n\n"
        "**Topic files.** Table.\n",
        encoding="utf-8",
    )
    for band_file in audit.CH5_BANDS:
        p = root / band_file
        p.parent.mkdir(parents=True, exist_ok=True)
        expected = sorted(audit.BAND_CLUSTER_RANGES[band_file])
        chunks = [f"# {p.name}\n"]
        for cid in expected:
            chunks.append(
                f"### {cid} Sample Cluster\n"
                "<details>\n"
                '<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>\n'
                "- Constitutional frame: Sample frame.\n"
                "</details>\n"
            )
        p.write_text("\n".join(chunks), encoding="utf-8")


class Ch5ConstitutionalClusterAuditTest(unittest.TestCase):
    def _run_main(self, root: pathlib.Path) -> tuple[int, str]:
        buf = io.StringIO()
        with mock.patch.object(sys, "argv", ["ch5_constitutional_cluster_audit.py", "--root", str(root)]):
            with contextlib.redirect_stdout(buf):
                rc = audit.main()
        return rc, buf.getvalue()

    def test_valid_minimal_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            _build_valid_repo(root)
            rc, out = self._run_main(root)
            self.assertEqual(rc, 0, out)
            self.assertIn("PASS", out)

    def test_flags_missing_compass_and_tables_in_index(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            _build_valid_repo(root)
            (root / audit.CH5_INDEX).write_text("# Empty index\n", encoding="utf-8")
            rc, out = self._run_main(root)
            self.assertEqual(rc, 1)
            self.assertIn("missing compass anchor", out)
            self.assertIn("missing apex files table", out)
            self.assertIn("missing topic files table", out)

    def test_flags_missing_trace_and_missing_constitutional_frame(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            _build_valid_repo(root)
            # Pick a band file with a cluster ID (Def.O1 in transparency_and_audit.md)
            target = next(
                band for band, cids in audit.BAND_CLUSTER_RANGES.items() if "Def.O1" in cids
            )
            (root / target).write_text(
                "### Def.O1 Transparency Cluster\n"
                "<details>\n"
                '<summary><strong><span style="color: #2563eb;">Trace</span></strong></summary>\n'
                "- Upstream: Principles.\n"
                "</details>\n",
                encoding="utf-8",
            )
            rc, out = self._run_main(root)
            self.assertEqual(rc, 1)
            self.assertIn("Def.O1 Trace missing Constitutional frame", out)

            (root / target).write_text("### Def.O1 Transparency Cluster\nNo trace.\n", encoding="utf-8")
            rc2, out2 = self._run_main(root)
            self.assertEqual(rc2, 1)
            self.assertIn("Def.O1 missing Trace block", out2)

    def test_flags_cluster_id_mismatch(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            _build_valid_repo(root)
            target = next(
                band for band, cids in audit.BAND_CLUSTER_RANGES.items() if "Def.O1" in cids
            )
            (root / target).write_text("# Empty band\n", encoding="utf-8")
            rc, out = self._run_main(root)
            self.assertEqual(rc, 1)
            self.assertIn("cluster ID mismatch", out)
            self.assertIn("Missing Def. clusters: ['Def.O1']", out)


if __name__ == "__main__":
    unittest.main()
