import unittest

from extensions import are_nested_lists_equal
from set_matrix_zeroes.solution import solution


class MyTestCase(unittest.TestCase):
    def test_something(self):
        self.assertTrue(are_nested_lists_equal([[1, 0, 1], [0, 0, 0], [1, 0, 1]],
                                               solution([[1, 1, 1], [1, 0, 1], [1, 1, 1]])))
        self.assertTrue(are_nested_lists_equal([[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]],
                                               solution([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]])))

        if __name__ == '__main__':
            unittest.main()
