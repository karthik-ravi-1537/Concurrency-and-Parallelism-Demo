# Common Pitfalls

## 1. Global Interpreter Lock (GIL) Limitations

### Problem
Python's GIL prevents true parallelism for CPU-bound tasks when using threads.

### Example
```python
# This won't achieve true parallelism for CPU-bound work
threads = [threading.Thread(target=cpu_intensive_task) for _ in range(4)]
```

### Solution
Use multiprocessing for CPU-bound tasks:
```python
with multiprocessing.Pool() as pool:
    results = pool.map(cpu_intensive_task, data)
```

## 2. Race Conditions

### Problem
Multiple threads accessing shared data without synchronization can lead to inconsistent results.

### Example
```python
counter = 0
def increment():
    global counter
    counter += 1  # Not atomic - can cause race conditions
```

### Solution
Use locks or atomic operations:
```python
lock = threading.Lock()
def safe_increment():
    with lock:
        counter += 1
```

## 3. Deadlocks

### Problem
Two or more threads waiting for each other to release resources, causing permanent blocking.

### Example
```python
# Thread 1: acquires lock_a, then lock_b
# Thread 2: acquires lock_b, then lock_a
# Result: deadlock
```

### Solution
- Always acquire locks in the same order
- Use timeout on lock acquisition
- Consider using `threading.RLock()` for reentrant locks

## 4. Shared State Management

### Problem
Sharing mutable state between processes requires special handling.

### Solution
- Use `multiprocessing.Manager()` for shared objects
- Use `multiprocessing.Queue` for communication
- Prefer immutable data structures

## 5. Memory Overhead

### Problem
Creating too many threads or processes can exhaust system resources.

### Solution
- Use thread/process pools to limit concurrent workers
- Monitor memory usage in production
- Consider asyncio for I/O-bound tasks with many concurrent operations

## 6. Exception Handling

### Problem
Exceptions in threads/processes can be silently ignored.

### Solution
```python
def worker():
    try:
        # work here
        pass
    except Exception as e:
        logging.error(f"Worker failed: {e}")
        raise

# Use concurrent.futures for better exception handling
with ThreadPoolExecutor() as executor:
    future = executor.submit(worker)
    result = future.result()  # Will raise exception if worker failed
```

## 7. Resource Cleanup

### Problem
Forgetting to properly close resources in concurrent code.

### Solution
- Always use context managers (`with` statements)
- Ensure proper cleanup in finally blocks
- Use `atexit` for critical cleanup operations

## Best Practices

1. **Start Simple** - Use threading for I/O-bound, multiprocessing for CPU-bound
2. **Measure Performance** - Always benchmark to validate concurrency benefits
3. **Limit Scope** - Keep critical sections as small as possible
4. **Use High-level APIs** - Prefer `concurrent.futures` over raw threading
5. **Test Thoroughly** - Concurrent bugs are hard to reproduce
