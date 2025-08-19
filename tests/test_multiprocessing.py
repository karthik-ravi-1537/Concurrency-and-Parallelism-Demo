import unittest

from multiprocessing_demo import find_primes_multiprocessing
from utils import is_prime


class TestMultiprocessingDemo(unittest.TestCase):
    def test_is_prime(self):
        self.assertTrue(is_prime(7))
        self.assertFalse(is_prime(8))
        self.assertTrue(is_prime(13))
        self.assertFalse(is_prime(1))

    def test_find_primes_multiprocessing(self):
        numbers = [7, 8, 13, 1]
        expected = [True, False, True, False]
        result = find_primes_multiprocessing(numbers)
        self.assertEqual(result, expected)


if __name__ == "__main__":
    unittest.main()
