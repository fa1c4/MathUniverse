#!/usr/bin/env python3
r"""Create richer private bilingual knowledge cards with a local Ollama model.

The release corpus deliberately contains concise structural synopses rather than
large extracts from the source book.  This optional tool works on the user's own
machine: it reads local source-text caches produced by ``extract_book.py
--cache-text``, asks a locally installed Ollama model for original bilingual
paraphrases, and writes only the resulting structured summaries to
``config/content_enrichment.user.json``.

Typical Windows PowerShell workflow::

    python tools\extract_book.py --pdf source\The-Princeton-Companion-to-Mathematics.pdf --cache-text
    python tools\enrich_content_ollama.py --model YOUR_INSTALLED_MODEL --scope sections --branch analysis --dry-run
    python tools\enrich_content_ollama.py --model YOUR_INSTALLED_MODEL --scope sections --branch analysis
    python tools\generate_markdown.py --clean
    python tools\build_graph.py --all
    python tools\validate.py

The source text and the Ollama request stay on the local computer. Review model
output before treating it as authoritative mathematics.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Iterable

from text_utils import dump_json, load_json, normalize_space

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "build" / "book_catalog.json"
DEFAULT_OUTPUT = ROOT / "config" / "content_enrichment.user.json"
DEFAULT_EXTRAS = ROOT / "config" / "extra_articles.json"
DEFAULT_SEED = ROOT / "data" / "seedGraph.json"

ALLOWED_FIELDS = {
    "summary_en",
    "summary_cn",
    "intuition_en",
    "intuition_cn",
    "objects_en",
    "objects_cn",
    "key_ideas_en",
    "key_ideas_cn",
    "questions_en",
    "questions_cn",
}
LIST_FIELDS = {
    "objects_en",
    "objects_cn",
    "key_ideas_en",
    "key_ideas_cn",
    "questions_en",
    "questions_cn",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create bilingual knowledge-card summaries with a local Ollama model")
    parser.add_argument("--model", required=True, help="Installed Ollama model name")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--url", default="http://127.0.0.1:11434/api/generate")
    parser.add_argument("--scope", choices=["sections", "articles", "all"], default="sections")
    parser.add_argument("--branch", action="append", default=[], help="Restrict to a branch key; repeat as needed")
    parser.add_argument("--part", action="append", default=[], help="Restrict to a book part, for example III or IV")
    parser.add_argument("--id", action="append", default=[], dest="ids", help="Restrict to an exact graph node ID")
    parser.add_argument("--limit", type=int, default=0, help="Process at most this many pending entries; 0 means all")
    parser.add_argument("--max-source-chars", type=int, default=32000)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--delay", type=float, default=0.15)
    parser.add_argument("--fallback-excerpt", action="store_true", help="Use catalogue synopsis/excerpt when a local cache is missing")
    parser.add_argument("--overwrite", action="store_true", help="Regenerate entries already present in the output file")
    parser.add_argument("--dry-run", action="store_true", help="List selected entries without calling Ollama")
    return parser.parse_args()


def resolve(path: Path) -> Path:
    return path if path.is_absolute() else ROOT / path


def source_tokens(value: str | None) -> set[str]:
    if not value:
        return set()
    return {
        match.group(1)
        for match in re.finditer(r"((?:I|II|III|IV|V|VI|VII|VIII)\.\d+)", value)
    }


def article_graph_ids(catalog: dict[str, Any]) -> dict[str, str]:
    """Resolve source article codes to the stable graph IDs used by Markdown."""

    result: dict[str, str] = {}
    extras = load_json(DEFAULT_EXTRAS) if DEFAULT_EXTRAS.is_file() else {}
    seed = load_json(DEFAULT_SEED) if DEFAULT_SEED.is_file() else {"nodes": []}
    by_code: dict[str, list[dict[str, Any]]] = {}
    for node in seed.get("nodes", []):
        for code in source_tokens(str(node.get("section") or "")):
            by_code.setdefault(code, []).append(node)
    for article in catalog.get("articles", []):
        code = str(article.get("section") or "")
        if code in extras:
            result[code] = str(extras[code]["id"])
            continue
        candidates = by_code.get(code, [])
        if candidates:
            best = max(
                candidates,
                key=lambda node: (
                    int(str(node.get("section") or "").strip() == code),
                    float(node.get("val", 0)),
                ),
            )
            result[code] = str(best["id"])
        else:
            result[code] = str(article.get("id") or code)
    return result


def iter_items(catalog: dict[str, Any], scope: str) -> Iterable[dict[str, Any]]:
    graph_ids = article_graph_ids(catalog)
    include_articles = scope in {"articles", "all"}
    include_sections = scope in {"sections", "all"}
    for article in catalog.get("articles", []):
        if include_articles:
            yield {
                "id": graph_ids.get(str(article.get("section")), str(article.get("id"))),
                "catalog_id": article.get("id"),
                "kind": "article",
                "part": article.get("part"),
                "branch": article.get("branch"),
                "section": article.get("section"),
                "title_en": article.get("title_en"),
                "author": article.get("author"),
                "source_cache": article.get("source_cache"),
                "summary_en": article.get("summary_en"),
                "excerpt_en": article.get("excerpt_en"),
                "source_text_sha256": article.get("source_text_sha256"),
                "source_character_count": article.get("source_character_count"),
            }
        if include_sections:
            for section in article.get("subsections", []):
                yield {
                    "id": section.get("id"),
                    "catalog_id": section.get("id"),
                    "kind": "section",
                    "part": article.get("part"),
                    "branch": section.get("branch") or article.get("branch"),
                    "section": section.get("section"),
                    "title_en": section.get("title_en"),
                    "parent_title_en": article.get("title_en"),
                    "author": article.get("author"),
                    "source_cache": section.get("source_cache"),
                    "summary_en": section.get("summary_en"),
                    "excerpt_en": section.get("excerpt_en"),
                    "source_text_sha256": section.get("source_text_sha256"),
                    "source_character_count": section.get("source_character_count"),
                }


def load_existing(path: Path) -> tuple[dict[str, Any], dict[str, dict[str, Any]]]:
    if not path.is_file():
        return {}, {}
    payload = load_json(path)
    if not isinstance(payload, dict):
        return {}, {}
    meta = payload.get("meta") if isinstance(payload.get("meta"), dict) else {}
    entries = payload.get("entries") if isinstance(payload.get("entries"), dict) else payload
    return dict(meta), {str(key): value for key, value in entries.items() if isinstance(value, dict)}


def read_source(item: dict[str, Any], fallback_excerpt: bool) -> tuple[str, str]:
    cache_value = item.get("source_cache")
    if cache_value:
        cache_path = resolve(Path(str(cache_value)))
        if cache_path.is_file():
            return cache_path.read_text(encoding="utf-8", errors="replace"), cache_path.as_posix()
    if fallback_excerpt:
        text = "\n\n".join(
            part for part in (str(item.get("summary_en") or ""), str(item.get("excerpt_en") or "")) if part
        )
        if text:
            return text, "catalogue synopsis/excerpt fallback"
    return "", "missing"


def compact_source(text: str, limit: int) -> tuple[str, bool]:
    text = text.strip()
    if len(text) <= limit:
        return text, False
    # Keep the beginning, a representative middle window, and the conclusion.
    first = int(limit * 0.50)
    middle = int(limit * 0.22)
    last = limit - first - middle
    center = len(text) // 2
    middle_start = max(first, center - middle // 2)
    middle_end = min(len(text) - last, middle_start + middle)
    result = (
        text[:first]
        + "\n\n[... middle of the local source range ...]\n\n"
        + text[middle_start:middle_end]
        + "\n\n[... later material ...]\n\n"
        + text[-last:]
    )
    return result, True


def prompt_for(item: dict[str, Any], source: str, truncated: bool) -> str:
    parent = item.get("parent_title_en")
    context = f"Parent article: {parent}\n" if parent else ""
    truncation_note = "The source range was sampled because it exceeded the configured size limit.\n" if truncated else ""
    return f"""You are creating an original bilingual mathematics knowledge card from text supplied by the user.
