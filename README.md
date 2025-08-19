# Concurrency-and-Parallelism-Demo

A comprehensive Python demo project illustrating the differences and practical applications of concurrency and parallelism using threads, processes, and async programming.

## 🚀 Overview

This project demonstrates:
- **Threading** for CPU-bound and I/O-bound tasks (concurrency)
- **Multiprocessing** for CPU-bound tasks (true parallelism)
- **Asyncio** for I/O-bound tasks (async concurrency)
- **Performance benchmarking** and comparisons
- **Best practices** and common pitfalls (GIL, race conditions, deadlocks)

## 📋 Prerequisites

- **Python 3.11+**
- [uv](https://github.com/astral-sh/uv) (recommended) or [pip](https://pip.pypa.io/)
- [Anaconda](https://www.anaconda.com/products/distribution) or [Miniconda](https://docs.conda.io/en/latest/miniconda.html) (optional)

## 🛠️ Installation

### Method 1: uv (Recommended)

```bash
git clone https://github.com/karthik-ravi-1537/Concurrency-and-Parallelism-Demo.git
cd Concurrency-and-Parallelism-Demo

uv sync

source .venv/bin/activate  # On Unix/macOS
# or
.venv\Scripts\activate     # On Windows
```

### Method 2: conda

```bash
git clone https://github.com/karthik-ravi-1537/Concurrency-and-Parallelism-Demo.git
cd Concurrency-and-Parallelism-Demo

conda env create -f environment.yml
conda activate concurrency-and-parallelism-demo
```

### Method 3: pip

```bash
git clone https://github.com/karthik-ravi-1537/Concurrency-and-Parallelism-Demo.git
cd Concurrency-and-Parallelism-Demo

python -m venv .venv
source .venv/bin/activate  # On Unix/macOS
# or
.venv\Scripts\activate     # On Windows

pip install -r requirements.txt
```

### Verification

```bash
python test_setup.py
```

## 🏃‍♂️ Quick Start

### CPU-bound Examples (Prime Number Calculation)

```bash
# Threading (limited by GIL for CPU-bound tasks)
python threading_demo.py

# Multiprocessing (true parallelism)
python multiprocessing_demo.py
```

### I/O-bound Examples (Web Requests)

```bash
# Threading (effective for I/O-bound tasks)
python threading_io_demo.py

# Asyncio (very efficient for I/O-bound tasks)
python asyncio_io_demo.py
```

### Benchmarking

```bash
# Compare all approaches
python benchmarks/benchmark_runner.py
```

## 📊 Key Concepts

### Concurrency vs Parallelism

- **Concurrency**: Multiple tasks making progress (not necessarily simultaneously)
- **Parallelism**: Multiple tasks running simultaneously on different cores

### Python's GIL (Global Interpreter Lock)

- Prevents true parallelism for CPU-bound tasks with threading
- Multiprocessing bypasses GIL by using separate processes
- Asyncio provides concurrency without parallelism

### When to Use What

| Task Type | Threading | Multiprocessing | Asyncio |
|-----------|-----------|-----------------|---------|
| CPU-bound | ❌ Limited by GIL | ✅ True parallelism | ❌ Single-threaded |
| I/O-bound | ✅ Good performance | ⚠️ Overhead | ✅ Excellent performance |
| Memory sharing | ✅ Shared memory | ❌ Separate processes | ✅ Shared memory |

## 🧪 Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run specific test
python -m pytest tests/test_threading.py

# Run with coverage
python -m pytest tests/ --cov=. --cov-report=html
```

## 🤝 Contributing

### Development Setup

```bash
# Clone and install with dev dependencies
uv sync --dev
source .venv/bin/activate

# Install development tools
uv pip install -e ".[dev]"

# Set up pre-commit hooks
pre-commit install

# Run formatting and linting
pre-commit run --all-files
```

### Development Tools

- **ruff**: Fast Python linter and formatter
- **black**: Code formatter  
- **pre-commit**: Git hooks for code quality
- **pytest**: Testing framework

## 📁 Project Structure

```
Concurrency-and-Parallelism-Demo/
├── README.md                     # This file
├── requirements.txt              # Python dependencies
├── environment.yml               # Conda environment
├── pyproject.toml                # Project configuration
├── test_setup.py                 # Setup verification
├── LICENSE                       # MIT license
├── utils.py                      # Common utility functions
├── threading_demo.py             # Threading CPU-bound demo
├── multiprocessing_demo.py       # Multiprocessing CPU-bound demo
├── threading_io_demo.py          # Threading I/O-bound demo
├── asyncio_io_demo.py            # Asyncio I/O-bound demo
├── benchmarks/                   # Performance benchmarks
│   └── benchmark_runner.py       # Benchmark all approaches
├── tests/                        # Unit tests
│   ├── test_threading.py         # Threading tests
│   ├── test_multiprocessing.py   # Multiprocessing tests
│   └── test_asyncio.py           # Asyncio tests
├── docs/                         # Documentation
│   ├── architecture.md           # Technical details
│   └── pitfalls.md               # Common mistakes
└── examples/                     # Educational examples
    ├── deadlock_example.py       # Deadlock demonstration
    └── race_condition_example.py # Race condition demo
```

## 📚 Learning Resources

- [Python Threading Documentation](https://docs.python.org/3/library/threading.html)
- [Python Multiprocessing Documentation](https://docs.python.org/3/library/multiprocessing.html)
- [Python Asyncio Documentation](https://docs.python.org/3/library/asyncio.html)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
