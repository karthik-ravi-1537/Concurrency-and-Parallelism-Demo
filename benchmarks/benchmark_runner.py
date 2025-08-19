import asyncio
import time

from asyncio_io_demo import fetch_urls_async
from multiprocessing_demo import find_primes_multiprocessing
from threading_demo import find_primes_threaded
from threading_io_demo import fetch_urls_threaded

CPU_NUMBERS = [112272535095293, 112582705942171, 112272535095293, 115280095190773]
IO_URLS = ["https://www.example.com", "https://www.python.org", "https://www.github.com", "https://www.wikipedia.org"]


def benchmark_cpu_threading():
    start = time.time()
    find_primes_threaded(CPU_NUMBERS)
    return time.time() - start


def benchmark_cpu_multiprocessing():
    start = time.time()
    find_primes_multiprocessing(CPU_NUMBERS)
    return time.time() - start


def benchmark_io_threading():
    start = time.time()
    fetch_urls_threaded(IO_URLS)
    return time.time() - start


def benchmark_io_asyncio():
    start = time.time()
    asyncio.run(fetch_urls_async(IO_URLS))
    return time.time() - start


def main():
    print("Benchmarking CPU-bound tasks:")
    t_thread = benchmark_cpu_threading()
    print(f"Threading: {t_thread:.2f}s")
    t_proc = benchmark_cpu_multiprocessing()
    print(f"Multiprocessing: {t_proc:.2f}s")

    print("\nBenchmarking I/O-bound tasks:")
    t_io_thread = benchmark_io_threading()
    print(f"Threading: {t_io_thread:.2f}s")
    t_io_async = benchmark_io_asyncio()
    print(f"Asyncio: {t_io_async:.2f}s")


if __name__ == "__main__":
    main()
