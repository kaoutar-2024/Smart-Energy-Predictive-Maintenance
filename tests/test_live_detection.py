import unittest
from live_detection import assess

class DetectionTests(unittest.TestCase):
    def test_normal(self):
        self.assertFalse(assess("solar-01", 150, 0)[2])
    def test_drop(self):
        self.assertTrue(assess("solar-01", 65, 0)[2])
    def test_wind(self):
        self.assertFalse(assess("wind-01", 100, 0)[2])
