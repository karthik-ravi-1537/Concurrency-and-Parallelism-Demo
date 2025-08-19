"""
Example demonstrating a deadlock scenario in Python threading.
This shows how two threads can block each other indefinitely.
"""

import threading
import time

# Two locks that can cause deadlock
lock1 = threading.Lock()
lock2 = threading.Lock()


def worker1():
    """Worker that acquires lock1 then lock2"""
    print("Worker 1: Acquiring lock1...")
    with lock1:
        print("Worker 1: Acquired lock1")
        time.sleep(0.1)  # Simulate work

        print("Worker 1: Acquiring lock2...")
        with lock2:
            print("Worker 1: Acquired lock2")
            print("Worker 1: Work completed!")


def worker2():
    """Worker that acquires lock2 then lock1 (opposite order - causes deadlock)"""
    print("Worker 2: Acquiring lock2...")
    with lock2:
        print("Worker 2: Acquired lock2")
        time.sleep(0.1)  # Simulate work

        print("Worker 2: Acquiring lock1...")
        with lock1:
            print("Worker 2: Acquired lock1")
            print("Worker 2: Work completed!")


def demonstrate_deadlock():
    """Demonstrate a deadlock scenario"""
    print("=== Deadlock Demo ===")
    print("This will likely deadlock - use Ctrl+C to interrupt")

    # Create threads that will deadlock
    thread1 = threading.Thread(target=worker1, name="Thread-1")
    thread2 = threading.Thread(target=worker2, name="Thread-2")

    # Start both threads
    thread1.start()
    thread2.start()

    # Wait for completion (this will hang due to deadlock)
    try:
        thread1.join(timeout=5)
        thread2.join(timeout=5)

        if thread1.is_alive() or thread2.is_alive():
            print("DEADLOCK DETECTED! Threads are still running after timeout.")
            print("This demonstrates how threads can block each other.")
        else:
            print("No deadlock occurred (rare due to timing)")

    except KeyboardInterrupt:
        print("\nInterrupted by user - deadlock demonstration complete")


if __name__ == "__main__":
    demonstrate_deadlock()