Do not reproduce long phrases from the source. Paraphrase faithfully and do not invent results, definitions, or formulas.
Return JSON only, with exactly these keys:
summary_en, summary_cn, intuition_en, intuition_cn,
objects_en, objects_cn, key_ideas_en, key_ideas_cn,
questions_en, questions_cn.

Requirements:
- English and Simplified Chinese must convey the same mathematical content.
- summary_en and summary_cn: 2-4 compact sentences, each no more than about 650 characters.
- intuition fields: one short intuitive explanation; use an empty string if inappropriate.
- objects fields: 2-8 mathematical objects or structures as arrays of strings.
- key_ideas fields: 2-8 substantive ideas, methods, definitions, or results as arrays of strings.
- questions fields: 2-5 research or learning questions as arrays of strings.
- Preserve standard symbols, formulas, variables, acronyms, and proper names.
- Use standard Chinese mathematical terminology.
- Avoid biography unless it is mathematically necessary.
- If the supplied range is insufficient, state the limitation instead of guessing.

Node ID: {item['id']}
Type: {item['kind']}
Source coordinate: {item.get('section')}
Title: {item.get('title_en')}
{context}Branch: {item.get('branch')}
Author: {item.get('author') or 'not recorded'}
{truncation_note}
Local source range:
---
{source}
---
"""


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


def parse_json_object(raw: str) -> dict[str, Any]:
    raw = raw.strip()
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        match = re.search(r"\{.*\}", raw, flags=re.DOTALL)
        if not match:
            raise
        payload = json.loads(match.group(0))
    if not isinstance(payload, dict):
        raise ValueError("Ollama did not return a JSON object")
    return payload


def clean_list(value: Any, limit: int) -> list[str]:
    if not isinstance(value, list):
        return []
    result: list[str] = []
    seen: set[str] = set()
    for item in value:
        text = normalize_space(str(item))
        key = text.casefold()
        if text and key not in seen:
            seen.add(key)
            result.append(text)
        if len(result) >= limit:
            break
    return result


def normalize_result(payload: dict[str, Any], item: dict[str, Any], model: str, source_ref: str) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for field in ALLOWED_FIELDS - LIST_FIELDS:
        value = normalize_space(str(payload.get(field) or ""))
        if value:
            result[field] = value
    for field in LIST_FIELDS:
        limit = 5 if field.startswith("questions") else 8
        result[field] = clean_list(payload.get(field), limit)
    if not result.get("summary_en") or not result.get("summary_cn"):
        raise ValueError("Bilingual summaries are missing")
    result.update(
        {
            "content_status": "local-ollama-bilingual-paraphrase",
            "model": model,
            "source_section": item.get("section"),
            "source_text_sha256": item.get("source_text_sha256"),
            "source_character_count": item.get("source_character_count"),
            "source_reference": source_ref,
            "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
    )
    return result


def save_output(path: Path, meta: dict[str, Any], entries: dict[str, dict[str, Any]]) -> None:
    payload = {
        "meta": meta,
        "entries": dict(sorted(entries.items(), key=lambda item: item[0])),
    }
    dump_json(path, payload)


def main() -> int:
    args = parse_args()
    catalog_path = resolve(args.catalog)
    output_path = resolve(args.output)
    if not catalog_path.is_file():
        print(f"Catalog not found: {catalog_path}", file=sys.stderr)
        return 2
    catalog = load_json(catalog_path)
    existing_meta, entries = load_existing(output_path)
    branches = set(args.branch)
    parts = set(args.part)
    ids = set(args.ids)

    selected: list[dict[str, Any]] = []
    missing_cache: list[dict[str, Any]] = []
    for item in iter_items(catalog, args.scope):
        if branches and item.get("branch") not in branches:
            continue
        if parts and item.get("part") not in parts:
            continue
        if ids and item.get("id") not in ids:
            continue
        if not args.overwrite and item.get("id") in entries:
            continue
        source, source_ref = read_source(item, args.fallback_excerpt)
        if not source:
            item = {**item, "source_ref": source_ref}
            missing_cache.append(item)
            continue
        item = {**item, "source_text": source, "source_ref": source_ref}
        selected.append(item)

    if args.limit > 0:
        selected = selected[: args.limit]

    print(
        f"Selected pending entries: {len(selected)}; existing: {len(entries)}; "
        f"missing source cache: {len(missing_cache)}"
    )
    if missing_cache:
        print("Missing cache examples:")
        for item in missing_cache[:10]:
            print(f"  {item.get('id')}  {item.get('section')}  {item.get('title_en')}")
        if not args.fallback_excerpt:
            print("Run extract_book.py with --cache-text, or add --fallback-excerpt for a lower-detail pass.")

    if args.dry_run:
        for item in selected:
            print(
                f"{item['id']}\t{item.get('section')}\t{item.get('branch')}\t"
                f"{len(item['source_text'])} chars\t{item.get('title_en')}"
            )
        return 0
    if not selected:
        return 0 if not missing_cache else 1

    meta = {
        **existing_meta,
        "version": "0.4.0",
        "model": args.model,
        "catalog": catalog_path.relative_to(ROOT).as_posix() if catalog_path.is_relative_to(ROOT) else str(catalog_path),
        "catalog_source_sha256": catalog.get("meta", {}).get("source_sha256"),
        "scope": args.scope,
        "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "scope_note": "Private local-model paraphrases; source text is not stored in this file.",
    }

    failures: list[str] = []
    total = len(selected)
    for index, item in enumerate(selected, 1):
        source, truncated = compact_source(item["source_text"], max(2000, args.max_source_chars))
        try:
            raw = ollama_generate(args.url, args.model, prompt_for(item, source, truncated), args.timeout)
            payload = parse_json_object(raw)
            entries[str(item["id"])] = normalize_result(payload, item, args.model, str(item["source_ref"]))
            save_output(output_path, meta, entries)
            print(f"[{index}/{total}] saved {item.get('section')} {item.get('title_en')}")
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as exc:
            failures.append(str(item["id"]))
            print(f"[{index}/{total}] failed {item.get('id')}: {exc}", file=sys.stderr)
        time.sleep(max(0.0, args.delay))

    print(f"Wrote {len(entries)} enrichment entries to {output_path}")
    if failures:
        print(f"Failed entries: {len(failures)}. Re-run the same command to resume.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
