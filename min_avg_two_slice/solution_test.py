import unittest

from min_avg_two_slice.solution import solution


class MyTestCase(unittest.TestCase):
    def test_something(self):
        A = [4, 2, 2, 5, 1, 5, 8]
        self.assertEqual(solution(A), 1)


if __name__ == '__main__':
    unittest.main()
