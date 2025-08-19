# Project Architecture

## Overview

This project demonstrates four main approaches to concurrency and parallelism in Python:

1. **Threading (CPU-bound)** - Limited by GIL
2. **Multiprocessing (CPU-bound)** - True parallelism
3. **Threading (I/O-bound)** - Effective for I/O operations
4. **Asyncio (I/O-bound)** - Event-driven concurrency

## Key Components

### Core Modules

- **`utils.py`** - Common utility functions shared across demos
  - `is_prime()` - Prime number checking algorithm
  - `fetch_url()` - Synchronous HTTP requests
  - `fetch_url_async()` - Asynchronous HTTP requests

### Demo Scripts

- **`threading_demo.py`** - Threading for CPU-bound prime calculations
- **`multiprocessing_demo.py`** - Multiprocessing for CPU-bound tasks
- **`threading_io_demo.py`** - Threading for I/O-bound web requests
- **`asyncio_io_demo.py`** - Asyncio for I/O-bound operations

### Benchmarking

- **`benchmarks/benchmark_runner.py`** - Performance comparison tool

### Educational Examples

- **`examples/race_condition_example.py`** - Thread safety demonstration
- **`examples/deadlock_example.py`** - Deadlock scenario illustration

## Performance Characteristics

### CPU-bound Tasks
- **Threading**: ~1.2s (GIL limitation)
- **Multiprocessing**: ~0.5s (true parallelism)

### I/O-bound Tasks  
- **Threading**: ~0.4s (good performance)
- **Asyncio**: ~0.2s (excellent performance)

## Design Principles

1. **Separation of Concerns** - Each demo focuses on one concept
2. **Shared Utilities** - Common functions centralized in utils.py
3. **Comprehensive Testing** - Unit tests for all major functions
4. **Educational Focus** - Clear examples with timing comparisons
