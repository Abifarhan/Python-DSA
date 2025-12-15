"""Simple runner for problems in the problems package.

Usage:
    python run.py two_sum
"""
import sys
from importlib import import_module


def main():
    if len(sys.argv) < 2:
        print("Usage: python run.py <problem_name>")
        return
    name = sys.argv[1]
    try:
        mod = import_module(f"problems.{name}")
    except ModuleNotFoundError:
        print(f"Problem '{name}' not found in problems package.")
        return
    if not hasattr(mod, 'run'):
        print(f"Problem module '{name}' has no 'run()' function.")
        return
    mod.run()


if __name__ == '__main__':
    main()
