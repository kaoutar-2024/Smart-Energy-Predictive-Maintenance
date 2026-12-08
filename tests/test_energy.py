import unittest
from energy import simulate, detect

class EnergyTests(unittest.TestCase):
    def test_reproducibility(self):
        self.assertTrue(simulate().equals(simulate()))
    def test_fault_labels(self):
        self.assertEqual(simulate().injected_fault.sum(), 20)
    def test_prediction_length(self):
        self.assertEqual(len(detect(simulate())), 500)

if __name__ == "__main__":
    unittest.main()
