#!/usr/bin/env python3
r"""Polish draft Chinese source-section titles with a local Ollama model.

This script sends only short section headings (not the book text) to the local
Ollama HTTP service and writes exact translations to
``config/title_translations.user.json``.  Regenerate Markdown afterwards:

    python tools\enrich_ollama.py --model YOUR_LOCAL_MODEL
    python tools\generate_markdown.py --clean
    python tools\build_graph.py --all

The output is deliberately kept in a separate user file so it can be reviewed,
versioned privately, or deleted without changing the reproducible base corpus.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from bilingual import load_exact_map, normalize_key, translate_title
from text_utils import dump_json, load_json, normalize_space

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "build" / "book_catalog.json"
DEFAULT_OUTPUT = ROOT / "config" / "title_translations.user.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Translate draft section headings with a local Ollama model")
    parser.add_argument("--model", required=True, help="Installed Ollama model name, for example qwen2.5:7b")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--url", default="http://127.0.0.1:11434/api/generate")
    parser.add_argument("--batch-size", type=int, default=18)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--all", action="store_true", help="Translate every unique heading, not only mixed drafts")
    parser.add_argument("--overwrite", action="store_true", help="Replace existing user mappings")
    parser.add_argument("--dry-run", action="store_true", help="List headings without calling Ollama")
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def collect_titles(catalog: dict[str, Any], all_titles: bool) -> list[str]:
    exact = load_exact_map()
    result: list[str] = []
    seen: set[str] = set()
    for article in catalog.get("articles", []):
        for section in article.get("subsections", []):
            title = normalize_space(str(section.get("title_en") or ""))
            if not title:
                continue
            _, quality = translate_title(title, exact)
            if not all_titles and quality != "mixed-draft":
                continue
            key = normalize_key(title)
            if key not in seen:
                seen.add(key)
                result.append(title)
    return result


def ollama_generate(url: str, model: str, prompt: str, timeout: int) -> str:
    payload = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {"temperature": 0.1},
        },
        ensure_ascii=False,
    ).encode("utf-8")
    request = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.loads(response.read().decode("utf-8"))
    return str(data.get("response") or "")


def parse_mapping(raw: str, expected: list[str]) -> dict[str, str]:
    raw = raw.strip()
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", raw, flags=re.DOTALL)
        if not match:
            raise
        payload = json.loads(match.group(0))
    if isinstance(payload, dict) and "translations" in payload and isinstance(payload["translations"], dict):
        payload = payload["translations"]
    if not isinstance(payload, dict):
        raise ValueError("Ollama did not return a JSON object")
    expected_by_key = {normalize_key(item): item for item in expected}
    result: dict[str, str] = {}
    for english, chinese in payload.items():
        key = normalize_key(str(english))
        canonical = expected_by_key.get(key)
        value = normalize_space(str(chinese))
        if canonical and value and value != canonical:
            result[canonical] = value
    return result


def prompt_for(titles: list[str]) -> str:
    numbered = "\n".join(f"{index + 1}. {title}" for index, title in enumerate(titles))
    return f"""You are translating section headings from an advanced mathematics reference book.
Translate every English heading below into concise, idiomatic Simplified Chinese.
Requirements:
- preserve mathematical symbols, variables, acronyms, and proper names;
- use standard Chinese mathematical terminology;
- do not explain or summarize;
- return one JSON object whose keys are the original English strings and values are Chinese translations;
- return JSON only, with no Markdown fences.

Headings:
{numbered}
"""


def main() -> int:
    args = parse_args()
    catalog_path = resolve(args.catalog)
    output_path = resolve(args.output)
    if not catalog_path.is_file():
        print(f"Catalog not found: {catalog_path}", file=sys.stderr)
        return 2
    catalog = load_json(catalog_path)
    titles = collect_titles(catalog, args.all)
    existing: dict[str, str] = {}
    if output_path.is_file() and not args.overwrite:
        payload = load_json(output_path)
        if isinstance(payload, dict):
            existing = {str(key): str(value) for key, value in payload.items()}
    already = {normalize_key(key) for key in existing}
    pending = [title for title in titles if normalize_key(title) not in already]

    print(f"Candidate headings: {len(titles)}; existing mappings: {len(existing)}; pending: {len(pending)}")
    if args.dry_run:
        for title in pending:
            print(title)
        return 0
    if not pending:
        return 0

    merged = dict(existing)
    failures: list[str] = []
    for offset in range(0, len(pending), max(1, args.batch_size)):
        batch = pending[offset : offset + max(1, args.batch_size)]
        label = f"{offset + 1}-{offset + len(batch)} / {len(pending)}"
        try:
            raw = ollama_generate(args.url, args.model, prompt_for(batch), args.timeout)
            translated = parse_mapping(raw, batch)
            for english in batch:
                if english in translated:
                    merged[english] = translated[english]
                else:
                    failures.append(english)
            dump_json(output_path, dict(sorted(merged.items(), key=lambda item: item[0].casefold())))
            print(f"[{label}] saved {len(translated)} translations")
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as exc:
            print(f"[{label}] failed: {exc}", file=sys.stderr)
            failures.extend(batch)
        time.sleep(0.15)

    print(f"Wrote {len(merged)} mappings to {output_path}")
    if failures:
        print(f"Review/retry {len(set(failures))} headings. Use --dry-run to list remaining drafts.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
