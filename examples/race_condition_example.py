"""
Example demonstrating a race condition in Python threading.
This shows how multiple threads can interfere with shared data.
"""

import threading
import time

# Shared resource
counter = 0
lock = threading.Lock()


def increment_without_lock():
    """Increment counter without thread safety - demonstrates race condition"""
    global counter
    for _ in range(100000):
        counter += 1


def increment_with_lock():
    """Increment counter with thread safety - prevents race condition"""
    global counter
    for _ in range(100000):
        with lock:
            counter += 1


def demonstrate_race_condition():
    """Show the difference between thread-safe and unsafe operations"""
    global counter

    print("=== Race Condition Demo ===")

    # Reset counter
    counter = 0

    # Create threads without lock (race condition)
    threads = []
    start_time = time.time()

    for _ in range(2):
        thread = threading.Thread(target=increment_without_lock)
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()
    print(f"Without lock: Expected=200000, Actual={counter}, Time={end_time-start_time:.3f}s")

    # Reset counter
    counter = 0

    # Create threads with lock (thread-safe)
    threads = []
    start_time = time.time()

    for _ in range(2):
        thread = threading.Thread(target=increment_with_lock)
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()
    print(f"With lock: Expected=200000, Actual={counter}, Time={end_time-start_time:.3f}s")


if __name__ == "__main__":
    demonstrate_race_condition()
