# Unit tests for asyncio demo

import asyncio
import unittest

from asyncio_io_demo import fetch_urls_async


class TestAsyncioIODemo(unittest.TestCase):
    def test_fetch_urls_async(self):
        urls = ["https://www.example.com", "https://www.python.org"]
        results = asyncio.run(fetch_urls_async(urls))
        self.assertEqual(len(results), 2)
        self.assertTrue(all(isinstance(status, int) or status is None for status in results))


if __name__ == "__main__":
    unittest.main()
