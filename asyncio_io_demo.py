import asyncio
import time

import aiohttp

from utils import fetch_url_async

# Asyncio demo for I/O-bound task
# Placeholder for downloading web pages using asyncio


async def fetch_urls_async(urls):
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_url_async(session, url) for url in urls]
        return await asyncio.gather(*tasks)


if __name__ == "__main__":
    urls = ["https://www.example.com", "https://www.python.org", "https://www.github.com", "https://www.wikipedia.org"]
    start = time.time()
    results = asyncio.run(fetch_urls_async(urls))
    print(f"Results: {results}")
    print(f"Time taken: {time.time() - start:.2f}s")
