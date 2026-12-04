import unittest

from slugify import slugify


class SlugifyTests(unittest.TestCase):
    def test_lowercases_and_joins_words(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_collapses_punctuation_and_spaces(self):
        self.assertEqual(slugify("  API   v2.0!! "), "api-v2-0")

    def test_empty_input_stays_empty(self):
        self.assertEqual(slugify("  !!!  "), "")

    def test_spells_ampersand_as_and(self):
        self.assertEqual(slugify("Rock & Roll"), "rock-and-roll")


if __name__ == "__main__":
    unittest.main()
