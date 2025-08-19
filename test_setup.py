#!/usr/bin/env python3
"""
Setup verification script for Concurrency-and-Parallelism-Demo
"""

import importlib
import sys


def check_python_version() -> bool:
    """Check if Python version is 3.11 or higher"""
    version = sys.version_info
    if version.major == 3 and version.minor >= 11:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} (requires 3.11+)")
        return False


def check_packages(packages: list[str]) -> list[tuple[str, bool]]:
    """Check if required packages are installed"""
    results = []
    for package in packages:
        try:
            importlib.import_module(package)
            print(f"✓ {package}")
            results.append((package, True))
        except ImportError:
            print(f"✗ {package}")
            results.append((package, False))
    return results


def main():
    """Main setup verification"""
    print("Concurrency and Parallelism Demo - Setup Verification")
    print("=" * 50)

    # Check Python version
    python_ok = check_python_version()

    print("\nChecking required packages:")
    required_packages = [
        "threading",
        "multiprocessing",
        "asyncio",
        "time",
        "requests",
        "aiohttp",
        "pytest",
    ]

    package_results = check_packages(required_packages)
    packages_ok = all(result[1] for result in package_results)

    print("\nTesting demo imports:")
    demo_modules = ["utils", "threading_demo", "multiprocessing_demo", "threading_io_demo", "asyncio_io_demo"]

    demo_results = check_packages(demo_modules)
    demos_ok = all(result[1] for result in demo_results)

    print("\n" + "=" * 50)
    if python_ok and packages_ok and demos_ok:
        print("✓ All checks passed! Setup is complete.")
        return 0
    else:
        print("✗ Setup incomplete. Please install missing dependencies.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
