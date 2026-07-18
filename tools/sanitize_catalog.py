#!/usr/bin/env python3
"""Remove source prose and local cache paths from a catalogue for redistribution."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from text_utils import dump_json, load_json

ROOT = Path(__file__).resolve().parents[1]
REMOVE = {"summary_en", "excerpt_en", "contexts_en", "source_cache"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a release-safe structural catalogue")
    parser.add_argument("--input", type=Path, default=Path("build/book_catalog.json"))
    parser.add_argument("--output", type=Path, help="Defaults to replacing the input file")
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def strip(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: strip(item) for key, item in value.items() if key not in REMOVE}
    if isinstance(value, list):
        return [strip(item) for item in value]
    return value


def main() -> int:
    args = parse_args()
    source = resolve(args.input)
    target = resolve(args.output) if args.output else source
    payload = strip(load_json(source))
    payload.setdefault("meta", {})["release_safe"] = True
    payload["meta"]["release_note"] = "Source prose and local cache paths removed; structural metadata, hashes, pages, headings, and cross-reference counts retained."
    dump_json(target, payload)
    print(f"Release-safe catalogue: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
