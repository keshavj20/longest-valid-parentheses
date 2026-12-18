import unittest

from solution import longest_valid_parentheses


class LongestValidParenthesesTests(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(longest_valid_parentheses("(()"), 2)
        self.assertEqual(longest_valid_parentheses(")()())"), 4)
        self.assertEqual(longest_valid_parentheses(""), 0)

    def test_nested_and_adjacent_substrings(self):
        self.assertEqual(longest_valid_parentheses("()(())"), 6)
        self.assertEqual(longest_valid_parentheses("()(()"), 2)

    def test_unmatched_parentheses_split_valid_runs(self):
        self.assertEqual(longest_valid_parentheses("(()))())("), 4)

    def test_long_input(self):
        self.assertEqual(longest_valid_parentheses("(" * 15_000 + ")" * 15_000), 30_000)


if __name__ == "__main__":
    unittest.main()
