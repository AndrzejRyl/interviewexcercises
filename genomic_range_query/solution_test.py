import unittest

from genomic_range_query.solution import solution


class MyTestCase(unittest.TestCase):
    def test_something(self):
        self.assertEqual(solution("CAGCCTA", [2, 5, 0], [4, 5, 6]), [2, 4, 1], "1")


if __name__ == '__main__':
    unittest.main()
