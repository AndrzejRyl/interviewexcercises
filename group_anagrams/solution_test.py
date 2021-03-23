import unittest

from extensions import are_nested_lists_equal
from group_anagrams.solution import solution


class MyTestCase(unittest.TestCase):
    def test_something(self):
        self.assertTrue(are_nested_lists_equal([["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
                                               solution(["eat", "tea", "tan", "ate", "nat", "bat"])))

        self.assertTrue(are_nested_lists_equal([[""]], solution([""])))

        self.assertTrue(are_nested_lists_equal([["a"]], solution(["a"])))


if __name__ == '__main__':
    unittest.main()
