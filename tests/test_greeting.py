"""Tests for the greeting example. Each test names the requirement it proves in SPEC.md."""

import unittest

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
