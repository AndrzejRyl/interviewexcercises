import unittest

from passing_cars.solution import solution


class MyTestCase(unittest.TestCase):
    def test_solution(self):
        A = [0, 1, 0, 1, 1]
        self.assertEqual(solution(A), 5)


if __name__ == '__main__':
    unittest.main()
