import unittest

from threading_demo import find_primes_threaded
from threading_io_demo import fetch_urls_threaded
from utils import is_prime


class TestThreadingDemo(unittest.TestCase):
    def test_is_prime(self):
        self.assertTrue(is_prime(7))
        self.assertFalse(is_prime(8))
        self.assertTrue(is_prime(13))
        self.assertFalse(is_prime(1))

    def test_find_primes_threaded(self):
        numbers = [7, 8, 13, 1]
        expected = [True, False, True, False]
        result = find_primes_threaded(numbers)
        self.assertEqual(result, expected)


class TestThreadingIODemo(unittest.TestCase):
    def test_fetch_urls_threaded(self):
        urls = ["https://www.example.com", "https://www.python.org"]
        results = fetch_urls_threaded(urls)
        self.assertEqual(len(results), 2)
        self.assertTrue(all(isinstance(status, int) or status is None for status in results))


if __name__ == "__main__":
    unittest.main()
