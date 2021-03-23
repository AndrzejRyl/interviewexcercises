import unittest

from extensions import are_nested_lists_equal
from three_sum.solution import solution


class MyTestCase(unittest.TestCase):
    def test_something(self):
        self.assertTrue(are_nested_lists_equal([[-2, 0, 2], [-2, 1, 1]], solution([-2, 0, 1, 1, 2])))
        self.assertTrue(are_nested_lists_equal([[-1, -1, 2], [-1, 0, 1]], solution([-1, 0, 1, 2, -1, -4])))
        self.assertTrue(are_nested_lists_equal([], solution([])))
        self.assertTrue(are_nested_lists_equal([], solution([0])))


if __name__ == '__main__':
    unittest.main()
