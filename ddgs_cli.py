"""ddgs CLI entry point — loads vendored ddgs package."""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))

from ddgs.cli import safe_entry_point


def main() -> None:
    safe_entry_point()


if __name__ == "__main__":
    main()
