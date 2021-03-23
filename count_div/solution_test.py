import unittest

from count_div.solution import solution


class MyTestCase(unittest.TestCase):
    def test_something(self):
        self.assertEqual(solution(6, 11, 2), 3, "1")
        self.assertEqual(solution(6, 12, 2), 4, "2")
        self.assertEqual(solution(5, 15, 5), 3, "3")
        self.assertEqual(solution(5, 16, 5), 3, "4")
        self.assertEqual(solution(1, 1, 1), 1)
        self.assertEqual(solution(0, 1, 1), 2)
        self.assertEqual(solution(11, 345, 17), 20)


if __name__ == '__main__':
    unittest.main()
