#!/usr/bin/env python3
"""Unit tests for tools/archive_logs.py."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import archive_logs as arch  # noqa: E402


class ArchiveLogsTest(unittest.TestCase):
    def test_words_to_int_and_relink(self) -> None:
        self.assertEqual(arch.words_to_int("First"), 1)
        self.assertEqual(arch.words_to_int("One thousand five hundred and seventy-second"), 1572)
        self.assertEqual(arch.words_to_int("Three thousand and thirty-eighth"), 3038)
        self.assertIsNone(arch.words_to_int("not a number"))

        text = "See [A](core_01.md), [B](../already.md), [C](#frag), [D](https://example.org)."
        relinked = arch.relink(text)
        self.assertIn("[A](../core_01.md)", relinked)
        self.assertIn("[B](../already.md)", relinked)
        self.assertIn("[C](#frag)", relinked)
        self.assertIn("[D](https://example.org)", relinked)

    def test_archive_moves_and_archive_todo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "archive").mkdir()
            (root / arch.DOC).write_text(
                "# Doc\n\n"
                "**First move (Init, 2026-12-29).** See [README](README.md).\n\n"
                "**Second move (Next, 2026-12-29).** Kept.\n\n"
                f"{arch.NEXT_FILE}\n",
                encoding="utf-8",
            )
            msg = arch.archive_moves(root, keep=1, date="2026-12-29", write=True)
            self.assertIsNotNone(msg)
            arch_file = root / "archive" / "DOC_ARCHITECTURE_MOVES_1-1_ARCHIVED_2026-12-29.md"
            self.assertTrue(arch_file.is_file())
            self.assertIn("[README](../README.md)", arch_file.read_text(encoding="utf-8"))
            updated_doc = (root / arch.DOC).read_text(encoding="utf-8")
            self.assertIn("**Historical moves 1–1:**", updated_doc)
            self.assertIn("**Second move", updated_doc)
            self.assertNotIn("**First move", updated_doc)

            (root / arch.TODO).write_text(
                "# TODO\n\n"
                "- [x] Done item\n"
                "  - Detail with [link](README.md)\n"
                "- [ ] Open item\n\n"
                "## Archives\n\n",
                encoding="utf-8",
            )
            todo_msg = arch.archive_todo(root, date="2026-12-29", write=True)
            self.assertEqual(todo_msg, "TODO: archived 1 checked item(s) to archive/TODO_RESOLVED_2026-12-29.md")
            resolved = (root / "archive" / "TODO_RESOLVED_2026-12-29.md").read_text(encoding="utf-8")
            self.assertIn("[link](../README.md)", resolved)
            remaining = (root / arch.TODO).read_text(encoding="utf-8")
            self.assertIn("- [ ] Open item", remaining)
            self.assertNotIn("- [x] Done item", remaining)
            self.assertIn("archive/TODO_RESOLVED_2026-12-29.md", remaining)

    def test_restored_same_day_copy_is_dropped_only_when_fully_held(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "archive").mkdir()
            name = "DOC_ARCHITECTURE_MOVES_{}_ARCHIVED_2026-12-29.md".format
            head = "# Archived doc_architecture move history: moves {}\n\n".format
            old, prev, other = (root / "archive" / name(r) for r in ("1-1", "1-2", "1-0"))
            old.write_text(head("1–1") + "**First move (A).** a\n", encoding="utf-8")
            prev.write_text(head("1–2") + "**First move (A).** a\n\n**Second move (B).** b\n", encoding="utf-8")
            other.write_text(head("1–0") + "Text found nowhere else\n", encoding="utf-8")
            (root / arch.DOC).write_text(
                f"# Doc\n\n**Third move (C).** c\n\n**Fourth move (D).** d\n\n{arch.NEXT_FILE}\n", encoding="utf-8")
            arch.archive_moves(root, keep=1, date="2026-12-29", write=True)
            left = {p.name for p in (root / "archive").iterdir()}
            self.assertEqual(left, {name("1-3"), name("1-0")})


if __name__ == "__main__":
    unittest.main()
