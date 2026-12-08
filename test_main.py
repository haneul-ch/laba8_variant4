import unittest
from main import count_vowels


class TestCountVowels(unittest.TestCase):

    def test_lowercase(self):
        self.assertEqual(count_vowels("hello"), 2)
        self.assertEqual(count_vowels("world"), 1)

    def test_uppercase(self):
        self.assertEqual(count_vowels("AEIOU"), 5)
        self.assertEqual(count_vowels("PYTHON"), 1)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("HeLLo WoRLd"), 3)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("bcdfg"), 0)
        self.assertEqual(count_vowels("12345!"), 0)

    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_with_spaces_and_symbols(self):
        self.assertEqual(count_vowels("a e i o u"), 5)
        self.assertEqual(count_vowels("Hello, World! 123"), 3)


if __name__ == "__main__":
    unittest.main()