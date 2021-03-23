import unittest

from extensions import are_nested_lists_equal
from ship_cargo.solution import solution


class MyTestCase(unittest.TestCase):
    def test_something(self):
        self.assertTrue(are_nested_lists_equal([[2, 8], [3, 7], [10], [9, 1], [6, 4], [8, 2], [4]],
                                               solution([9, 2, 6, 4, 3, 1, 10, 8, 8, 4, 7, 2])))


if __name__ == '__main__':
    unittest.main()
