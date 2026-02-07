#!/usr/bin/env python3
"""
Python Job Prep - Main Runner
Run challenges, track progress, and practice for interviews.

Usage:
    python run_prep.py              # Run all tests and show summary
    python run_prep.py --topic X    # Run tests for a specific topic
    python run_prep.py --list       # List all available challenges
"""

import argparse
import importlib
import inspect
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).parent
CHALLENGE_DIR = PROJECT_DIR / "challenges"
TEST_DIR = PROJECT_DIR / "tests"

TOPICS = {
    "fundamentals": {
        "module": "challenges.fundamentals",
        "test": "tests/test_fundamentals.py",
        "description": "Strings, lists, dicts, sets, tuples",
    },
    "oop": {
        "module": "challenges.oop_challenges",
        "test": "tests/test_oop.py",
        "description": "Classes, inheritance, data structures, design patterns",
    },
    "algorithms": {
        "module": "challenges.algorithms",
        "test": "tests/test_algorithms.py",
        "description": "Sorting, searching, recursion, dynamic programming",
    },
    "advanced": {
        "module": "challenges.advanced_python",
        "test": "tests/test_advanced.py",
        "description": "Decorators, generators, comprehensions, closures",
    },
}


def list_challenges():
    """List all available challenge functions organized by topic."""
    print("=" * 60)
    print("  PYTHON JOB PREP - CHALLENGE INDEX")
    print("=" * 60)

    total = 0
    for topic_name, info in TOPICS.items():
        mod = importlib.import_module(info["module"])
        # Get public functions and classes
        members = [
            (name, obj) for name, obj in inspect.getmembers(mod)
            if not name.startswith("_")
            and (inspect.isfunction(obj) or inspect.isclass(obj))
            and obj.__module__ == mod.__name__
        ]
        total += len(members)

        print(f"\n  [{topic_name.upper()}] {info['description']}")
        print(f"  {'─' * 50}")
        for name, obj in members:
            if inspect.isclass(obj):
                print(f"    class {name}")
            else:
                sig = inspect.signature(obj)
                print(f"    {name}{sig}")

    print(f"\n{'=' * 60}")
    print(f"  Total: {total} challenges across {len(TOPICS)} topics")
    print(f"{'=' * 60}")


def run_tests(topic=None):
    """Run pytest for the given topic or all topics."""
    print("=" * 60)
    print("  PYTHON JOB PREP - TEST RUNNER")
    print("=" * 60)

    if topic:
        if topic not in TOPICS:
            print(f"\n  Error: Unknown topic '{topic}'")
            print(f"  Available: {', '.join(TOPICS.keys())}")
            return 1
        test_path = str(PROJECT_DIR / TOPICS[topic]["test"])
        print(f"\n  Running tests for: {topic}")
        print(f"  {TOPICS[topic]['description']}")
    else:
        test_path = str(TEST_DIR)
        print("\n  Running ALL tests")

    print(f"{'=' * 60}\n")

    result = subprocess.run(
        [sys.executable, "-m", "pytest", test_path, "-v", "--tb=short"],
        cwd=str(PROJECT_DIR),
    )
    return result.returncode


def show_summary():
    """Show a summary of test results across all topics."""
    print("\n" + "=" * 60)
    print("  TOPIC SUMMARY")
    print("=" * 60)

    all_passed = True
    for topic_name, info in TOPICS.items():
        test_path = str(PROJECT_DIR / info["test"])
        result = subprocess.run(
            [sys.executable, "-m", "pytest", test_path, "-q", "--tb=no"],
            cwd=str(PROJECT_DIR),
            capture_output=True,
            text=True,
        )
        # Parse the last line of pytest output for pass/fail counts
        output_lines = result.stdout.strip().split("\n")
        status_line = output_lines[-1] if output_lines else "no results"

        if result.returncode == 0:
            icon = "PASS"
        else:
            icon = "FAIL"
            all_passed = False

        print(f"  [{icon}] {topic_name:<15} {info['description']}")
        print(f"         {status_line}")

    print(f"\n{'=' * 60}")
    if all_passed:
        print("  All topics passing! You're interview-ready.")
    else:
        print("  Some topics need work. Keep practicing!")
    print(f"{'=' * 60}")


def main():
    parser = argparse.ArgumentParser(
        description="Python Job Prep - Practice for coding interviews"
    )
    parser.add_argument(
        "--topic", "-t",
        choices=list(TOPICS.keys()),
        help="Run tests for a specific topic",
    )
    parser.add_argument(
        "--list", "-l",
        action="store_true",
        help="List all available challenges",
    )
    parser.add_argument(
        "--summary", "-s",
        action="store_true",
        help="Show pass/fail summary for each topic",
    )
    args = parser.parse_args()

    # Ensure we're in the right directory
    sys.path.insert(0, str(PROJECT_DIR))

    if args.list:
        list_challenges()
        return 0

    if args.summary:
        show_summary()
        return 0

    rc = run_tests(args.topic)
    if not args.topic:
        show_summary()
    return rc


if __name__ == "__main__":
    sys.exit(main())
