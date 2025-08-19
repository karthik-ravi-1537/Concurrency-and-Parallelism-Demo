# Multiprocessing demo for CPU-bound task
# Placeholder for factorial or prime calculation using processes

import multiprocessing
import time

from utils import is_prime


def find_primes_multiprocessing(numbers):
    with multiprocessing.Pool() as pool:
        results = pool.map(is_prime, numbers)
    return results


if __name__ == "__main__":
    numbers = [112272535095293, 112582705942171, 112272535095293, 115280095190773]
    start = time.time()
    results = find_primes_multiprocessing(numbers)
    print(f"Results: {results}")
    print(f"Time taken: {time.time() - start:.2f}s")
