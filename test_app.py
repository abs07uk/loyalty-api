import unittest
from app import points_for


class PointsTest(unittest.TestCase):
    def test_one_point_per_pound(self):
        self.assertEqual(points_for(1250), 12)

    def test_negative_spend_gives_no_points(self):
        self.assertEqual(points_for(-500), 0)


if __name__ == "__main__":
    unittest.main()
