#!/usr/bin/env python3
"""Unit tests for tools/architecture/load_config.py."""

from __future__ import annotations

import pathlib
import sys
import unittest

TOOLS_DIR = pathlib.Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

from architecture import load_config  # noqa: E402


class LoadConfigTest(unittest.TestCase):
    def test_loaders_return_valid_structures(self) -> None:
        self.assertTrue(load_config.config_dir().is_dir())
        dac = load_config.ch1_dac_order_expected()
        self.assertIsInstance(dac, dict)
        self.assertGreater(len(dac), 0)
        self.assertEqual(dac, load_config.ch1_dec_order_expected())

        rules = load_config.rule_registry()
        self.assertIsInstance(rules, list)
        self.assertGreater(len(rules), 0)

        guardrails = load_config.lexical_guardrails()
        self.assertIsInstance(guardrails, dict)
        self.assertGreater(len(guardrails), 0)


if __name__ == "__main__":
    unittest.main()
