import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from brute_force_predictor import mask_ip

class TestPredictor(unittest.TestCase):
    def test_mask_ip(self):
        self.assertEqual(mask_ip("192.168.1.10"), "192.168.XXX.XXX")
        self.assertEqual(mask_ip("10.0.0.1"), "10.0.XXX.XXX")
        self.assertEqual(mask_ip("invalid_ip"), "XXX.XXX.XXX.XXX")

if __name__ == '__main__':
    unittest.main()
