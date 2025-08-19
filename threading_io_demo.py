import threading
import time

from utils import fetch_url


def fetch_urls_threaded(urls):
    results = [None] * len(urls)

    def worker(idx, url):
        results[idx] = fetch_url(url)

    threads = []
    for idx, url in enumerate(urls):
        t = threading.Thread(target=worker, args=(idx, url))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return results


if __name__ == "__main__":
    urls = ["https://www.example.com", "https://www.python.org", "https://www.github.com", "https://www.wikipedia.org"]
    start = time.time()
    results = fetch_urls_threaded(urls)
    print(f"Results: {results}")
    print(f"Time taken: {time.time() - start:.2f}s")
