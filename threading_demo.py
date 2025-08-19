import threading
import time

from utils import is_prime


def find_primes_threaded(numbers):
    results = [None] * len(numbers)

    def worker(idx, num):
        results[idx] = is_prime(num)

    threads = []
    for idx, num in enumerate(numbers):
        t = threading.Thread(target=worker, args=(idx, num))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    return results


if __name__ == "__main__":
    numbers = [112272535095293, 112582705942171, 112272535095293, 115280095190773]
    start = time.time()
    results = find_primes_threaded(numbers)
    print(f"Results: {results}")
    print(f"Time taken: {time.time() - start:.2f}s")
