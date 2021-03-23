import unittest

from longest_substring.solution import solution


class MyTestCase(unittest.TestCase):
    def test_something(self):
        self.assertEqual(0, solution(""))
        self.assertEqual(3, solution("pwwkew"))
        self.assertEqual(1, solution("bbbbb"))
        self.assertEqual(3, solution("abcabcbb"))


if __name__ == '__main__':
    unittest.main()
