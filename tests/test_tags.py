import unittest
from tags import normalize_tag


class TagTests(unittest.TestCase):
    def test_uppercase(self):
        self.assertEqual(normalize_tag("PYTHON"), "python")

    def test_ready_tag(self):
        self.assertEqual(normalize_tag("git"), "git")

    def test_strips_outer_whitespace(self):
        self.assertEqual(normalize_tag(" \t\u2800Python  Tools\u2800\n "), "python  tools")

    def test_raises_for_whitespace_only(self):
        with self.assertRaises(ValueError):
            normalize_tag("\u2800")
