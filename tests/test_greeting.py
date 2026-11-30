"""Tests for the greeting example. Each test names the requirement it proves in SPEC.md."""

import io
import unittest

from src.__main__ import main
from src.greeting import greet


class GreetingTests(unittest.TestCase):
    def test_greets_by_name(self):  # EX-1
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_trims_surrounding_whitespace(self):  # EX-1
        self.assertEqual(greet("  Ada "), "Hello, Ada!")

    def test_blank_name_is_refused(self):  # EX-2
        for blank in ("", "   "):
            with self.subTest(name=blank), self.assertRaises(ValueError):
                greet(blank)


class CommandLineTests(unittest.TestCase):
    def run_main(self, argv):
        out, err = io.StringIO(), io.StringIO()
        return main(argv, out, err), out.getvalue(), err.getvalue()

    def test_prints_greeting_and_exits_zero(self):  # EX-3
        self.assertEqual(self.run_main(["Ada"]), (0, "Hello, Ada!\n", ""))

    def test_missing_or_blank_name_is_a_one_line_error(self):  # EX-3
        for argv in ([], ["  "]):
            with self.subTest(argv=argv):
                status, out, err = self.run_main(argv)
                self.assertEqual(status, 2)
                self.assertEqual(out, "")
                self.assertEqual(err.count("\n"), 1)
                self.assertNotIn("Traceback", err)
