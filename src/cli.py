"""Command-line entry point for Snapshot Filer."""
from __future__ import annotations

import argparse
import os


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="snapshot-filer")
    parser.add_argument("path", help="folder to work on")
    parser.add_argument("--dry-run", action="store_true", help="only print what would change")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    endpoint = os.environ.get("SNAPSHOT_FILER_ENDPOINT", "http://localhost:8000")
    print(f"working on {args.path} via {endpoint}")


if __name__ == "__main__":
    main()
