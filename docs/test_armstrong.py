import unittest
from armstrong import is_armstrong


class TestArmstrong(unittest.TestCase):

    def test_zero(self):
        self.assertTrue(is_armstrong(0))

    def test_single_digit(self):
        self.assertTrue(is_armstrong(1))

    def test_not_armstrong(self):
        self.assertFalse(is_armstrong(10))

    def test_armstrong_153(self):
        self.assertTrue(is_armstrong(153))

    def test_armstrong_9474(self):
        self.assertTrue(is_armstrong(9474))


if __name__ == "__main__":
    unittest.main()