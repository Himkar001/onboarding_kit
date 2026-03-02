"""
Developer Onboarding Environment Verification Script (Extended)
"""

import argparse
import platform
import shutil
import subprocess
import sys
import time
from typing import List, Tuple

import requests

REQUIRED_PYTHON = (3, 10)
TEST_URL = "https://www.google.com"
MIN_DISK_GB = 1
REQUIRED_PACKAGES = ["pylint", "black", "numpy", "requests"]


def timed(func):
    """Decorator to measure execution time of checks."""

    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        duration = time.time() - start
        return result, duration

    return wrapper


@timed
def check_python_version(results: List[str]) -> bool:
    version = sys.version_info
    if version >= REQUIRED_PYTHON:
        results.append(
            f"[PASS] Python version: {platform.python_version()} "
            f"(>= {REQUIRED_PYTHON[0]}.{REQUIRED_PYTHON[1]} required)"
        )
        return True

    results.append(
        f"[FAIL] Python version: {platform.python_version()} "
        f"(< {REQUIRED_PYTHON[0]}.{REQUIRED_PYTHON[1]})"
    )
    return False


@timed
def check_virtual_env(results: List[str]) -> bool:
    if hasattr(sys, "base_prefix") and sys.prefix != sys.base_prefix:
        env_name = sys.prefix.split("\\")[-1]
        results.append(f"[PASS] Virtual environment: Active ({env_name})")
        return True

    results.append("[FAIL] Virtual environment: Not detected")
    return False


@timed
def check_package_installed(package_name: str, results: List[str], fix: bool) -> bool:
    try:
        module = __import__(package_name)
        version = getattr(module, "__version__", "unknown")
        results.append(f"[PASS] {package_name} installed: version {version}")
        return True
    except ImportError:
        results.append(f"[FAIL] {package_name} not installed")

        if fix:
            results.append(f"[INFO] Attempting to install {package_name}...")
            subprocess.call([sys.executable, "-m", "pip", "install", package_name])
        return False


@timed
def check_internet(results: List[str]) -> bool:
    try:
        response = requests.get(TEST_URL, timeout=5)
        if response.status_code == 200:
            results.append("[PASS] Internet connectivity: OK")
            return True
        results.append("[FAIL] Internet connectivity: Bad response")
        return False
    except requests.RequestException:
        results.append("[FAIL] Internet connectivity: No connection")
        return False


@timed
def check_disk_space(results: List[str]) -> bool:
    usage = shutil.disk_usage(".")
    free_gb = usage.free / (1024**3)

    if free_gb >= MIN_DISK_GB:
        results.append(f"[PASS] Disk space: {free_gb:.2f} GB free")
        return True

    results.append(f"[WARN] Disk space low: {free_gb:.2f} GB free (< 1 GB)")
    return False


def list_installed_packages(results: List[str]) -> None:
    results.append("\nInstalled packages:")
    output = subprocess.check_output(
        [sys.executable, "-m", "pip", "list"],
        text=True,
    )
    results.append(output)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Developer Onboarding Environment Checker"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Show extra details and timings",
    )
    parser.add_argument(
        "--fix",
        action="store_true",
        help="Attempt to install missing packages automatically",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_arguments()
    results: List[str] = []
    timings: List[Tuple[str, float]] = []

    print("=== Developer Onboarding Check ===")
    start_time = time.time()

    checks = [
        ("Python Version", check_python_version),
        ("Virtual Env", check_virtual_env),
        ("Internet", check_internet),
        ("Disk Space", check_disk_space),
    ]

    passed = 0

    for name, check in checks:
        success, duration = check(results)
        timings.append((name, duration))
        if success:
            passed += 1

    for pkg in REQUIRED_PACKAGES:
        success, duration = check_package_installed(pkg, results, args.fix)
        timings.append((pkg, duration))
        if success:
            passed += 1

    if args.verbose:
        list_installed_packages(results)
        results.append("\nTiming details:")
        for name, duration in timings:
            results.append(f"{name}: {duration:.3f}s")

    total_time = time.time() - start_time
    results.append("\n---")
    results.append(f"Total execution time: {total_time:.2f}s")
    results.append(f"Result: {passed}/{len(checks) + len(REQUIRED_PACKAGES)}")

    report = "\n".join(results)
    print(report)

    with open("setup_report.txt", "w", encoding="utf-8") as file:
        file.write(report)


if __name__ == "__main__":
    main()
