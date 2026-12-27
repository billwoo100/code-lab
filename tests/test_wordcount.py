import os
import sys
import unittest

sys.path.insert(
    0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src"))
)

from wordcount import count_words


class CountWordsTest(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)

    def test_single_word(self):
        self.assertEqual(count_words("hello"), 1)

    def test_sentence(self):
        self.assertEqual(count_words("the quick brown fox"), 4)

    def test_whitespace_only(self):
        self.assertEqual(count_words("   \n\t  "), 0)

    def test_extra_whitespace(self):
        self.assertEqual(count_words("  hello   world  "), 2)


if __name__ == "__main__":
    unittest.main()
