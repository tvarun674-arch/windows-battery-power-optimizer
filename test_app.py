import unittest
from power import estimate


class Power(unittest.TestCase):
    def test_rate(self):
        self.assertEqual(estimate([(0,90,0),(300,89,0),(600,88,0)])['points_per_hour'], 12)

    def test_charging(self):
        self.assertIn('status', estimate([(0,90,0),(300,88,0),(600,87,1)]))

    def test_flat(self):
        self.assertIn('status', estimate([(0,90,0),(300,90,0),(600,90,0)]))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            estimate([(0,101,0)])
